import zipfile
import xml.etree.ElementTree as ET
import json
import os

try:
    with zipfile.ZipFile('Call_Assist_PL_Dashboard.xlsx', 'r') as z:
        # get shared strings
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            ss_data = z.read('xl/sharedStrings.xml')
            root = ET.fromstring(ss_data)
            ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            for si in root.findall('main:si', ns):
                t = si.find('main:t', ns)
                if t is not None:
                    shared_strings.append(t.text)
                else:
                    # sometimes there are formatting runs
                    texts = [rt.text for rt in si.findall('main:r/main:t', ns) if rt.text]
                    shared_strings.append(''.join(texts))

        # read sheets
        wb_data = z.read('xl/workbook.xml')
        wb_root = ET.fromstring(wb_data)
        ns = {'main': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main',
              'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
        
        sheets = {}
        for sheet in wb_root.findall('main:sheets/main:sheet', ns):
            name = sheet.get('name')
            rId = sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
            sheets[rId] = name

        rels_data = z.read('xl/_rels/workbook.xml.rels')
        rels_root = ET.fromstring(rels_data)
        rels_ns = {'rels': 'http://schemas.openxmlformats.org/package/2006/relationships'}
        sheet_paths = {}
        for rel in rels_root.findall('rels:Relationship', rels_ns):
            if rel.get('Id') in sheets:
                sheet_paths[sheets[rel.get('Id')]] = rel.get('Target')

        output = {}
        for name, target in sheet_paths.items():
            path = f"xl/{target}"
            if path in z.namelist():
                sheet_data = z.read(path)
                sheet_root = ET.fromstring(sheet_data)
                rows = []
                for row in sheet_root.findall('main:sheetData/main:row', ns):
                    r_data = []
                    for c in row.findall('main:c', ns):
                        val = c.find('main:v', ns)
                        t = c.get('t')
                        if val is not None:
                            v = val.text
                            if t == 's':
                                v = shared_strings[int(v)]
                            r_data.append(v)
                        else:
                            r_data.append(None)
                    rows.append(r_data)
                output[name] = rows
                
    with open('parsed_excel.json', 'w') as f:
        json.dump(output, f)
    print("Success")
except Exception as e:
    print("Error:", e)
