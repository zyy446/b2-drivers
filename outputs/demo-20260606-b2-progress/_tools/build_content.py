# -*- coding: utf-8 -*-
"""Generate the 8 content slides for the B2 progress deck.

Overwrites slide4/6/7/8/9/10/11/12 (the duplicated content slides) with
fully-authored OOXML. Visual chrome (logo, header tab, bottom wave) comes
from the slide layout, so each file only needs title + body shapes.

Palette is taken from the 西南交大 template: navy 1E437A, blue 59B4D7,
green 89CE56, plus a status amber/red. All coordinates in EMU.
"""
import os

SLIDES_DIR = r"F:\B2_drivers\outputs\demo-20260606-b2-progress\work\unpacked\ppt\slides"

W, H = 12192000, 6858000
NAVY = "1E437A"; BLUE = "59B4D7"; GREEN = "89CE56"
AMBER = "E8930C"; RED = "D9483B"
INK = "33404F"; MUTE = "6E7B89"; LINE = "D6DEE8"; CARD = "FFFFFF"; SOFT = "EEF4FA"

# content safe zone
X0 = 820000
X1 = 11372000
CW = X1 - X0           # 10552000
BODYTOP = 1240000
BODYBOT = 6060000


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rpr(sz, color, b=False, it=False, spc=None):
    a = f' sz="{sz}"'
    if b:
        a += ' b="1"'
    if it:
        a += ' i="1"'
    if spc is not None:
        a += f' spc="{spc}"'
    return (f'<a:rPr lang="zh-CN" altLang="en-US"{a} dirty="0">'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/></a:rPr>')


def run(text, sz, color, b=False, it=False, spc=None):
    return f'<a:r>{rpr(sz, color, b, it, spc)}<a:t>{esc(text)}</a:t></a:r>'


def para(runs, align="l", before=0, after=0, line=None, bullet=None,
         bullet_color=NAVY, marL=0, indent=0, end_sz=1400, end_color=INK):
    """runs: pre-built run xml string. bullet: None|'dot'|'num'|'none'."""
    pieces = [f'<a:pPr marL="{marL}" indent="{indent}" algn="{align}">']
    if line is not None:
        pieces.append(f'<a:lnSpc><a:spcPct val="{line}"/></a:lnSpc>')
    if before:
        pieces.append(f'<a:spcBef><a:spcPts val="{before}"/></a:spcBef>')
    if after:
        pieces.append(f'<a:spcAft><a:spcPts val="{after}"/></a:spcAft>')
    if bullet == "dot":
        pieces.append(f'<a:buClr><a:srgbClr val="{bullet_color}"/></a:buClr>'
                      f'<a:buFont typeface="Arial"/><a:buChar char="&#9642;"/>')
    elif bullet == "num":
        pieces.append(f'<a:buClr><a:srgbClr val="{bullet_color}"/></a:buClr>'
                      f'<a:buFont typeface="Arial"/><a:buAutoNum type="arabicPeriod"/>')
    else:
        pieces.append('<a:buNone/>')
    pieces.append('</a:pPr>')
    pieces.append(runs)
    pieces.append(f'<a:endParaRPr lang="zh-CN" altLang="en-US" sz="{end_sz}" dirty="0">'
                  f'<a:solidFill><a:srgbClr val="{end_color}"/></a:solidFill></a:endParaRPr>')
    return '<a:p>' + ''.join(pieces) + '</a:p>'


def textbox(sid, x, y, w, h, paras, anchor="t"):
    return (
        f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="tb{sid}"/>'
        f'<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
        f'<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" '
        f'rtlCol="0" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle/>'
        f'{"".join(paras)}</p:txBody></p:sp>'
    )


def rrect(sid, x, y, w, h, fill=None, line=None, line_w=12700, adj=7000,
          shadow=False, paras=None, anchor="ctr", lins=137160, tins=82296):
    sp = []
    if fill is not None:
        sp.append(f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>')
    else:
        sp.append('<a:noFill/>')
    if line is not None:
        sp.append(f'<a:ln w="{line_w}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>')
    else:
        sp.append('<a:ln><a:noFill/></a:ln>')
    if shadow:
        sp.append('<a:effectLst><a:outerShdw blurRad="100000" dist="38100" dir="5400000" '
                  'rotWithShape="0"><a:srgbClr val="1E437A"><a:alpha val="15000"/>'
                  '</a:srgbClr></a:outerShdw></a:effectLst>')
    body = ""
    if paras is not None:
        body = (f'<p:txBody><a:bodyPr wrap="square" lIns="{lins}" tIns="{tins}" '
                f'rIns="{lins}" bIns="{tins}" rtlCol="0" anchor="{anchor}">'
                f'<a:normAutofit/></a:bodyPr><a:lstStyle/>{"".join(paras)}</p:txBody>')
    else:
        body = '<p:txBody><a:bodyPr rtlCol="0" anchor="ctr"/><a:lstStyle/><a:p><a:endParaRPr lang="zh-CN"/></a:p></p:txBody>'
    return (
        f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="rr{sid}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm>'
        f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst></a:prstGeom>'
        f'{"".join(sp)}</p:spPr>{body}</p:sp>'
    )


def pill(sid, x, y, w, h, fill, text, sz=1200, color="FFFFFF"):
    p = para(run(text, sz, color, b=True), align="ctr", end_sz=sz, end_color=color)
    return rrect(sid, x, y, w, h, fill=fill, line=None, adj=50000, paras=[p],
                 anchor="ctr", lins=45720, tins=18288)


def table(sid, x, y, col_w, rows, row_h, header_fill=NAVY, header_color="FFFFFF"):
    """rows[0] = header. Each cell = (text, color, bold, align)."""
    grid = ''.join(f'<a:gridCol w="{w}"/>' for w in col_w)
    trs = []
    for ri, rowcells in enumerate(rows):
        is_h = ri == 0
        cells = []
        for ci, cell in enumerate(rowcells):
            text, color, bold, align = cell
            if is_h:
                fill = f'<a:solidFill><a:srgbClr val="{header_fill}"/></a:solidFill>'
            else:
                bg = CARD if ri % 2 == 1 else SOFT
                fill = f'<a:solidFill><a:srgbClr val="{bg}"/></a:solidFill>'
            p = para(run(text, 1300 if is_h else 1250, color, b=bold), align=align,
                     end_sz=1300, end_color=color)
            cells.append(
                f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>{p}</a:txBody>'
                f'<a:tcPr marL="73152" marR="73152" marT="18288" marB="18288" anchor="ctr">'
                f'{fill}</a:tcPr></a:tc>'
            )
        trs.append(f'<a:tr h="{row_h}">{"".join(cells)}</a:tr>')
    total_w = sum(col_w)
    return (
        f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{sid}" name="tbl{sid}"/>'
        f'<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>'
        f'<p:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{total_w}" cy="{row_h*len(rows)}"/></p:xfrm>'
        f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table">'
        f'<a:tbl><a:tblPr firstRow="1" bandRow="0"/><a:tblGrid>{grid}</a:tblGrid>'
        f'{"".join(trs)}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>'
    )


def card_block(idc, x, y, w, h, accent, header, lines, header_color=None,
               body_color=INK, accent_bar=True):
    """White card with a left accent bar, a colored header, and bullet lines."""
    shapes = []
    shapes.append(rrect(idc, x, y, w, h, fill=CARD, line=LINE, shadow=True, adj=5000))
    if accent_bar:
        shapes.append(rrect(idc + 1, x, y, 90000, h, fill=accent, line=None, adj=20000))
    pad = 300000
    tx = x + pad
    tw = w - pad - 200000
    ps = [para(run(header, 1700, header_color or accent, b=True), after=600,
               end_sz=1700, end_color=accent)]
    for ln in lines:
        ps.append(para(run(ln, 1330, body_color), bullet="dot", bullet_color=accent,
                       marL=260000, indent=-260000, before=300, line=104000,
                       end_sz=1330, end_color=body_color))
    shapes.append(textbox(idc + 2, tx, y + 260000, tw, h - 460000, ps, anchor="t"))
    return ''.join(shapes)


GRP = ('<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
       '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
       '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>')


def title_sp(text, kicker=None):
    t = (f'<p:sp><p:nvSpPr><p:cNvPr id="6" name="title"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
         f'<p:spPr><a:xfrm><a:off x="874059" y="170000"/><a:ext cx="9400000" cy="560000"/></a:xfrm>'
         f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
         f'<p:txBody><a:bodyPr wrap="square" rtlCol="0"><a:noAutofit/></a:bodyPr><a:lstStyle/>'
         f'{para(run(text, 2800, NAVY, b=True), end_sz=2800, end_color=NAVY)}</p:txBody></p:sp>')
    return t


def slide_xml(title, shapes, kicker=None):
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree>'
        f'{GRP}{title_sp(title)}{shapes}'
        '</p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


# ------------------------------------------------------------------ slides
def s_goal():
    # left bullets (目标) + right callout card (安全边界)
    lw = 5950000
    rx = X0 + lw + 360000
    rw = X1 - rx
    left = [
        para(run("总体目标", 1800, NAVY, b=True), after=500, end_sz=1800, end_color=NAVY),
    ]
    for t in [
        "在宇树 B2 四足机器人上开展 ROS1 Noetic 二次开发",
        "现阶段聚焦：上层传感器驱动与数据链路验证",
        "推进顺序：先雷达，后相机；本体 SDK 与运动控制后置",
        "验收口径：传感器数据进入 ROS 且可观察，而非“机器人能运动”",
    ]:
        left.append(para(run(t, 1450, INK), bullet="dot", bullet_color=BLUE,
                         marL=270000, indent=-270000, before=420, line=108000,
                         end_sz=1450, end_color=INK))
    lb = textbox(110, X0, BODYTOP, lw, 4400000, left)
    card = card_block(120, rx, BODYTOP, rw, 4350000, RED, "安全边界 · 当前不做",
                      ["不运行 B2 SDK 运动示例", "不发布 /cmd_vel",
                       "不让 B2 腿足运动", "不先做 SLAM / 导航 / 外参精标定"],
                      header_color=RED)
    return slide_xml("项目目标与当前范围", lb + card)


def s_hw():
    # 4 cards row + sensors panel
    gap = 250666
    cw = 2450000
    ch = 1620000
    xs = [X0 + i * (cw + gap) for i in range(4)]
    items = [("机器人平台", "宇树 B2 四足机器人"), ("工控机", "NUC · RTX 4070"),
             ("操作系统", "Ubuntu · ROS1 Noetic"), ("网络", "WiFi 局域网")]
    shapes = []
    sid = 100
    for (h, v), x in zip(items, xs):
        shapes.append(rrect(sid, x, BODYTOP, cw, ch, fill=SOFT, line=LINE, adj=8000, shadow=True))
        ps = [para(run(h, 1300, MUTE, b=True), align="ctr", after=400, end_sz=1300, end_color=MUTE),
              para(run(v, 1450, NAVY, b=True), align="ctr", end_sz=1450, end_color=NAVY)]
        shapes.append(textbox(sid + 1, x + 120000, BODYTOP + 360000, cw - 240000, ch - 600000, ps, anchor="ctr"))
        sid += 2
    # sensors panel
    py = BODYTOP + ch + 420000
    ph = 1820000
    shapes.append(rrect(200, X0, py, CW, ph, fill=CARD, line=LINE, adj=5000, shadow=True))
    shapes.append(rrect(201, X0, py, 90000, ph, fill=GREEN, adj=20000))
    ps = [para(run("传感器配置", 1700, NAVY, b=True), after=500, end_sz=1700, end_color=NAVY)]
    ps.append(para(run("雷达", 1450, GREEN, b=True) + run("：Livox MID360 、 RoboSense Airy", 1450, INK),
                   bullet="dot", bullet_color=GREEN, marL=270000, indent=-270000, before=300,
                   end_sz=1450, end_color=INK))
    ps.append(para(run("相机", 1450, BLUE, b=True) + run("：ZED 2i 深度相机 × 3（rear / front-up / front-down）", 1450, INK),
                   bullet="dot", bullet_color=BLUE, marL=270000, indent=-270000, before=320,
                   end_sz=1450, end_color=INK))
    shapes.append(textbox(202, X0 + 300000, py + 300000, CW - 560000, ph - 520000, ps, anchor="t"))
    return slide_xml("硬件与系统基线", ''.join(shapes))


def s_overview():
    # 3 big status cards + summary bar
    gap = 326000
    cw = 3300000
    cy = 1620000
    ch = 3050000
    xs = [X0, X0 + cw + gap, X0 + 2 * (cw + gap)]
    data = [
        ("Livox MID360", GREEN, "已完成", "点云 /livox/lidar 20 Hz", "IMU /livox/imu 200 Hz"),
        ("RoboSense Airy", GREEN, "已完成", "点云 10 Hz", "frame_id = airy_link"),
        ("ZED 2i × 3", RED, "阻塞", "USB3 接口不足", "深度相机无法在 USB2 打开"),
    ]
    shapes = []
    sid = 100
    for (name, color, status, l1, l2), x in zip(data, xs):
        shapes.append(rrect(sid, x, cy, cw, ch, fill=CARD, line=LINE, adj=5000, shadow=True))
        shapes.append(rrect(sid + 1, x, cy, cw, 150000, fill=color, adj=20000))
        ps = [para(run(name, 1700, NAVY, b=True), align="ctr", before=200, after=300,
                   end_sz=1700, end_color=NAVY)]
        shapes.append(textbox(sid + 2, x + 200000, cy + 360000, cw - 400000, 700000, ps, anchor="ctr"))
        shapes.append(pill(sid + 3, x + cw / 2 - 720000, cy + 1180000, 1440000, 470000, color, status, sz=1500))
        ps2 = [para(run(l1, 1230, INK), align="ctr", before=120, line=110000, end_sz=1230, end_color=INK),
               para(run(l2, 1230, MUTE), align="ctr", before=180, line=110000, end_sz=1230, end_color=MUTE)]
        shapes.append(textbox(sid + 4, x + 220000, cy + 1820000, cw - 440000, 1050000, ps2, anchor="t"))
        sid += 10
    # summary bar
    sy = cy + ch + 330000
    shapes.append(rrect(300, X0, sy, CW, BODYBOT - sy, fill=SOFT, line=None, adj=10000))
    ps = [para(run("小结", 1330, NAVY, b=True) +
               run("：雷达数据链路阶段已通过验收；ZED 多相机受 USB3 硬件阻塞，待硬件扩展后推进。",
                   1330, INK), align="l", end_sz=1330, end_color=INK)]
    shapes.append(textbox(301, X0 + 320000, sy, CW - 640000, BODYBOT - sy, ps, anchor="ctr"))
    return slide_xml("传感器数据链路 · 进度总览", ''.join(shapes))


def s_radar():
    col_w = [2520000, 3760000, 1430000, 1820000, 1020000]  # = 10550000
    rows = [
        [("传感器", "FFFFFF", True, "l"), ("话题 Topic", "FFFFFF", True, "l"),
         ("频率", "FFFFFF", True, "ctr"), ("frame_id", "FFFFFF", True, "l"),
         ("状态", "FFFFFF", True, "ctr")],
        [("MID360 点云", INK, False, "l"), ("/livox/lidar", INK, False, "l"),
         ("20 Hz", INK, False, "ctr"), ("livox_frame", INK, False, "l"), ("完成", GREEN, True, "ctr")],
        [("MID360 IMU", INK, False, "l"), ("/livox/imu", INK, False, "l"),
         ("200 Hz", INK, False, "ctr"), ("—", MUTE, False, "l"), ("完成", GREEN, True, "ctr")],
        [("Airy 点云", INK, False, "l"), ("/b2/sensors/airy/points", INK, False, "l"),
         ("10 Hz", INK, False, "ctr"), ("airy_link", INK, False, "l"), ("完成", GREEN, True, "ctr")],
    ]
    tb = table(100, X0, BODYTOP, col_w, rows, 560000)
    ty = BODYTOP + 560000 * 4 + 320000
    ps = [para(run("验证要点", 1600, NAVY, b=True), after=400, end_sz=1600, end_color=NAVY)]
    for t in [
        "双网卡强制路由问题已排查（MID360 与 Airy 同源）",
        "Airy 修复 frame_id 字段位置：driver.frame_id → ros.ros_frame_id",
        "RViz 可见两路点云；已记录仓库 / commit / 启动命令 / 配置文件",
    ]:
        ps.append(para(run(t, 1380, INK), bullet="dot", bullet_color=GREEN,
                       marL=270000, indent=-270000, before=300, line=106000,
                       end_sz=1380, end_color=INK))
    body = textbox(200, X0, ty, CW, BODYBOT - ty, ps)
    return slide_xml("雷达数据链路（已完成验收）", tb + body)


def s_zed():
    gap = 400000
    colw = (CW - gap) // 2
    lx, rx = X0, X0 + colw + gap
    left = card_block(100, lx, BODYTOP, colw, 4350000, BLUE, "现状与序列号",
                      ["rear = 32046726（已确认，USB3 正常基线）",
                       "front 候选 = 35616220 / 34648604（物理角色待确认）",
                       "launch 参数转发 bug 已修复（6 个文件）",
                       "serial_number=0 仅自动开一台，不能枚举多机"],
                      header_color=BLUE)
    right = card_block(120, rx, BODYTOP, colw, 4350000, RED, "USB3 硬阻断",
                       ["NUC 仅 1 个 USB3 口；两台 front 挂 USB2(480M) hub",
                        "ZED SDK v4.2.5 拒绝在 USB2 打开深度相机",
                        "降分辨率 / FPS 均无效",
                        "需供电 USB3 hub 或主板排针扩展（硬件依赖，无软件绕过）"],
                       header_color=RED)
    return slide_xml("ZED 多相机 · 当前阻塞", left + right)


def s_issues():
    gap = 300000
    cw = (CW - 2 * gap) // 3
    ch = 4150000
    xs = [X0 + i * (cw + gap) for i in range(3)]
    data = [
        (GREEN, "已修复", "launch 参数转发",
         ["zed_*_test.launch 及 hardwares 中间层未声明转发 zed_serial_number",
          "命令行传参被丢弃", "已修复 6 处文件，序列号可正确传递"]),
        (AMBER, "待持久化", "雷达强制路由",
         ["MID360 / Airy 用 ip route replace 临时路由", "工控机重启后失效",
          "计划由 b2_tools 脚本化 / 持久化"]),
        (AMBER, "待确认", "第三个雷达",
         ["用户提到“三个雷达”", "当前记录仅 MID360 与 Airy 两台", "第三个型号待核实"]),
    ]
    shapes = []
    sid = 100
    for (color, status, head, lines), x in zip(data, xs):
        shapes.append(rrect(sid, x, BODYTOP, cw, ch, fill=CARD, line=LINE, adj=5000, shadow=True))
        shapes.append(rrect(sid + 1, x, BODYTOP, cw, 130000, fill=color, adj=20000))
        shapes.append(pill(sid + 2, x + 300000, BODYTOP + 320000, 1320000, 440000, color, status, sz=1300))
        ps = [para(run(head, 1600, NAVY, b=True), before=200, after=300, end_sz=1600, end_color=NAVY)]
        for ln in lines:
            ps.append(para(run(ln, 1280, INK), bullet="dot", bullet_color=color,
                           marL=250000, indent=-250000, before=280, line=106000,
                           end_sz=1280, end_color=INK))
        shapes.append(textbox(sid + 3, x + 300000, BODYTOP + 900000, cw - 560000, ch - 1100000, ps, anchor="t"))
        sid += 10
    return slide_xml("关键问题与处理", ''.join(shapes))


def s_mapping():
    gap = 400000
    colw = (CW - gap) // 2
    lx, rx = X0, X0 + colw + gap
    ch = 3700000
    left = card_block(100, lx, BODYTOP, colw, ch, GREEN, "Mapping A · 先跑通",
                      ["仅用 MID360 做首次全局 SLAM",
                       "话题：/livox/lidar + /livox/imu",
                       "目标：打通链路、调试 TF 与外参"],
                      header_color=GREEN)
    right = card_block(120, rx, BODYTOP, colw, ch, BLUE, "Mapping B · 工程化",
                       ["TF / 滤波 / 局部感知稳定后启用",
                        "融合点云（MID360 地面回波先滤除）",
                        "视觉警戒线 / 深度点云为可选，待 ZED USB3 就绪"],
                       header_color=BLUE)
    ny = BODYTOP + ch + 300000
    shapes = [left, right, rrect(200, X0, ny, CW, BODYBOT - ny, fill=SOFT, adj=10000)]
    ps = [para(run("说明", 1300, NAVY, b=True) +
               run("：MID360 斜装可用于 SLAM（需正确 TF），地面回波需滤除；Airy 先作水平局部感知。",
                   1300, INK), end_sz=1300, end_color=INK)]
    shapes.append(textbox(201, X0 + 320000, ny, CW - 640000, BODYBOT - ny, ps, anchor="ctr"))
    return slide_xml("两档建图策略（2026-06-06 决策）", ''.join(shapes))


def s_next():
    gap = 400000
    colw = (CW - gap) // 2
    lx, rx = X0, X0 + colw + gap
    ch = 4350000
    left = card_block(100, lx, BODYTOP, colw, ch, NAVY, "工作空间 b2_ws",
                      ["已验证入口：b2_sensors（雷达驱动 + 测试 launch）",
                       "third_party：livox_ros_driver2、rslidar_sdk",
                       "增量演进 → b2_tools / b2_bringup / b2_description / b2_slam / b2_perception",
                       "原则：不一次性重构已跑通入口"],
                      header_color=NAVY)
    # right: numbered next steps
    shapes = [left, rrect(120, rx, BODYTOP, colw, ch, fill=CARD, line=LINE, adj=5000, shadow=True),
              rrect(121, rx, BODYTOP, 90000, ch, fill=GREEN, adj=20000)]
    ps = [para(run("下一步", 1700, NAVY, b=True), after=500, end_sz=1700, end_color=NAVY)]
    for t in [
        "b2_tools：雷达路由检查 / 应用脚本（持久化）",
        "b2_description + b2_bringup：TF 与雷达 bringup",
        "b2_slam：Mapping A（MID360）",
        "b2_perception：地面滤波 → 融合点云（Mapping B）",
        "ZED：待 USB3 硬件就绪后做多相机角色确认",
    ]:
        ps.append(para(run(t, 1330, INK), bullet="num", bullet_color=GREEN,
                       marL=360000, indent=-360000, before=320, line=106000,
                       end_sz=1330, end_color=INK))
    shapes.append(textbox(122, rx + 300000, BODYTOP + 280000, colw - 560000, ch - 460000, ps, anchor="t"))
    return slide_xml("工程结构与下一步", ''.join(shapes))


BUILD = {
    "slide4.xml": s_goal,
    "slide6.xml": s_hw,
    "slide7.xml": s_overview,
    "slide8.xml": s_radar,
    "slide9.xml": s_zed,
    "slide10.xml": s_issues,
    "slide11.xml": s_mapping,
    "slide12.xml": s_next,
}

for fname, fn in BUILD.items():
    path = os.path.join(SLIDES_DIR, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(fn())
    print(f"wrote {fname}")
print("done")
