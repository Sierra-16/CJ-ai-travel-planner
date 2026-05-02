import requests
import json
import csv
from pathlib import Path


CSV_FILE = Path(__file__).with_name("attractions.csv")
CSV_HEADERS = [
    "province_name",
    "poi_id",
    "name",
    "district",
    "zone",
    "level",
    "score",
    "comment_count",
    "price",
    "price_type",
    "is_free",
    "cover_image",
    "detail_url",
    "tags",
    "features",
    "open_status",
    "distance",
    "latitude",
    "longitude",
    "heat_score",
]

def spider(page: int, cacode: int, region: str):
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9",
        "content-type": "application/json",
        "cookieorigin": "https://you.ctrip.com",
        "origin": "https://you.ctrip.com",
        "priority": "u=1, i",
        "referer": "https://you.ctrip.com/",
        "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
        "x-ctx-ubt-pageid": "10650142842",
        "x-ctx-ubt-pvid": "12",
        "x-ctx-ubt-sid": "5",
        "x-ctx-ubt-vid": "1776220242868.90b8DNMGDSyh",
        "x-ctx-wclient-req": "d78995b683587688996b9d18fea804f3"
    }
    cookies = {
        "UBT_VID": "1776220242868.90b8DNMGDSyh",
        "MKT_CKID": "1776220243008.x7o99.pdc0",
        "_ga": "GA1.1.1869130241.1776220248",
        "GUID": "09031161219920962379",
        "_RGUID": "d9cdc598-3ef1-4759-977f-b55362615fbf",
        "nfes_isSupportWebP": "1",
        "StartCity_Pkg": "PkgStartCity=2",
        "cticket": "FBBF6696754353643F9485E336DA3E4E14914411BF90DCC036E740E6DDA0A8CA",
        "login_type": "0",
        "login_uid": "132ABFFCCD050447632E3455747A4C79",
        "DUID": "u=0F307D56C09D32D1954EF86E2640ACEE&v=0",
        "IsNonUser": "F",
        "AHeadUserInfo": "VipGrade=0&VipGradeName=%C6%D5%CD%A8%BB%E1%D4%B1&UserName=&NoReadMessageCount=0",
        "_udl": "708D70C2B179E2F91CC5ED1C2CCE362D",
        "_PRO_sso_lat_assertion_": "76478300bc20002a6a1f755d3cb13b83a28600aaf31f2afb85faf72762ceb806a3b3328f4102fd5f822a06e35b2d707d43d8efff85e0c76ffb8155bf3e0128093233c2748d7339581b6ef899eb9bced26b3a608aa58ccb47923a471a6b7daaea9e75dea5befd417612d44a94b27362b98c4a9def5c40ab2d9dc5815682191c71",
        "_PRO_sso_lat_assertion_signature_": "0400aa2e652327d4c1ebc135a4b26ffbd2b04c28326774d97cfa53f33dc34e22921b44d132c5fffa6cc040ef26079450e404cffd7a3beded6b422bfb7c72f65ecb92b5c7e33a0c332743145bb1f4fd9036f8076ef410bfe734caeed866de8881b1c8cafe2c4c25d2e0c5befe5bf921622da77ae3edab28e97df7eda2ebc09b7b",
        "Hm_lvt_a8d6737197d542432f4ff4abc6e06384": "1776220243,1777119260",
        "HMACCOUNT": "2EBAC2E15294022F",
        "MKT_Pagesource": "PC",
        "Hm_lpvt_a8d6737197d542432f4ff4abc6e06384": "1777119980",
        "Session": "smartlinkcode=U130727&smartlinklanguage=zh&SmartLinkKeyWord=&SmartLinkQuary=&SmartLinkHost=",
        "Union": "AllianceID=4902&SID=130727&OUID=&createtime=1777119980&Expires=1777724779811",
        "_ga_5DVRDQD429": "GS2.1.s1777119980$o2$g0$t1777119989$j51$l0$h1507295511",
        "_ga_B77BES1Z8Z": "GS2.1.s1777119980$o2$g0$t1777119989$j51$l0$h0",
        "_ga_9BZF483VNQ": "GS2.1.s1777119980$o2$g0$t1777119989$j51$l0$h0",
        "_jzqco": "%7C%7C%7C%7C1777119260227%7C1.345482554.1776220243002.1777119992754.1777119996166.1777119992754.1777119996166.undefined.0.0.53.53",
        "_bfa": "1.1776220242868.90b8DNMGDSyh.1.1777119995846.1777120002232.5.13.before_page_ready"
    }
    url = "https://m.ctrip.com/restapi/soa2/18109/json/getAttractionList"
    params = {
        "_fxpcqlniredt": "09031161219920962379",
        "x-traceID": "09031161219920962379-1777120049763-1723581"
    }
    data = {
        "head": {
            "cid": "09031161219920962379",
            "ctok": "",
            "cver": "1.0",
            "lang": "01",
            "sid": "8888",
            "syscode": "999",
            "auth": "",
            "xsid": "",
            "extension": []
        },
        "scene": "online",
        "districtId": cacode,
        "index": page,
        "sortType": 1,
        "count": 10,
        "filter": {
            "filterItems": []
        },
        "coordinate": {
            "latitude": 23.226153,
            "longitude": 113.977192,
            "coordinateType": "WGS84"
        },
        "returnModuleType": "product"
    }
    data = json.dumps(data, separators=(',', ':'))
    response = requests.post(url, headers=headers, cookies=cookies, params=params, data=data)
    datalist = response.json()
    attractionList = datalist["attractionList"]
    write_attractions_to_csv(attractionList, region)
    print(f"已写入 {len(attractionList)} 条到 {CSV_FILE}")

