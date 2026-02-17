import struct
import array
import os

def msgfmt(po_path, mo_path):
    # Minimal PO parser and MO generator
    messages = {}
    with open(po_path, 'r', encoding='utf-8') as f:
        msgid = ""
        msgstr = ""
        current = None
        for line in f:
            line = line.strip()
            if line.startswith('msgid "'):
                msgid = line[7:-1]
                current = "id"
            elif line.startswith('msgstr "'):
                msgstr = line[8:-1]
                current = "str"
            elif line.startswith('"') and current == "id":
                msgid += line[1:-1]
            elif line.startswith('"') and current == "str":
                msgstr += line[1:-1]
            elif not line and msgid:
                if msgstr:
                    messages[msgid] = msgstr
                msgid = ""
                msgstr = ""
        if msgid and msgstr:
            messages[msgid] = msgstr

    if not messages:
        return

    # Sort messages by msgid
    keys = sorted(messages.keys())
    offsets = []
    ids = b""
    strs = b""
    
    for key in keys:
        val = messages[key]
        offsets.append((len(ids), len(key), len(strs), len(val)))
        ids += key.encode('utf-8') + b'\0'
        strs += val.encode('utf-8') + b'\0'

    # Build MO file
    # Magic number, version, msg count, msgid offset table, msgstr offset table, hashing table size, hashing table offset
    keystart = 7 * 4 + len(keys) * 8 * 2
    valstart = keystart + len(ids)
    
    header = struct.pack('<Iiiiiii',
                         0x950412de, # Magic
                         0,          # Version
                         len(keys),  # Msg count
                         7 * 4,      # Msgid offset table start
                         7 * 4 + len(keys) * 8, # Msgstr offset table start
                         0, 0        # Hash table
                         )
                         
    id_table = array.array('i')
    str_table = array.array('i')
    for id_off, id_len, str_off, str_len in offsets:
        id_table.append(id_len)
        id_table.append(keystart + id_off)
        str_table.append(str_len)
        str_table.append(valstart + str_off)

    with open(mo_path, 'wb') as f:
        f.write(header)
        id_table.tofile(f)
        str_table.tofile(f)
        f.write(ids)
        f.write(strs)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python msgfmt_manual.py <in.po> <out.mo>")
    else:
        msgfmt(sys.argv[1], sys.argv[2])
        print(f"Successfully compiled {sys.argv[1]} to {sys.argv[2]}")
