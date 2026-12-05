# -*- coding: utf-8 -*-
"""ch1-2「操作系统发展」纵向演化图（第二版）。

节点史实依据 toastytech.com/guis 时间线与分类页；移动系统与国产系统的年份
依据维基百科条目；界面截图取自 toastytech、Wikimedia Commons 与 Internet Archive。
"""

# 谱系列（仅作视觉分组，不显示列标题）：Xerox 归 Apple 列，DOS 归 Windows 列
LANES = [
    ("cli",     60),
    ("apple",  188),
    ("ms",     316),
    ("ibm",    444),
    ("unix",   572),
    ("open",   700),
    ("mobile", 828),
    ("china",  956),
]
LX = {k: x for k, x in LANES}
LIDX = {k: i for i, (k, _) in enumerate(LANES)}

# 纵轴按节点先后等间距排列，不按年份线性铺开，避免图被拉得过长
Y0, ROW_H = 70, 52
X_NODE = 42                          # 节点中心相对列左缘的偏移
LOGO = 22                            # 节点 logo 边长


XK = "logo_icoxerox.gif"
AK = "logo_icoapple.gif"
WK = "logo_icowindows.gif"
OK = "logo_icoos2.gif"
UK = "logo_icolinux.gif"
DOSK = "doslogo2.svg"
OS2K = "os2logo.svg"
UNIXK = "unixcli.svg"