def build_attraction_row(item, region):
    card = item.get("card", {})
    coordinate = card.get("coordinate", {}) or {}

    tags = card.get("tagNameList", []) or []
    features = card.get("shortFeatures", []) or []

    return [
        region,
        card.get("poiId"),
        card.get("poiName"),
        card.get("districtName"),
        card.get("zoneName"),
        card.get("sightLevelStr"),
        card.get("commentScore"),
        card.get("commentCount"),
        card.get("price"),
        card.get("priceTypeDesc"),
        card.get("isFree"),
        card.get("coverImageUrl"),
        card.get("detailUrl"),
        ", ".join(tags),
        ", ".join(features),
        card.get("openStatus"),
        card.get("distanceStr"),
        coordinate.get("latitude"),
        coordinate.get("longitude"),
        card.get("heatScore"),
    ]


def write_attractions_to_csv(attraction_list, region, file_path=CSV_FILE):
    is_new_file = not file_path.exists()

    with file_path.open("a", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        if is_new_file:
            writer.writerow(CSV_HEADERS)

        for item in attraction_list:
            writer.writerow(build_attraction_row(item, region))

region_dict = {
    "北京": 1,
    "河北": 100059,
    "山西": 100056,
    "辽宁": 100061,
    "黑龙江": 100055,
    "吉林": 100031,
    "江苏": 100066,
    "浙江": 100065,
    "安徽": 100068,
    "福建": 100038,
    "江西": 100054,
    "山东": 100039,
    "河南": 100058,
    "湖北": 100067,
    "湖南": 100053,
    "广东": 100051,
    "海南": 100001,
    "四川": 100009,
    "贵州": 100064,
    "云南": 100007,
    "陕西": 100057,
    "甘肃": 100060,
    "青海": 100032,
    "新疆": 100008,
    "台湾": 100076,
    "内蒙古": 100062,
    "广西": 100052,
    "西藏": 100003,
    "宁夏": 100063,
    "天津": 154,
    "上海": 2,
    "重庆": 158,
    "香港": 38,
    "澳门": 39,
}


if __name__ == "__main__":
 pass