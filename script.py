import pandas as pd

input_excel = r"adatok.xlsx"
output_xml = r"C:\Users\dis6765\Desktop\shema.xml"

df = pd.read_excel(input_excel, header=None)

intezet_map = {
    "Műszaki Intézet": "35",
    "Neveléstudományi Intézet": "33",
    "Rippl-Rónai Művészeti Intézet": "34",
    "Növénytermesztési-tudományok Intézet": "31",
    "Növényvédelmi Intézet": "31",
    "Állattenyésztési Tudományok Intézet": "31",
    "Agrár- és Élelmiszergazdasági Intézet": "31",
    "Élettani és Takarmányozástani Intézet": "31",
    "Vadgazdálkodási és Természetvédelmi Intézet": "31",
    "Állattenyésztési tudományok Doktori Iskola": "36",
    "Fenntartható Fejlesztés és Gazdálkodás Intézet": "32",
    "Gazdaságtudományi Intézet": "32",
    "Vidékfejlesztés és Fenntartható Gazdaság Intézet": "32",
    "Üzleti Szabályozás és Információmenedzsment Intézet": "32",
    "Gazdálkodás- és Szervezéstudományok Doktori Iskola": "36",
    "Nemzetközi Hallgatói Ügyek Központ": "39",
    "Kaposvári Campus": "39"
}

with open(output_xml, "w", encoding="utf-8") as f:

    f.write("<p-file-20>\n")

    for i in range(1, 2202):

        row = df.iloc[i]

        stat = "A" if row[12] == "Állami ösztöndíjas" else "K"

        hol = intezet_map.get(row[14], "39")

        s = f"{stat}${row[10]}${row[11]}"

        f.write("<patron-record>\n")

        f.write("<z303>\n")
        f.write("<match-id-type>00</match-id-type>\n")
        f.write(f"<match-id>{row[1]}</match-id>\n")
        f.write("<record-action>I</record-action>\n")
        f.write(f"<z303-id>{row[1]}</z303-id>\n")
        f.write("<z303-user-type>REG</z303-user-type>\n")
        f.write("<z303-con-lng>HUN</z303-con-lng>\n")
        f.write(f"<z303-name>{row[0]}</z303-name>\n")
        f.write(f"<z303-birth-date>{row[4]}</z303-birth-date>\n")
        f.write(f"<z303-field-3>{row[2]}</z303-field-3>\n")
        f.write(f"<z303-birthplace>{row[3]}</z303-birthplace>\n")
        f.write("</z303>\n")

        f.write("<z304>\n")
        f.write("<record-action>I</record-action>\n")
        f.write(f"<z304-id>{row[1]}</z304-id>\n")
        f.write("<z304-sequence>01</z304-sequence>\n")
        f.write(f"<z304-address-0>{row[0]}</z304-address-0>\n")
        f.write(f"<z304-address-1>{row[6]}</z304-address-1>\n")
        f.write(f"<z304-address-2>{row[7]}</z304-address-2>\n")
        f.write(f"<z304-zip>{row[5]}</z304-zip>\n")
        f.write(f"<z304-email-address>{row[8]}</z304-email-address>\n")
        f.write(f"<z304-telephone>{row[9]}</z304-telephone>\n")
        f.write("<z304-date-from>20260202</z304-date-from>\n")
        f.write("<z304-date-to>21120130</z304-date-to>\n")
        f.write("<z304-address-type>02</z304-address-type>\n")
        f.write("</z304>\n")

        for lib in ["PAK50", "KK"]:
            f.write("<z305>\n")
            f.write("<record-action>I</record-action>\n")
            f.write(f"<z305-id>{row[1]}</z305-id>\n")
            f.write(f"<z305-sub-library>{lib}</z305-sub-library>\n")
            f.write(f"<z305-bor-status>{hol}</z305-bor-status>\n")
            f.write("<z305-registration-date>20260202</z305-registration-date>\n")
            f.write("<z305-expiry-date>20260203</z305-expiry-date>\n")
            f.write("<z305-delinq-1>05</z305-delinq-1>\n")
            f.write(f"<z305-field-1>{s}</z305-field-1>\n")
            f.write("<z305-field-2>Aktív</z305-field-2>\n")
            f.write("<z305-field-3>importálva 20260202-án </z305-field-3>\n")
            f.write("</z305>\n")

        for keytype in ["00", "01", "02"]:
            f.write("<z308>\n")
            f.write("<record-action>I</record-action>\n")
            f.write(f"<z308-key-type>{keytype}</z308-key-type>\n")
            f.write(f"<z308-key-data>{row[1]}</z308-key-data>\n")
            f.write(f"<z308-verification>{row[1]}</z308-verification>\n")
            f.write("<z308-verification-type>01</z308-verification-type>\n")
            f.write("<z308-status>AC</z308-status>\n")
            f.write("<z308-encryption>H</z308-encryption>\n")
            f.write("</z308>\n")

        f.write("</patron-record>\n")

    f.write("</p-file-20>\n")