# 节点：id, year, lane, name, logo, milestone, desc, img, cap, ref
# label 可选，用 | 指定图中换行，仅影响显示，不影响史实名称。
NODES = [
    dict(id="unix69", year=1969, lane="cli", name="Unix（研究版）", label="Unix|研究版", logo=UNIXK, milestone=True,
         desc="1969 年，肯·汤普逊与丹尼斯·里奇在贝尔实验室开始开发 Unix。早期版本运行在 PDP-7 上，以命令行和分时多任务为核心，没有图形界面，却确立了此后类 Unix 系统的基本形态。",
         img="unixv6.png", cap="Unix 第六版源码目录在 PDP-11 模拟器中的命令行画面（截图为后续版本，非 1969 年原始画面；Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Version_6_Unix_SIMH_PDP11_Emulation_Source.png"),
    dict(id="pcdos1", year=1981, lane="ms", name="IBM PC DOS 1.0", label="IBM PC DOS|1.0", logo=DOSK, milestone=True,
         desc="1981 年 8 月，IBM 推出 IBM PC，并配套发布 PC DOS 1.0。它是以命令行为主的单用户磁盘操作系统，没有图形界面；微软同时销售的 MS-DOS 与其同源，成为此后 Windows 的底层环境。",
         img="pcdos1.png", cap="IBM PC DOS 1.0 启动后的命令行界面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:IBM_PC_DOS_1.0_screenshot.png"),

    dict(id="alto", year=1973, lane="apple", name="Xerox Alto", logo=XK, milestone=True,
         desc="1973 年 4 月，第一台可运行的 Alto 在施乐帕洛阿尔托研究中心完成。它首次把三键鼠标、位图显示、图形窗口与以太网集合到一起。",
         img="altosystem.jpg", cap="Xerox Alto 计算机系统（toastytech 收录）。", ref="toastytech/guis/alto.html"),
    dict(id="star", year=1981, lane="apple", name="Xerox Star", logo=XK, milestone=True,
         desc="1981 年 6 月，施乐推出 Star 作为 Alto 的商业后继，带来可双击图标、重叠窗口、对话框与 1024×768 单色显示。",
         img="bigstar.jpg", cap="Xerox Star 界面（toastytech 收录）。", ref="toastytech/guis/star.html"),

    dict(id="lisa", year=1983, lane="apple", name="Apple Lisa", logo=AK, milestone=True,
         desc="1983 年 1 月，苹果推出 Lisa，其显著特性是下拉菜单与菜单栏。",
         img="biglisa.jpg", cap="Apple Lisa 界面（toastytech 收录）。", ref="toastytech/guis/lisa.html"),
    dict(id="mac", year=1984, lane="apple", name="Macintosh", logo=AK, milestone=True,
         desc="1984 年 1 月，苹果推出 Macintosh，把图形界面带入大众市场；其界面沿用多年。",
         img="bigmac1.gif", cap="1984 年 Macintosh 界面（toastytech 收录）。", ref="toastytech/guis/macos1.html",
         video="1984.mp4"),
    dict(id="macii", year=1987, lane="apple", name="Macintosh II", logo=AK, milestone=False,
         desc="1987 年 3 月，苹果推出第一台彩色 Macintosh——Macintosh II，支持 640×480 256 色。",
         img="bigmac1.gif", cap="早期 Macintosh 图形界面（toastytech 收录；非 Macintosh II 专用截图）。", ref="toastytech/guis/macos1.html"),
    dict(id="macos8", year=1997, lane="apple", name="Mac OS 8", logo=AK, milestone=False,
         desc="1997 年 7 月，Mac OS 8 发布，在不到两周内售出 125 万份，成为当时最畅销的软件。",
         img="bigmacos81.gif", cap="Mac OS 8.1 界面（toastytech 收录）。", ref="toastytech/guis/macos81.html"),
    dict(id="osx", year=2000, lane="apple", name="Mac OS X / Aqua", label="Mac OS X|Aqua", logo=AK, milestone=True,
         desc="1999 年 3 月苹果发布基于 Unix 的 Mac OS X Server；2000 年 1 月公布全新界面 Aqua，成为随后 Mac OS X 客户端的外观基础。",
         img="bigaqua.jpg", cap="苹果 Aqua 界面（toastytech 收录）。", ref="toastytech/guis/osx.html"),

    dict(id="win1983", year=1983, lane="ms", name="Windows 宣布", logo=WK, milestone=False,
         desc="1983 年，微软宣布为 IBM PC 开发名为 Windows 的程序，但直到 1985 年才正式发布；当时承诺支持重叠与可调整大小的窗口。",
         img="win1983.jpg", cap="1983 年 Windows 演示（toastytech 收录）。", ref="toastytech/guis/win1983.html"),
    dict(id="win1", year=1985, lane="ms", name="Windows 1.0", logo=WK, milestone=False,
         desc="1985 年 8 月，微软发布第一版 Windows。窗口不能重叠，只能平铺，屏幕底部保留区域用于放置最小化后的程序图标。",
         img="win101executive.png", cap="Windows 1.01 的 MS-DOS Executive（toastytech 收录）。", ref="toastytech/guis/win101.html"),
    dict(id="win2", year=1987, lane="ms", name="Windows 2.03", logo=WK, milestone=False,
         desc="1987 年，微软发布 Windows 2.03，终于支持可调整大小与重叠的窗口，并增加新的窗口控制。",
         img="win203executive.png", cap="Windows 2.03 的 MS-DOS Executive（toastytech 收录）。", ref="toastytech/guis/win203.html"),
    dict(id="win3", year=1990, lane="ms", name="Windows 3.0", logo=WK, milestone=True,
         desc="1990 年 5 月，微软发布 Windows 3.0，采用 Program Manager 外壳，是 Windows 走向广泛使用的起点。",
         img="win30progman.png", cap="Windows 3.0 的 Program Manager（toastytech 收录）。", ref="toastytech/guis/win30.html"),
    dict(id="msdos5", year=1991, lane="ms", name="MS-DOS 5.0", label="MS-DOS|5.0", logo=DOSK, milestone=True,
         desc="1991 年 6 月，微软发布 MS-DOS 5.0。它更充分地利用扩展内存与高内存区（HMA），并加入 DOS Shell、任务切换器、Undelete 和 QBASIC，是 DOS 走向成熟的重要一步；Windows 3.1 等图形环境仍可运行在 DOS 之上。",
         img="msdos5_pc5150.jpg", cap="IBM PC 5150 的绿色单色显示器上运行的 MS-DOS 5.0（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:IBM_PC_5150.jpg",
         video="Silly MS-DOS 5 Promo Video.mp4"),
    dict(id="win31", year=1992, lane="ms", name="Windows 3.1", logo=WK, milestone=False,
         desc="1992 年 3 月，微软推出 Windows 3.1。用户界面与 3.0 基本相同，但加入了多媒体增强。",
         img="win31default.png", cap="Windows 3.1 默认界面（toastytech 收录）。", ref="toastytech/guis/win31.html"),
    dict(id="nt31", year=1993, lane="ms", name="Windows NT 3.1", label="Windows NT|3.1", logo=WK, milestone=True,
         desc="1993 年 5 月，微软发布首个 Windows NT 版本——32 位操作系统，版本号定为 3.1，界面与普通 Windows 3.1 相同。",
         img="nt31about.png", cap="Windows NT 3.1 界面（toastytech 收录）。", ref="toastytech/guis/nt31.html"),
    dict(id="win95", year=1995, lane="ms", name="Windows 95", label="Windows|95", logo=WK, milestone=True,
         desc="1995 年 8 月 24 日，微软推出 Windows 95。它把开始菜单、任务栏等元素带入主流桌面，并直接与 MS-DOS 和 Windows 3.1 保持兼容。",
         img="win95desktop.png", cap="Windows 95 默认桌面（toastytech 收录）。", ref="toastytech/guis/win95.html",
         video="Windows 95 launch video 60s.mp4"),
    dict(id="nt4", year=1996, lane="ms", name="Windows NT 4.0", logo=WK, milestone=False,
         desc="1996 年，微软发布 Windows NT 4.0，采用与 Windows 95 相同的用户界面。",
         img="nt4welcome.png", cap="Windows NT 4.0 界面（toastytech 收录）。", ref="toastytech/guis/nt4.html"),
    dict(id="win98", year=1998, lane="ms", name="Windows 98", label="Windows|98", logo=WK, milestone=False,
         desc="1998 年 6 月 25 日，微软发布 Windows 98。Internet Explorer 浏览器开始承担 Windows 外壳的角色。",
         img="win98desk.png", cap="Windows 98 桌面（toastytech 收录）。", ref="toastytech/guis/win98.html",
         video="A strange commercial (from VHS tape) for Windows 98!.mp4"),
    dict(id="w2k", year=2000, lane="ms", name="Windows 2000", label="Windows|2000", logo=WK, milestone=False,
         desc="2000 年 2 月 17 日，Windows 2000（即 Windows NT 5.0）上市；在 NT 内核上，Internet Explorer 全面接管 Windows NT 的界面。",
         img="w2klogon.png", cap="Windows 2000 登录界面（toastytech 收录）。", ref="toastytech/guis/w2k.html"),
    dict(id="xp", year=2001, lane="ms", name="Windows XP", logo=WK, milestone=True,
         desc="2001 年 10 月 25 日，微软发布 Windows XP（Windows NT 5.1），是消费线与 NT 内核合流后的版本。",
         img="wxpdefaultdesk.png", cap="Windows XP 默认桌面（toastytech 收录）。", ref="toastytech/guis/wxp.html"),
    dict(id="vista", year=2007, lane="ms", name="Windows Vista", logo=WK, milestone=False,
         desc="2007 年 1 月 30 日，微软发布 Windows Vista（NT 6.0），引入硬件加速渲染的三维界面。",
         img="winvista.gif", cap="Windows Vista 界面（toastytech 收录）。", ref="toastytech/guis/winvista.html"),
    dict(id="win7", year=2009, lane="ms", name="Windows 7", logo=WK, milestone=True,
         desc="2009 年 7 月，Windows 7（NT 6.1）发布。相对 Vista 变化不大，但改变了任务栏交互，可将图标固定到任务栏。",
         img="win7default.jpg", cap="Windows 7 默认桌面（toastytech 收录）。", ref="toastytech/guis/win7.html"),
    dict(id="win8", year=2012, lane="ms", name="Windows 8", logo=WK, milestone=True,
         desc="2012 年 8 月，微软发布 Windows 8（NT 6.2），在传统桌面之上叠加面向移动设备的 Modern UI，并取消桌面模式的开始菜单。",
         img="win8metro.png", cap="Windows 8 的 Modern UI 界面（toastytech 收录）。", ref="toastytech/guis/win8.html"),
    dict(id="win10", year=2015, lane="ms", name="Windows 10", logo=WK, milestone=False,
         desc="2015 年 7 月，Windows 10 发布，基本回归传统桌面，Metro 应用窗口可以重叠，开始菜单融合了 Windows 8 开始屏幕的内容。",
         img="win10start.png", cap="Windows 10 开始菜单（toastytech 收录）。", ref="toastytech/guis/win10.html"),
    dict(id="win11", year=2021, lane="ms", name="Windows 11", logo=WK, milestone=False,
         desc="2021 年 10 月，微软发布 Windows 11，更改开始菜单、将任务栏图标居中，并提高硬件要求。",
         img="win11desktop.png", cap="Windows 11 桌面（toastytech 收录）。", ref="toastytech/guis/win11.html"),

    dict(id="os211", year=1988, lane="ibm", name="OS/2 1.1", logo=OK, milestone=False,
         desc="1988 年 10 月，IBM 发布 OS/2 1.10 标准版，增加由微软编写、外观类似 Windows 2 的 Presentation Manager 图形界面。",
         img="os211filesystem.png", cap="OS/2 1.1 界面（toastytech 收录）。", ref="toastytech/guis/os211.html"),
    dict(id="os220", year=1992, lane="ibm", name="OS/2 2.0", logo=OK, milestone=True,
         desc="1992 年春，IBM 发布 OS/2 2.0，是真正的 32 位操作系统，引入面向对象、与系统深度集成的 Workplace Shell 界面。",
         img="os220desktop.png", cap="OS/2 2.0 Workplace Shell 桌面（toastytech 收录）。", ref="toastytech/guis/os220.html"),
    dict(id="os24", year=1996, lane="ibm", name="OS/2 Warp 4", logo=OK, milestone=False,
         desc="1996 年，IBM 发布 OS/2 Warp 4，对 Workplace Shell 做了大幅外观更新。",
         img="bigos24.gif", cap="OS/2 Warp 4 界面（toastytech 收录）。", ref="toastytech/guis/os24.html"),

    dict(id="sunview", year=1988, lane="unix", name="SunOS / SunView", label="SunOS|SunView", logo=UK, milestone=False,
         desc="SunOS 3.5（1988 年 1 月）使用 SunView / Suntools 桌面。toastytech 指出，1980 年代初 Sun 工作站与 Xerox Star、Apple Lisa 等竞争，面向企业而非个人。",
         img="sv35defualt.png", cap="SunOS 3.5 的 SunView 桌面（toastytech 收录）。", ref="toastytech/guis/sv35.html"),
    dict(id="decwin", year=1988, lane="unix", name="DECWindows", logo=UK, milestone=False,
         desc="toastytech 收录的 VAX 大型机窗口系统 DECWindows。此前 VAX 多使用字符终端与 telnet 客户端。",
         img="DWabout.png", cap="DECWindows 的 About 对话框（toastytech 收录）。", ref="toastytech/guis/DWindows.html"),
    dict(id="openwin", year=1990, lane="unix", name="OpenWindows 2", logo=UK, milestone=False,
         desc="SunOS 4.1.1（1990 年，也称 Solaris 1.0）同时包含 OpenWindows 2 与 SunView 桌面，用户登录时可选择环境。",
         img="ow2default.png", cap="OpenWindows 2 在 SunOS 4.1.1 上的默认桌面（toastytech 收录）。", ref="toastytech/guis/ow2.html"),
    dict(id="irix", year=1998, lane="unix", name="IRIX Interactive Desktop", label="IRIX 6.5|Desktop", logo=UK, milestone=False,
         desc="IRIX 是 SGI 为其高端图形工作站编写的 Unix 系统，Interactive Desktop 6.5 是 toastytech 收录的桌面版本。",
         img="irixtoolchest.png", cap="IRIX Interactive Desktop 6.5 的 Toolchest（toastytech 收录）。", ref="toastytech/guis/irix.html"),
    dict(id="solaris8", year=2000, lane="unix", name="Solaris 8 CDE", label="Solaris 8|CDE", logo=UK, milestone=True,
         desc="2000 年 2 月发布的 Solaris 8 同时提供 CDE（公共桌面环境）与 OpenWindows；CDE 是多家 Unix 厂商共同采用的桌面标准。",
         img="solcdegeneral.png", cap="Solaris 8 的 CDE 桌面（toastytech 收录）。", ref="toastytech/guis/sol.html"),
    dict(id="openvms", year=2011, lane="unix", name="OpenVMS 8.4", logo=UK, milestone=False,
         desc="OpenVMS 是 DEC VMS 的后继，toastytech 收录了 HP 宣布生命周期结束计划前的最终版本（8.4）Motif 桌面。",
         img="openvms8desktop.png", cap="OpenVMS 8.4 的 Motif 桌面（toastytech 收录）。", ref="toastytech/guis/openvms8.html"),

    dict(id="linux", year=1991, lane="open", name="Linux", logo=UK, milestone=True,
         desc="1991 年，Linus Torvalds 发布 Linux 内核的最初版本；它与 GNU 工具结合形成完整操作系统，成为后续众多发行版的基础。",
         img="linuxfloppy.jpg", cap="装有早期 Linux 版本的软盘与计算机（toastytech 收录）。", ref="toastytech/guis/indexunix.html"),
    dict(id="rh8", year=2002, lane="open", name="Red Hat 8 / GNOME", logo=UK, milestone=False,
         desc="Red Hat Linux 8.0（2002 年）以 GNOME 2 与 Nautilus 文件管理器为默认桌面，是当时最流行的 Linux 发行版之一。",
         img="rh8defaultdesk.png", cap="Red Hat Linux 8.0 的 GNOME 桌面（toastytech 收录）。", ref="toastytech/guis/rh8.html"),
    dict(id="nbsd5", year=2009, lane="open", name="NetBSD 5.0", logo="si_freebsd.svg", milestone=False,
         desc="NetBSD 5.0（2009 年）默认使用 X.org 与 TWM 窗口管理器；KDE 与 GNOME 需另行下载安装。",
         img="nbsd5default.png", cap="NetBSD 5.0 的 TWM 桌面（toastytech 收录）。", ref="toastytech/guis/nbsd5.html"),
    dict(id="ubuntu", year=2011, lane="open", name="Ubuntu 11.04", logo=UK, milestone=False,
         desc="2011 年 4 月，Ubuntu 发布 11.04，采用新的 Unity 界面：移除传统任务栏，以启动器整合任务栏与顶部面板快捷方式。",
         img="ubuntu114dash.png", cap="Ubuntu 11.04 的 Unity Dash（toastytech 收录）。", ref="toastytech/guis/ubuntu114.html"),
    dict(id="mint13", year=2012, lane="open", name="Linux Mint 13", logo=UK, milestone=False,
         desc="Linux Mint 13（2012 年）是长期支持版本，同时提供 MATE 1.2 与 Cinnamon 1.4 两种桌面环境。",
         img="mint13matestart.png", cap="Linux Mint 13 的 MATE 桌面（toastytech 收录）。", ref="toastytech/guis/mint13.html"),

    dict(id="symbian", year=1997, lane="mobile", name="Symbian OS", logo="si_freebsd.svg", milestone=False,
         desc="1997 年发布的 Symbian 操作系统源自 Psion 的 EPOC，曾是智能手机市场使用率最高的系统，主要分支包括 S60、UIQ 等。",
         img="symbian.png", cap="Symbian 系统手机上的联系人界面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Symbian_buddy-list_screen.png"),
    dict(id="ios", year=2007, lane="mobile", name="iOS / iPhone OS", label="iOS|iPhone OS", logo="iosicon.svg", milestone=True,
         desc="2007 年 1 月苹果公布 iPhone，同年 6 月随初代 iPhone 发售 iPhone OS（后改名 iOS）。它以多点触控与图标网格重新定义手机界面。",
         img="ios6.jpg", cap="iPhone OS 1 主屏幕（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:IPhoneOS1-screenshot.png"),
    dict(id="android", year=2008, lane="mobile", name="Android 1.0", label="Android|1.0", logo="androidlogo.svg", milestone=True,
         desc="2007 年 11 月开放手机联盟公布 Android；2008 年 9 月 Android 1.0 随 HTC Dream 发布，基于 Linux 内核，此后成为最广泛使用的移动系统。",
         img="android10.png", cap="Android 1.0 主屏幕（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Android_1.0_home_screen.png"),
    dict(id="wp7", year=2010, lane="mobile", name="Windows Phone 7", label="Windows|Phone 7", logo=WK, milestone=False,
         desc="2010 年 10 月微软正式发布 Windows Phone 7，采用以动态磁贴为核心的 Metro 界面，是 Windows Mobile 的继任者。",
         img="wp7.jpg", cap="Windows Phone 7 界面宣传图（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Windows_Phone_7.jpg"),
    dict(id="meego", year=2010, lane="mobile", name="MeeGo", logo="si_linuxmint.svg", milestone=False,
         desc="2010 年 2 月，诺基亚与英特尔在 MWC 宣布合并 Moblin 与 Maemo，推出基于 Linux 的 MeeGo；诺基亚 N9 是代表机型。",
         img="meego.png", cap="MeeGo 手机的主屏幕启动器（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Meego-handset-launcher.png"),

    dict(id="kylin", year=2001, lane="china", name="麒麟 Kylin OS", label="麒麟|Kylin OS", logo="si_debian.svg", milestone=True,
         desc="2001 年，国防科技大学、中软、联想、浪潮等推出最早的商业国产操作系统麒麟（Kylin OS），开源版本称优麒麟（Ubuntu Kylin）。",
         img="kylin.png", cap="麒麟操作系统 11.0 桌面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Kylin_OS_Desktop_(Version_11.0).png"),
    dict(id="deepin", year=2004, lane="china", name="深度 deepin", logo="deepinicon.svg", milestone=False,
         desc="深度操作系统前身 Hiweed Linux 0.1 于 2004 年 2 月 28 日发布，后改用自研深度桌面环境 DDE，基于 Debian。",
         img="deepin23.webp", cap="深度操作系统 23 桌面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:Deepin_23.webp"),
    dict(id="harmony", year=2019, lane="china", name="鸿蒙 HarmonyOS", label="HarmonyOS|鸿蒙", logo="harmonyicon.svg", milestone=True,
         desc="2019 年 8 月 9 日华为发布 HarmonyOS，最初面向物联网设备；2021 年 6 月 HarmonyOS 2 正式覆盖手机、平板与手表。",
         img="hmos.jpg", cap="HarmonyOS 2 手机界面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:鸿蒙系统手机版显示安卓10.jpg"),
    dict(id="uos", year=2020, lane="china", name="统信 UOS", logo="si_debian.svg", milestone=False,
         desc="统信软件于 2019 年 11 月成立，整合深度团队技术积累；2020 年 1 月发布统信桌面操作系统 V20，提供 x86、ARM、龙芯等架构版本。",
         img="uos.png", cap="统信 UOS 桌面（Wikimedia Commons）。", ref="commons.wikimedia.org/wiki/File:UOS-Screenshot-Main.png"),
]

# 谱系关系：a→b，kind = inherit（直接沿革）/ influence（思想或技术影响）
LINKS = [
    ("unix69", "linux", "inherit", "Linux 继承 Unix 的命令行与多任务传统"),
    ("unix69", "osx", "influence", "Mac OS X 的 Darwin 基础源自 Unix"),
    ("unix69", "sunview", "inherit", "Unix 工作站沿用命令行与分时系统"),
    ("unix69", "android", "influence", "Android 经由 Linux 继承类 Unix 传统"),
    ("pcdos1", "win1", "influence", "Windows 1.0 需要 DOS 环境才能运行"),
    ("pcdos1", "win3", "influence", "Windows 3.x 仍以 DOS 为底层启动环境"),
    ("pcdos1", "msdos5", "inherit", "PC DOS 与 MS-DOS 同源，MS-DOS 5.0 延续该系列"),
    ("msdos5", "win31", "influence", "Windows 3.1 可运行在 MS-DOS 5.0 之上"),
    ("pcdos1", "os211", "influence", "OS/2 由 IBM 与微软联合开发，定位为 DOS 的后继"),
    ("os211", "nt31", "influence", "微软与 IBM 分开后转向自主开发 Windows NT"),

    ("alto", "star", "inherit", "Alto 的商业后继"),
    ("alto", "lisa", "influence", "施乐 GUI 理念影响苹果"),
    ("star", "win1", "influence", "施乐 GUI 理念影响微软"),
    ("lisa", "mac", "inherit", "Lisa 的交互设计被 Macintosh 继承"),
    ("mac", "macii", "inherit", "Macintosh 产品线延续"),
    ("macii", "macos8", "inherit", "Mac OS 产品线延续"),
    ("macos8", "osx", "influence", "苹果转向基于 Unix 的 Mac OS X"),
    ("osx", "ios", "inherit", "iOS 与 Mac OS X 同源于 Darwin/Unix"),

    ("win1983", "win1", "inherit", "宣布到正式发布"),
    ("win1", "win2", "inherit", "Windows 图形界面迭代"),
    ("win2", "win3", "inherit", "Windows 图形界面迭代"),
    ("win2", "os211", "influence", "OS/2 的 Presentation Manager 由微软编写，外观类似 Windows 2"),
    ("star", "win95", "influence", "图形桌面交互理念的延续"),
    ("win3", "win31", "inherit", "版本延续"),
    ("win31", "nt31", "influence", "NT 3.1 沿用 Windows 3.1 界面"),
    ("nt31", "nt4", "inherit", "Windows NT 内核线延续"),
    ("win95", "win98", "inherit", "Windows 9x 产品线延续"),
    ("nt4", "w2k", "inherit", "Windows NT 内核线延续"),
    ("win98", "w2k", "influence", "NT 线沿用浏览器化界面"),
    ("w2k", "xp", "inherit", "Windows NT 内核线延续，消费线与 NT 合流"),
    ("xp", "vista", "inherit", "Windows NT 内核线延续"),
    ("vista", "win7", "inherit", "Windows NT 内核线延续"),
    ("win7", "win8", "inherit", "Windows NT 内核线延续"),
    ("win8", "win10", "inherit", "Windows NT 内核线延续"),
    ("win10", "win11", "inherit", "Windows NT 内核线延续"),
    ("wp7", "win8", "influence", "Metro 动态磁贴设计被 Windows 8 采用"),

    ("os211", "os220", "inherit", "OS/2 产品线延续"),
    ("os220", "os24", "inherit", "OS/2 产品线延续"),

    ("sunview", "openwin", "inherit", "SunOS 桌面环境演进"),
    ("openwin", "solaris8", "inherit", "Sun 桌面环境演进"),
    ("decwin", "openvms", "inherit", "DEC 窗口系统延续到 OpenVMS"),
    ("linux", "rh8", "inherit", "Linux 内核与 GNU 工具构成发行版基础"),
    ("linux", "nbsd5", "influence", "同属类 Unix 自由操作系统传统"),
    ("rh8", "ubuntu", "influence", "Debian/Ubuntu 与 Red Hat 同为主流 Linux 发行版"),
    ("ubuntu", "mint13", "inherit", "Linux Mint 基于 Ubuntu"),
    ("linux", "android", "influence", "Android 使用 Linux 内核"),
    ("ios", "harmony", "influence", "智能手机界面形态影响后续移动系统"),
    ("android", "harmony", "influence", "鸿蒙早期版本兼容 AOSP 应用生态"),
    ("linux", "kylin", "influence", "麒麟基于 Linux 内核"),
    ("linux", "deepin", "influence", "深度基于 Debian/Linux"),
    ("deepin", "uos", "inherit", "统信 UOS 整合深度团队技术积累"),
]


def _esc(s):
    import html
    return html.escape(str(s), quote=True)


def _text_w(s):
    """估算 15px 字号下节点名称的显示宽度，用于在文字后面放置播放图标。
    不依赖 getBBox()：演化图面板默认隐藏，隐藏 SVG 上取不到文字宽度。"""
    w = 0.0
    for ch in s:
        w += 15.0 if ord(ch) > 0x2E80 else 8.6   # 中日韩全角 / ASCII
    return w


def render():
    import json
    idx = {n["id"]: n for n in NODES}
    # 按年份 → 泳道 → id 排序，逐节点占一行：保留上下关系且间隔均匀，
    # 不再按年份线性铺开，整图高度只随节点数增长。
    order = sorted(NODES, key=lambda n: (n["year"], LIDX[n["lane"]], n["id"]))
    for row, n in enumerate(order):
        n["x"] = LX[n["lane"]] + X_NODE
        n["y"] = Y0 + row * ROW_H

    W = 1140
    H = Y0 + len(order) * ROW_H + 30

    # 年份标注：每个年份首次出现的节点行标一次，左侧留出完整四位数字空间
    ticks = []
    seen = set()
    for n in order:
        if n["year"] in seen:
            continue
        seen.add(n["year"])
        y = n["y"]
        ticks.append('<line class="evo-tick" x1="50" y1="%s" x2="%s" y2="%s"/>' % (y, W - 12, y))
        ticks.append('<text class="evo-tick-t" x="46" y="%s">%d</text>' % (y + 4, n["year"]))

    # 泳道底色（不显示列标题）
    lanes = []
    for key, lx in LANES:
        lanes.append('<rect class="evo-lane" x="%s" y="24" width="118" height="%s" rx="10"/>' % (lx - 5, H - 44))

    # 谱系连线
    links = []
    for a, b, kind, label in LINKS:
        na, nb = idx[a], idx[b]
        x1, y1, x2, y2 = na["x"], na["y"], nb["x"], nb["y"]
        my = (y1 + y2) / 2
        d = "M %s %s C %s %s, %s %s, %s %s" % (
            x1 + LOGO / 2, y1, x2 + LOGO / 2, my, x1 + LOGO / 2, my, x2 + LOGO / 2, y2 - LOGO / 2)
        links.append('<path class="evo-link evo-%s" data-a="%s" data-b="%s" d="%s">'
                     '<title>%s → %s：%s</title></path>'
                     % (kind, a, b, d, _esc(na["name"]), _esc(nb["name"]), _esc(label)))

    # 节点：logo + 名称（里程碑仅加粗，不加字号）+ 年份，无圆圈
    nodes_svg = []
    video_icons = []          # 播放图标独立于节点组，避免悬停时弹出节点详情
    for n in NODES:
        x, y = n["x"], n["y"]
        cls = "evo-node evo-milestone" if n["milestone"] else "evo-node"
        logo = "../../media/evo/" + n["logo"]
        name_x = x + LOGO / 2 + 6
        lines = str(n.get("label", n["name"])).split("|")
        name_parts = []
        if len(lines) == 1:
            name_parts.append('<text class="evo-name" x="%s" y="%s">%s</text>'
                              % (name_x, y - 2, _esc(lines[0])))
            year_y = y + 17
        else:
            name_parts.append('<text class="evo-name" x="%s" y="%s">%s</text>'
                              % (name_x, y - 8, _esc(lines[0])))
            name_parts.append('<text class="evo-name" x="%s" y="%s">%s</text>'
                              % (name_x, y + 10, _esc(lines[1])))
            year_y = y + 27
        if n.get("video"):
            # 紧跟在名称文字后面；两行名称时跟在最后一行，避免图标跨到相邻泳道。
            # 使用生成期固定坐标，隐藏面板也能正确定位。
            last_line = lines[-1]
            cx = int(round(name_x + _text_w(last_line) + 18))
            cy = y + 4 if len(lines) > 1 else y - 6
            video_icons.append(
                '<g class="evo-vbtn" data-for="%s" data-video="../../media/video/%s" '
                'transform="translate(%d,%s)" tabindex="0" role="button" aria-label="播放 %s 视频">'
                '<circle class="evo-vbtn-bg" r="12"></circle>'
                '<path class="evo-vbtn-tri" d="M -3.5 -5.5 L 6 0 L -3.5 5.5 Z"></path></g>'
                % (n["id"], _esc(n["video"]), cx, cy, _esc(n["name"])))
        nodes_svg.append(
            '<g class="%s" data-id="%s" tabindex="0" role="button" aria-label="%d 年 %s">'
            '<image class="evo-logo" x="%s" y="%s" width="%d" height="%d" href="%s"/>'
            '%s'
            '<text class="evo-year" x="%s" y="%s">%d</text></g>'
            % (cls, n["id"], n["year"], _esc(n["name"]),
               x - LOGO / 2, y - LOGO / 2, LOGO, LOGO, _esc(logo),
               "".join(name_parts), name_x, year_y, n["year"]))

    # 弹窗数据
    data_js = {}
    for n in NODES:
        data_js[n["id"]] = dict(
            year=n["year"], name=n["name"], ms=n["milestone"], desc=n["desc"],
            img="../../media/evo/" + n["img"], cap=n["cap"], ref=n["ref"])
    payload = json.dumps(data_js, ensure_ascii=False).replace("</", "<\\/")

    svg = """<div class="evo-scroll"><svg class="evo-svg" viewBox="0 0 %d %d" role="img"
 aria-label="主流操作系统发展纵向谱系图">
<g class="evo-grid">%s</g>
<g class="evo-lanes">%s</g>
<g class="evo-links">%s</g>
<g class="evo-nodes">%s</g>
<g class="evo-vbtns">%s</g>
</svg></div>""" % (W, H, "".join(ticks), "".join(lanes), "".join(links),
                   "".join(nodes_svg), "".join(video_icons))

    script = """<script>
(function(){
  var DATA = %s;
  var pop = document.getElementById('evoPop');
  if(!pop) return;
  var locked = false;
  var $ = function(id){ return document.getElementById(id); };
  // 播放按钮已在生成期定位到名称文字后面，且独立于 .evo-node，
  // 因此悬停图标不会触发节点详情弹窗。
  var vm = $('evoVideoModal'), vv = $('evoVideo');
  function openVideo(src){
    locked = false; pop.hidden = true;      // 打开视频时先收起节点详情窗
    vv.src = src; vm.hidden = false; vv.play().catch(function(){});
  }
  function closeVideo(){
    vm.hidden = true; vv.pause(); vv.removeAttribute('src'); vv.load();
  }
  document.querySelectorAll('.evo-vbtn').forEach(function(b){
    b.addEventListener('click', function(e){ e.stopPropagation(); openVideo(b.getAttribute('data-video')); });
    b.addEventListener('keydown', function(e){
      if(e.key === 'Enter' || e.key === ' '){
        e.preventDefault(); e.stopPropagation(); openVideo(b.getAttribute('data-video'));
      }
    });
  });
  $('evoVideoClose').addEventListener('click', closeVideo);
  vm.addEventListener('click', function(e){ if(e.target === vm) closeVideo(); });
  function fill(id, e){
    var d = DATA[id]; if(!d) return;
    $('evoPopYear').textContent = d.year;
    $('evoPopName').textContent = d.name;
    $('evoPopBadge').hidden = !d.ms;
    $('evoPopDesc').textContent = d.desc;
    var img = $('evoPopImg'); img.src = d.img; img.alt = d.name;
    $('evoPopCap').textContent = d.cap;
    $('evoPopRef').textContent = d.ref;
    pop.hidden = false;
    document.querySelectorAll('.evo-node').forEach(function(g){
      g.classList.toggle('sel', g.getAttribute('data-id') === id);
    });
    document.querySelectorAll('.evo-link').forEach(function(p){
      p.classList.toggle('on', p.getAttribute('data-a') === id || p.getAttribute('data-b') === id);
    });
    place(e);
  }
  function place(e){
    var w = pop.offsetWidth || 360, h = pop.offsetHeight || 320;
    var x = e.clientX + 22, y = e.clientY - 30;
    if(x + w > window.innerWidth - 14) x = e.clientX - w - 22;
    if(y + h > window.innerHeight - 14) y = window.innerHeight - h - 14;
    if(y < 12) y = 12;
    pop.style.left = Math.max(12, x) + 'px';
    pop.style.top = y + 'px';
  }
  function hide(){ if(locked) return; pop.hidden = true; }
  document.querySelectorAll('.evo-node').forEach(function(g){
    var id = g.getAttribute('data-id');
    g.addEventListener('mouseenter', function(e){ if(!locked) fill(id, e); });
    g.addEventListener('mousemove', function(e){ if(!locked) place(e); });
    g.addEventListener('mouseleave', hide);
    g.addEventListener('focus', function(){
      if(locked) return; var r = g.getBoundingClientRect(); fill(id, {clientX:r.right, clientY:r.top});
    });
    g.addEventListener('blur', hide);
    g.addEventListener('click', function(e){ e.stopPropagation(); locked = true; fill(id, e); });
    g.addEventListener('keydown', function(e){
      if(e.key === 'Enter' || e.key === ' '){
        e.preventDefault(); locked = true; var r = g.getBoundingClientRect();
        fill(id, {clientX:r.right, clientY:r.top});
      }
    });
  });
  document.addEventListener('click', function(){ locked = false; pop.hidden = true; });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape'){
      locked = false; pop.hidden = true;
      if(!vm.hidden) closeVideo();
    }
  });
  window.addEventListener('scroll', function(){ if(!locked && !pop.hidden) pop.hidden = true; }, true);
})();
</script>""" % payload

    # 无图例、无说明文字
    return """<div class="panel evo-panel evo2-panel">
%s
<div class="evo-pop" id="evoPop" hidden role="dialog" aria-label="版本详情">
  <div class="evo-pop-h"><span class="evo-pop-year" id="evoPopYear"></span>
    <strong class="evo-pop-name" id="evoPopName"></strong>
    <span class="evo-pop-badge" id="evoPopBadge" hidden>里程碑</span></div>
  <p class="evo-pop-desc" id="evoPopDesc"></p>
  <img class="evo-pop-img" id="evoPopImg" alt="">
  <p class="evo-pop-cap" id="evoPopCap"></p>
  <div class="evo-pop-meta" id="evoPopRef"></div>
</div>
<div class="evo-vmodal" id="evoVideoModal" hidden role="dialog" aria-label="视频播放">
  <div class="evo-vmodal-box">
    <button class="evo-vmodal-x" id="evoVideoClose" type="button" aria-label="关闭视频">×</button>
    <video id="evoVideo" controls playsinline preload="metadata"></video>
  </div>
</div>
%s
</div>""" % (svg, script)
