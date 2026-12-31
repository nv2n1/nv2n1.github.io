---

title: "inxi(1)"
name: "inxi"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inxi/"
description: "inxi – Command line system information tool for console and IRC"
---

<p>inxi – Command line system information tool for console and IRC</p>
 <h2>SYNOPSIS</h2>
<p>inxi</p><p>inxi [-AbBCdDeEfGhiIjJlLmMnNopPrRsSuUwyYzZ]</p><p>inxi [-c -NUMBER] [--sensors-exclude SENSORS] [--sensors-use SENSORS] [-t [c|m|cm|mc][NUMBER]] [-v NUMBER] [-w [LOCATION]] [--weather-unit {m|i|mi|im}] [-y WIDTH]</p><p>inxi [--edid] [--memory-modules] [--memory-short] [--recommends] [--sensors-default] [--slots] [--version] [--version-short]</p><pre><code>inxi [-x|-xx|-xxx|-a] -OPTION(s)</code></pre><p>All short form options have long form variants - see below for these and more advanced options.</p><h2>DESCRIPTION</h2>
<p><b>inxi</b> is a command line system information tool built for console and IRC. It is also used as a debugging tool for forum technical support to quickly ascertain users' system configurations and hardware. inxi shows system hardware, CPU, drivers, Xorg, Desktop, Kernel, compiler version(s), Processes, RAM usage, and a wide variety of other useful information.</p>
<p><b>inxi</b> output varies depending on whether it is being used on CLI or IRC, with some default filters and color options applied only for IRC use. Colors can be turned off if desired with <b>-c 0</b>, or changed using the <b>-c</b> color options listed in the STANDARD OPTIONS section below.</p>
 <h2>PRIVACY AND SECURITY</h2>
<p>In order to maintain basic privacy and security, inxi used on IRC automatically filters out your network device MAC address, WAN and LAN IP, your <b>/home</b> username directory in partitions, and a few other items.</p>
<p>Because inxi is often used on forums for support, you can also trigger this filtering with the <b>-z</b> option (<b>-ez</b>, for example). To override the IRC filter, you can use the <b>-Z</b> option. This can be useful in debugging network connection issues online in a private chat, for example.</p>
<p>See <b>FILTER OPTIONS</b> for all filters. If you want to filter everything, use <b>--za</b> though that's usually overkill.</p>
 <h2>TABLE OF CONTENTS</h2>
<p>This man page is pretty long and information packed. It is divided into the following sections:</p>
<p>* <b>USING OPTIONS</b> How to use the command line options.</p>
<p>* <b>STANDARD OPTIONS</b> Primary data types trigger items.</p>
<p>* <b>FILTER OPTIONS</b> Apply a variety of output filters.</p>
<p>* <b>OUTPUT CONTROL OPTIONS</b> Change default colors, widths, heights, output types, etc.</p>
<p>* <b>EXTRA DATA OPTIONS</b> What <b>-x</b>, <b>-xx</b>, and <b>-xxx</b> add to the report per primary data type.</p>
<p>* <b>ADMIN EXTRA DATA OPTIONS</b> What <b>-a</b> adds to the report per primary data type. These have a lot of information because this is advanced admin data, which are not always intuitive or easy to understand.</p>
<p>* <b>ADVANCED OPTIONS</b> Modify behavior or choice of data sources, and other advanced switches.</p>
<p>* <b>DEBUGGING OPTIONS</b> For development use mainly, or contributing datasets to the project.</p>
<p>* <b>DEBUGGING OPTIONS TO DEBUG DEBUGGER FAILURES</b> Only for advanced users, sometimes something will hang the debuggers, this shows you various ways to get around those failures.</p>
<p>* <b>SUPPORTED IRC CLIENTS</b> List of known good IRC clients. Not checked often, let us know if something is not working.</p>
<p>* <b>RUNNING IN IRC CLIENT</b> How to run inxi in various IRC clients.</p>
<p>* <b>CONFIGURATION FILE</b> Configuration file locations and priority in using.</p>
<p>* <b>CONFIGURATION OPTIONS</b> Most of the commonly used configuration options, along with sample values.</p>
<p>* <b>BUGS</b> How and where to report bugs.</p>
<p>* <b>HOMEPAGE</b>, <b>AUTHOR AND CONTRIBUTORS TO CODE</b>, <b>SPECIAL THANKS TO</b> <b>THE FOLLOWING</b> These are self explanitory.</p>
 <h2>USING OPTIONS</h2>
<p>Options can be combined if they do not conflict. You can either group the letters together or separate them.</p>
<p>Letters with numbers can have no gap or a gap at your discretion, except when using <b> -t</b>. Note that if you use an option that requires an additional argument, that must be last in the short form group of options. Otherwise you can use those separately as well.</p>
<p>For example: <b>inxi -AG</b> | <b>inxi -A -G</b> | <b>inxi -b</b> | <b>inxi -c10</b> | <b>inxi -exxzJy90</b> | <b>inxi -bay</b></p>
<p>Note that all the short form options have long form equivalents, which are listed below. However, usually the short form is used in examples in order to keep things simple.</p>
 <h2>STANDARD OPTIONS</h2>
<dl> 
<dt><b>-A , <b>--audio</b></b></dt> 
<dd>Show Audio/sound device(s) information, including device driver. Shows active sound API(s) and sound server(s). <p>Supported APIs: ALSA, OSS, sndio. Supported servers: aRts (artsd), Enlightened Sound Daemon (esound, esd), JACK, NAS (Network Audio System, nasd), PipeWire, PulseAudio, RoarAudio, sndiod.</p> <p>Use <b>-Ax</b> to show all sound APIs/servers detected, including inactive, <b>-Axx</b> to see API/Server helper daemons/plugin/modules, and <b>-Aa</b> to see API/sound server tools.</p>  <pre><b>Audio:</b>
<b>  Device-1: C-Media CMI8788 [Oxygen HD Audio] driver: snd_virtuoso</b>
<b>  Device-2: AMD Cedar HDMI Audio [Radeon HD 5400/6300/7300 Series]</b>
<b>    driver: snd_hda_intel</b>
<b>  Device-3: AMD Family 17h HD Audio driver: snd_hda_intel</b>
<b>  API: ALSA v: k5.19.0-16.2-liquorix-amd64 status: kernel-api</b>
<b>  Server-1: PulseAudio v: 16.1 status: active</b></pre>  </dd> 
<dt><b>-b , <b>--basic</b></b></dt> 
<dd>Show basic report with the following items: System (<b>-S</b>); Machine (<b>-M</b>); Battery (<b>-B</b>) (if available); basic CPU (cores, type, average clock speed, and min/max speeds, if available); Graphics (<b>-G</b>); Networking devices (<b>-N</b>); basic Disk; Info (<b>-I</b>). <p>The CPU and Disk short forms are special, and are only used in <b>-b</b>. To see their full forms, add <b>-C</b> or <b>-D</b>.</p> <p>Same as: <b>inxi -v 2</b></p> <p>For expanded <b>-b</b> report, see <b>-e</b>/<b>--expanded</b>.</p>  </dd> 
<dt><b>-B , <b>--battery</b></b></dt> 
<dd>Show system battery (<b>ID-x</b>) data, charge, condition, plus extra information (if battery present). Uses <b>/sys</b> or, for BSDs without systctl battery data, use <b>--dmidecode</b> to force its use. <b>dmidecode</b> does not have very much information, and none about current battery state/charge/voltage. Supports multiple batteries when using <b>/sys</b> or <b>sysctl</b> data. <p>Note that for <b>charge:</b>, the report shows the current charge, as well as its value as a percentage of the available capacity, which can be less than the original design capacity. In the following example, the actual current available capacity of the battery is <b>22.2 Wh</b>.</p> <p><b>charge: 20.1 Wh (95.4%)</b></p> <p>If charge percent &gt; 100, adds <b>note: check</b>. The causes from that can range from driver bugs, hardware bugs, odd behaviors, so there's no way to know why.</p> <p>The <b>condition:</b> item shows the remaining available capacity / original design capacity, and then this figure as a percentage of original capacity available in the battery.</p> <p><b>condition: 22.2/36.4 Wh (61%)</b></p> <p>Corner cases of failing battery show &lt; 1 Wh and percent values for charge, capacity, and condition, and an alert.</p> <p><b>condition: 0.01/62.6 Wh (0.02%) alert: bad battery?</b></p> <p>If health item is available and if it is not 'good', shows <b>health:</b> value. Always shows with <b>-x</b> if present.</p> <p>With <b>-x</b>, or if voltage difference is critical, <b>volts:</b> item shows the current voltage, and the <b>min:</b> voltage. Note that if the current is below the minimum listed the battery is essentially dead and will not charge. Test that to confirm, but that's technically how it's supposed to work.</p> <p><b>volts: 12.0 min: 11.4</b></p> <p>With <b>-x</b> shows attached <b>Device-x</b> information (mouse, keyboard, etc.) if they are battery powered.</p>  </dd> 
<dt><b>--bluetooth</b></dt> 
<dd>See <b>-E</b>.  </dd> 
<dt><b>-c , <b>--color</b></b></dt> 
<dd>See <b>OUTPUT CONTROL OPTIONS</b>.  </dd> 
<dt><b>--config, <b>--configuration</b></b></dt> 
<dd>Show active configuration values, by file, and exit.  </dd> 
<dt><b>-C , <b>--cpu</b></b></dt> 
<dd>Show full CPU report (if each item available): basic CPU topology, model, type, L2 cache, average speed of all cores (if &gt; 1 core, otherwise speed of the core), min/max speeds for CPU, and per CPU clock speed. More data available with <b>-x</b>, <b>-xxx</b>, and <b>-a</b> options. <p>Explanation of CPU type (<b>type: MT MCP</b>) abbreviations:</p> <p>* <b>AMCP</b> - Asymmetric Multi Core Processor. More than 1 core per CPU, and more than one core type (single and multithreaded cores in the same CPU).</p> <p>* <b>AMP</b> - Asymmetric Multi Processing (more than 1 physical CPU, but not identical in terms of core counts or min/max speeds).</p> <p>* <b>MT</b> - Multi/Hyper Threaded CPU (more than 1 thread per core, previously <b>HT</b>).</p> <p>* <b>MST</b> - Multi and Single Threaded CPU (a CPU with both Single and Multi Threaded cores).</p> <p>* <b>MCM</b> - Multi Chip Model (more than 1 die per CPU).</p> <p>* <b>MCP</b> - Multi Core Processor (more than 1 core per CPU).</p> <p>* <b>SMP</b> - Symmetric Multi Processing (more than 1 physical CPU).</p> <p>* <b>UP</b> - Uni (single core) Processor.</p> <p>Note that <b>min/max:</b> speeds are not necessarily true in cases of overclocked CPUs or CPUs in turbo/boost mode. See <b>-Ca</b> for alternate <b>base/boost:</b> speed data, more granular cache data, and more.</p> <p>Sample:</p> <pre><b>CPU:</b>
<b>  Info: 2x 8-core model: Intel Xeon E5-2620 v4 bits: 64 type: MT MCP SMP</b>
<b>    cache: L2: 2x 2 MiB (4 MiB)</b>
<b>  Speed (MHz): avg: 1601 min/max: 1200/3000 cores: 1: 1280 2: 1595 3: 1416</b>
<b>    ... 32: 1634</b></pre>  </dd> 
<dt><b>-d , <b>--disk-full</b>,<b>--optical</b></b></dt> 
<dd>Show optical drive data as well as <b>-D</b> HDD/SSD drive data. With <b>-x</b>, adds a feature line to the report. Also shows floppy disks if present. Note that there is no current way to get any information about the floppy device that we are aware of, so it will simply show the floppy ID without any extra data. <b>-xx</b> adds a few more features.  </dd> 
<dt><b>-D , <b>--disk</b></b></dt> 
<dd>Show HDD/SSD drive info. Shows total drive space and used percentage. The drive used percentage includes space used by swap partition(s), since those are not usable for data storage. Also, unmounted partitions are not counted in drive use percentages since inxi has no access to the used amount. <p>If the system has RAID or other logical storage, and if inxi can determine the size of those vs their components, you will see the storage total raw and usable sizes, plus the percent used of the usable size. The no argument short form of inxi will show only the usable (or total if no usable) and used percent. If there is no logical storage detected, only <b>total:</b> and <b>used:</b> will show. Sample (with RAID logical size calculated):</p> <p><b>Local Storage: total: raw: 5.49 TiB usable: 2.80 TiB used: 1.35 TiB</b> <b>(48.3%)</b></p> <p>Without logical storage detected:</p> <p><b>Local Storage: total: 2.89 TiB used: 1.51 TiB (52.3%)</b></p> <p>Also shows per drive information: Disk ID, type (FireWire, Removable, USB if present), vendor (if detected), model, and size. See <b>Extra Data Options</b> (<b>-x</b> options) and <b>Admin Extra Data Options</b> (<b>--admin</b> options) for many more features.</p>  </dd> 
<dt><b>-e , <b>--expanded</b></b></dt> 
<dd>Show expanded <b>-b</b> report. Includes all Upper Case options (except <b>-J</b>), plus <b>--swap</b>, <b>-s</b> and <b>-n</b>. Does not show extra verbose options such as <b>-d -f -i -J -l -m -o -p -r -t -u -x</b> unless you use those arguments in the command, e.g.: <b>inxi -ermxx</b> <p>The basic CPU line is expanded to full CPU data (<b>-C</b>); the basic disk information line is expanded to full drive information (<b>-D</b>) plus primary system partition data (<b>-P</b>), along with adding, if found, RAID (<b>-R</b>) and Logical (<b>-L</b>) items; the Network line (<b>-N</b>) is expanded to advanced network (<b>-n</b>).</p> <p>Note that with <b>-e</b>, to avoid clutter, <b>-B</b>, <b>-E</b>, <b>-L</b>, and <b>-R</b> only show if results are found since those are often not relevant.</p> <p>For basic report, see <b>-b</b>/<b>--basic</b>.</p> <p>The previous <b>-F</b>/<b>--full</b> are deprecated because the expanded report has not been full for a long time.</p>  </dd> 
<dt><b>-E, <b>--bluetooth</b></b></dt> 
<dd>Show bluetooth device(s), drivers. Show <b>Report:</b> with HCI ID, state, address per device (requires <b>btmgmt</b>, <b>bt-adapter</b>, or <b>hciconfig</b>), and if available (hciconfig, btmgmt only) bluetooth version (<b>bt-v</b>). See <b>Extra Data Options</b> for more. <p>If bluetooth shows as <b>status: down</b>, shows <b>bt-service:</b><b> state</b> <b>and rfkill</b> software and hardware blocked states, and rfkill ID.</p> <p>Note that <b>Report-ID:</b> indicates that the HCI item was not able to be linked to a specific device, similar to <b>IF-ID:</b> in <b>-n</b>.</p> <p>If your internal bluetooth device does not show, it's possible that it has been disabled, if you try enabling it using for example:</p> <p><b>hciconfig hci0 up</b></p> <p>and it returns a blocked by RF-Kill error, you can do one of these:</p> <p><b>connmanctl enable bluetooth</b></p> <p>or</p> <p><b>rfkill list bluetooth</b></p> <p><b>rfkill unblock bluetooth</b></p>  </dd> 
<dt><b>--edid</b></dt> 
<dd>Triggers full <b>EDID</b> data in Graphics, activates <b>-G</b> and <b>-a</b>. <p>- Adds monitor chromacity (<b>chroma: red:..green:...blue:...white:</b>).</p> <p>- Shows all available monitor modes if &gt; 2 present, in comma separated list.</p> <p>- Shows <b>EDID</b> errors and warnings if any present.</p>  </dd> 
<dt><b>--filter, <b>-z</b></b></dt> 
<dd>See <b>FILTER OPTIONS</b>.  </dd> 
<dt><b>-f , <b>--flags</b></b></dt> 
<dd>Show all CPU flags used, not just the short list. Not shown with <b>-e</b> in order to avoid spamming. ARM CPUs: show <b>features</b> items.  </dd> 
<dt><b>-F , <b>--full</b></b></dt> 
<dd>Deprecated. See <b>-e</b>/<b>--expanded</b>.  </dd> 
<dt><b>-G , <b>--graphics</b></b></dt> 
<dd>Show Graphic device(s) information, including details of device and display drivers (<b>X:</b> <b>loaded:</b>, and, if applicable: <b>unloaded:</b>, <b>failed:</b>, <b>dri:</b> (if X and different from loaded X drivers) drivers, and active <b>gpu:</b> drivers), display protocol (if available), display server (and/or Wayland compositor), vendor and version number, e.g.: <p><b>Display: x11 server: Xorg v: 1.15.1</b></p> <p>or:</p> <p><b>Display: wayland server: X.org v: 1.20.1 with: Xwayland v: 20.1</b></p> <p>If protocol is not detected, shows:</p> <p><b>Display: server: Xorg 1.15.1</b></p> <p>Adds <b>with: Xwayland v:...</b> if xwayland server is installed, regardless of protocol.</p> <p>Also shows screen resolution(s) (per monitor/X screen). Shows graphics API information (if available). EGL: EGL version, drivers, acdtive platforms; OpenGL: renderer, OpenGL core profile version/OpenGL version (if core/compat versions different, shows that as well); Vulkan: Vulkan version, drivers, surfaces;VESA: data (for Xvesa).</p> <p>Compositor information will show if detected using <b>-xx</b> option or always if detected and Wayland since the compositor is the server with Wayland.</p> <p><b>-Gxx</b> shows monitor data as well, if detected. <b>--edid</b> shows advanced monitor data (full modes, chroma, etc.).</p>  </dd> 
<dt><b>-h , <b>--help</b></b></dt> 
<dd>The help menu. Features dynamic sizing to fit into terminal window. Set global <b>COLS_MAX_CONSOLE</b> if you want a different default value, or use <b>-y</b> <b>[width]</b> to temporarily override the defaults or actual window width.  </dd> 
<dt><b>-i , <b>--ip</b></b></dt> 
<dd>Show WAN IP address and local interfaces (latter requires <b>ifconfig</b> or <b>ip</b> network tool), as well as network report from <b>-n</b>. Not shown with <b>-e</b> for user security reasons. You shouldn't paste your local/WAN IP. Shows both IPv4 and IPv6 link IP addresses.  </dd> 
<dt><b>--ip-limit, <b>--limit [-1 - x]</b></b></dt> 
<dd>Raise or lower max report limit of IP addresses for <b>-i</b>. <b>-1</b> removes limit.  </dd> 
<dt><b>-I , <b>--info</b></b></dt> 
<dd>Show Information: processes, uptime, memory, IRC client (or shell type if run in shell, not IRC), inxi version. See <b>-Ix</b>, <b>-Ixx</b>, and <b>-Ia</b> for extra information (init type/version, runlevel/target, packages). <p>Note: if <b>-m</b> or <b>-tm</b> are active, the memory item will show in the main Memory: report of <b>-m</b>/<b>-tm</b>/, not in <b>Info:</b>.</p> <p>See <b>-m</b> for explanation of <b>Memory:</b> fields and values..</p>  </dd> 
<dt><b>-j, <b>--swap</b></b></dt> 
<dd>Shows all active swap types (partition, file, zram). When this option is used, swap partition(s) will not show on the <b>-P</b> line to avoid redundancy. <p>To show partition labels or UUIDs (when available and relevant), use with <b>-l</b> or<b> -u</b>.</p>  </dd> 
<dt><b>-J , <b>--usb</b></b></dt> 
<dd>Show USB data for attached Hubs and Devices. Hubs also show number of ports. Be aware that a port is not always external, some may be internal, and either used or unused (for example, a motherboard USB header connector that is not used). <p>Hubs and Devices are listed in order of BusID.</p> <p>BusID is generally in this format: BusID-port[.port][.port]:DeviceID</p> <p>Device ID is a number created by the kernel, and has no necessary ordering or sequence connection, but can be used to match this output to lsusb values, which generally shows BusID / DeviceID (except for tree view, which shows ports).</p> <p>Examples: <b>Device-3: 4-3.2.1:2</b> or <b>Hub: 4-0:1</b></p> <p>The <b>rev: 2.0</b> item refers to the USB revision number, like <b>1.0</b> or <b>3.1</b>.</p> <p>Use <b>-Jx</b> for basic Si base 10 bits/s speed, <b>-Jxx</b> for Si and IEC base 2 Bytes/s speeds. <b>-Ja</b> adds USB mode.</p>  </dd> 
<dt><b>-l , <b>--label</b></b></dt> 
<dd>Show partition labels. Use with <b>-j</b>, <b>-o</b>, <b>-p</b>, and <b>-P</b> to show partition labels. Requires one of those options. <p>Sample: <b>-ojpl</b>.</p>  </dd> 
<dt><b>-L, <b>--logical</b></b></dt> 
<dd>Show Logical volume information, for LVM, LUKS, bcache, etc. Shows size, free space (for LVM VG). For LVM, shows <b>Device-[xx]: VG:</b> (Volume Group) size/free, <b>LV-[xx]</b> (Logical Volume). LV shows type, size, and components. Note that components are made up of either containers (aka, logical devices), or physical devices. The full report requires doas/sudo/root. <p>Logical block devices can be thought of as devices that are made up out of either other logical devices, or physical devices. inxi does its best to show what each logical device is made out of. RAID devices form a subset of all possible Logical devices, but have their own section, <b>-R</b>.</p> <p>If <b>-R</b> is used with <b>-Lxx</b>, <b>-Lxx</b> will not show RAID information for LVM RAID devices since it's redundant. If <b>-R</b> is not used, a simple RAID line will appear for LVM RAID in <b>-Lxx</b>.</p> <p><b>-Lxx</b> also shows all components and devices. Note that since components can go in many levels, each level per primary component is indicated by either another 'c', or ends with a 'p' device, the physical device. The number of c's or p's indicates the depth, so you can see which component belongs to which.</p> <p><b>-L</b> shows only the top level components/devices (like <b>-R</b>). <b>-La</b> shows component/device size, maj:min ID, mapped name (if applicable), and puts each component/device on its own line.</p> <p>Sample:</p>  <pre><b>  Device-10: mybackup type: LUKS dm: dm-28 size: 6.36 GiB Components: </b>
<b>    c-1: md1 cc-1: dm-26 ppp-1: sdj2 cc-2: dm-27 ppp-1: sdk2</b>
  <b>LV-5: lvm_raid1 type: raid1 dm: dm-16 size: 4.88 GiB </b>
<b>    RAID: stripes: 2 sync: idle copied: 100% mismatches: 0 </b>
<b>  Components: c-1: dm-10 pp-1: sdd1 c-2: dm-11 pp-1: sdd1 c-3: dm-13 </b>
<b>    pp-1: sde1 c-4: dm-15 pp-1: sde1</b></pre> <p>It is easier to follow the flow of components and devices using <b>-y1</b>. In this example, there is one primary component (c-1), md1, which is made up of two components (cc-1,2), dm-26 and dm-27. These are respectively made from physical devices (p-1) sdj2 and sdk2.</p>  <pre><b>Device-10: mybackup</b>
<b>  maj-min: 254:28</b>
<b>  type: LUKS</b>
<b>  dm: dm-28</b>
<b>  size: 6.36 GiB</b>
<b>  Components: </b>
<b>    c-1: md1</b>
<b>    maj-min: 9:1</b>
<b>    size: 6.37 GiB</b>
<b>    cc-1: dm-26</b>
<b>      maj-min: 254:26</b>
<b>      mapped: vg5-level1a</b>
<b>      size: 12.28 GiB</b>
<b>      ppp-1: sdj2</b>
<b>        maj-min: 8:146</b>
<b>        size: 12.79 GiB</b>
<b>    cc-2: dm-27</b>
<b>      maj-min: 254:27</b>
<b>      mapped: vg5-level1b</b>
<b>      size: 6.38 GiB</b>
<b>      ppp-1: sdk2</b>
<b>        maj-min: 8:162</b>
<b>        size: 12.79 GiB</b></pre> <p>Other types of logical block handling like LUKS, bcache show as:</p> <p><b>Device-[xx] [name/id] type: [LUKS|Crypto|bcache]:</b></p>  </dd> 
<dt><b>-m , <b>--memory</b></b></dt> 
<dd>Memory (RAM) data. Does not display with <b>-b</b> or <b>-e</b> unless you use <b>-m</b> explicitly. Ordered by system board physical system memory array(s) (<b>Array-[number]</b>), and individual memory devices (<b>Device-[number]</b>). Physical memory array data shows array capacity, number of devices supported, and Error Correction information. Devices shows locator data (highly variable in syntax), type (eg: <b>type: DDR3</b>)size, speed. <p>Note: <b>inxi -m</b> uses either <b>dboot</b> (BSDs), <b>dmidecode</b>, or <b>udevadm</b> (Linux) to collect the RAM data. Not all boards have DMI RAM data available.</p> <p><b>dmidecode</b> must be run as root (or start <b>inxi</b> with <b>doas/sudo</b>), unless you figure out how to set up doas/sudo to permit dmidecode to read <b>/dev/mem</b> as user.</p> <p><b>udevadm</b> can be run by non-superuser, or if dmidecode is not installed (Linux only). It has a slightly less reliable dmi table report, and does not seem to support more than 1 board memory array, but is pretty good. Voltages may be wrong however.</p> <p>Both <b>dmidecode</b> and <b>udevadm</b> need a DMI table with RAM data to create the report. Most SBC/SOC boards don't have dmi based RAM data. But most other machines do.</p> <p><b>speed</b> and <b>bus-width</b> will not show if <b>no module installed</b> is found in <b>size</b>.</p> <p>Note: If <b>-m</b> is triggered RAM available/used report will appear in this section, not in <b>-I</b> or <b>-tm</b> items.</p> <p>Because <b>dmi</b> source data is somewhat unreliable, inxi will try to make best guesses. If you see <b>(check)</b> after the capacity number, you should check it with the specifications. <b>(est)</b> is slightly more reliable, but you should still check the real specifications before buying RAM. Unfortunately there is nothing <b>inxi</b> can do to get truly reliable data about the system RAM; maybe one day the kernel devs will put this data into <b>/sys</b>, and make it real data, taken from the actual system, not dmi data. For most people, the data will be right, but a significant percentage of users will have either a wrong max module size, if available, or max capacity.</p> <p>Under dmidecode/udevadm, <b>speed:</b> is the expected speed of the memory (<b>spec:</b>, what is advertised on the memory spec sheet) and <b>actual:</b>, what the actual speed is now. To handle this, if speed and configured speed values are different, you will see this instead:</p> <p><b>speed: spec: [specified speed] MT/s actual: [actual] MT/s</b></p> <p>Also, if DDR, and speed in MHz, will change to: <b>speed: [speed] MT/s</b> <b>([speed] MHz)</b></p> <p>If the detected speed is logically absurd, like 1 MT/s or 69910 MT/s, adds: <b>note: check</b>. Sample:</p>  <pre><b>Memory:</b>
<b>  System RAM: total: 32 GiB note: est. available: 31.38 GiB </b>
<b>    used: 20.65 GiB (65.8%) </b>
<b>  Array-1: capacity: N/A slots: 4 note: check EC: N/A </b>
<b>  Device-1: DIMM_A1 type: DDR3 size: 8 GiB speed: 1600 MT/s (800 MHz) </b>
<b>  Device-2: DIMM_A2 type: DDR3 size: 8 GiB speed: spec: 1600 MT/s (800 MHz) </b>
<b>    actual: 61910 MT/s (30955 MHz) note: check </b>
<b>  Device-3: DIMM_B1 type: DDR3 size: 8 GiB speed: 1600 MT/s (800 MHz) </b>
<b>  Device-4: DIMM_B2 type: DDR3 size: 8 GiB speed: spec: 1600 MT/s (800 MHz) </b>
<b>    actual: 2 MT/s (1 MHz) note: check</b></pre> <p>See <b>--memory-modules</b> and <b>--memory-short</b> if you want a shorter report.</p> <p>Notes on <b>System RAM:</b> / <b>Memory:</b> report item:</p> <p>* <b>total:</b> and <b>igpu:</b> do not show for short form.</p> <p>* The <b>total:</b> can come from several possible sources:</p> <p>- If not superuser, and if <i>/sys/devices/system/memory</i> exists, it will estimate the total RAM based on how many RAM blocks and their size. Sometimes the block count is not an exact match to installed RAM, and inxi will attempt to guess the actual RAM amount, except for virtual machines. When it synthesizes the actual physical RAM total, it will show <b>note: est.</b>.</p> <p>Note that not all kernels are compiled to support generating this /sys directory (kernel needs to be compiled with <b>CONFIG_MEMORY_HOTPLUG</b>).</p> <p>- For OpenBSD and not superuser, the total comes from the detected RAM in dboot, if available.</p> <p>- If superuser, and if <b>-m</b> used, it comes from the dmidecode RAM totals if available, and if not, it comes from counting up the System RAM ranges in <i>/proc/iomem</i> (Linux only), then rounding up, since that total is usually slightly under the actual physical RAM total. If inxi is unsure about the total, it will show <b>note: est.</b><b>.</b></p> <p>If no total data found, shows <b>total: N/A</b><b>.</b></p> <p>* The <b>available:</b> item is the total installed RAM minus some reserved and kernel code RAM (and in some cases iGPU assigned main system RAM) that is allocated on system boot, and thus is generally less than the actual physical RAM installed. This is called MemTotal in free/meminfo even though it isn't, though it is the total available the kernel has to work with.</p> <p>* The <b>used:</b> is the percent of the available RAM used, NOT of the total physical RAM.</p> <p>* The <b>igpu:</b> item either comes from Raspberry Pi gpu RAM, or from <i>/proc/iomem</i>. The latter source is Linux + superuser only, and is not guaranteed to be accurate, but sometimes is. That is for iGPU system RAM used, not for standalone GPUs with their own internal RAM. Not all types of internal VRAM are detectable, it depends on how the hardware assigns RAM to iGPU.</p> <p>Raspberry Pi uses <b>vcgencmd get_mem gpu</b> to get gpu RAM amount, if user is in video group and <b>vcgencmd</b> is installed.</p>  </dd> 
<dt><b>--memory-modules, <b>--mm</b></b></dt> 
<dd>Memory (RAM) data. Show only RAM arrays and modules in Memory report. Skip empty slots. See <b>-m</b>.  </dd> 
<dt><b>--memory-short, <b>--ms</b></b></dt> 
<dd>Memory (RAM) data. Show a one line RAM report in Memory. See <b>-m</b>. <p>Sample: <b>Report: arrays: 1 slots: 4 modules: 2 type: DDR4</b></p>  </dd> 
<dt><b>-M , <b>--machine</b></b></dt> 
<dd>Show machine data. Device, Motherboard, BIOS, and if present, System Builder (Like Lenovo). Older systems/kernels without the required <b>/sys</b> data can use <b>dmidecode</b> instead, run as root. If using <b>dmidecode</b>, may also show BIOS/UEFI revision as well as version. <b>--dmidecode</b> forces use of <b>dmidecode</b> data instead of <b>/sys</b>. Will also attempt to show if the system was booted by BIOS, UEFI, or UEFI [Legacy], the latter being legacy BIOS boot mode in a system board using UEFI. <p>Device information requires either <b>/sys</b> or <b>dmidecode</b>. Note that <b>other-vm?</b> is a type that means it's usually a VM, but inxi failed to detect which type, or positively confirm which VM it is. Primary VM identification is via systemd-detect-virt but fallback tests that should also support some BSDs are used. Less commonly used or harder to detect VMs may not be correctly detected. If you get an incorrect report, post an issue and we'll get it fixed if possible.</p> <p>Due to unreliable vendor data, device type will show: desktop, laptop, notebook, server, blade, plus some obscure stuff that inxi is unlikely to ever run on.</p>  </dd> 
<dt><b>-n , <b>--network-advanced</b></b></dt> 
<dd>Show Advanced Network device information in addition to that produced by <b>-N</b>. Shows interface, speed, MAC ID, state, etc.  </dd> 
<dt><b>-N , <b>--network</b></b></dt> 
<dd>Show Network device(s) information, including device driver. With <b>-x</b>, shows Bus ID, Port number.  </dd> 
<dt><b>-o , <b>--unmounted</b></b></dt> 
<dd>Show unmounted partition information (includes UUID and LABEL if available). Shows file system type if you have <b>lsblk</b> installed (Linux only). For BSD/GNU Linux: shows file system type if <b>file</b> is installed, and if you are root or if you have added to <b>/etc/sudoers</b> (sudo v. 1.7 or newer): <p><b>&lt;username&gt; ALL = NOPASSWD: /usr/bin/file (sample)</b></p> <p>doas users: see <b>man doas.conf</b> for setup.</p> <p>Does not show components (partitions that create the md-raid array) of md-raid arrays.</p> <p>To show partition labels or UUIDs (when available and relevant), use with <b>-l</b> or<b> -u</b>.</p>  </dd> 
<dt><b>-p , <b>--partitions-full</b></b></dt> 
<dd>Show full Partition information (<b>-P</b> plus all other detected mounted partitions). <p>To show partition labels or UUIDs (when available and relevant), use with <b>-l</b> or<b> -u</b>.</p>  </dd> 
<dt><b>--partitions-sort, <b>--ps</b> [dev-base|fs|id|label|percent-used|size|uuid|used]</b></dt> 
<dd>Change default sort order of partition report. Corresponds to <b>PARTITION_SORT</b> configuration item. These are the available sort options: <p><b>dev-base</b> - <b>/dev</b> partition identifier, like <b>/dev/sda1</b>. Note that it's an alphabetic sort, so <b>sda12</b> is before <b>sda2</b>.</p> <p><b>fs</b> - Partition filesystem. Note that sorts will be somewhat random if all filesystems are the same.</p> <p><b>id</b> - Mount point of partition (default).</p> <p><b>label</b> - Label of partition. If partitions have no labels, sort will be random.</p> <p><b>percent-used</b> - Percentage of partition size used.</p> <p><b>size</b> - KiB size of partition.</p> <p><b>uuid</b> - UUID of the partition.</p> <p><b>used</b> - KiB used of partition.</p>  </dd> 
<dt><b>-P , <b>--partitions</b></b></dt> 
<dd>Show basic Partition information. Shows, if detected: <b>/ /boot /boot/efi /home /opt /tmp /usr /usr/home /var</b> <b>/var/tmp /var/log</b> (for android, shows <b>/cache /data /firmware /system</b>). If <b>--swap</b> is not used, shows active swap partitions (never shows file or zram type swap). Use <b>-p</b> to see all mounted partitions. <p>To show partition labels or UUIDs (when available and relevant), use with <b>-l</b> or<b> -u</b>.</p>  </dd> 
<dt><b>--processes</b></dt> 
<dd>See <b>-t</b>.  </dd> 
<dt><b>-r , <b>--repos</b></b></dt> 
<dd>Show distro repository data. Currently supported repo types: <p><b>APK</b> (Alpine Linux + derived versions)</p> <p><b>APT</b> (Debian, Ubuntu + derived versions, as well as rpm based apt distros like PCLinuxOS or Alt-Linux)</p> <p><b>CARDS</b> (NuTyX + derived versions)</p> <p><b>EMERGE</b> (T2 SDE, svn target URL)</p> <p><b>EOPKG</b> (Solus)</p> <p><b>NETPKG</b> (Zenwalk/Slackware)</p> <p><b>NIX</b> (NixOS + other distros as alternate package manager)</p> <p><b>PACMAN</b> (Arch Linux, KaOS + derived versions)</p> <p><b>PACMAN-G2</b> (Frugalware + derived versions)</p> <p><b>PISI</b> (Pardus + derived versions)</p> <p><b>PKG</b> (OpenBSD, FreeBSD, NetBSD + derived OS types)</p> <p><b>PORTAGE</b> (Gentoo, Sabayon + derived versions)</p> <p><b>PORTS</b> (OpenBSD, FreeBSD, NetBSD + derived OS types)</p> <p><b>SBOPKG</b> (Slackware + derived versions)</p> <p><b>SBOUI</b> (Slackware + derived versions)</p> <p><b>SCRATCHPKG</b> (Venom + derived versions)</p> <p><b>SLACKPKG</b> (Slackware + derived versions)</p> <p><b>SLAPT_GET</b> (Slackware + derived versions)</p> <p><b>SLPKG</b> (Slackware + derived versions)</p> <p><b>TCE</b> (TinyCore)</p> <p><b>TAZPKG</b> (Slitaz)</p> <p><b>URPM</b> (Mandriva, Mageia + derived versions)</p> <p><b>XBPS</b> (Void)</p> <p><b>YUM/ZYPP</b> (Fedora, Red Hat, Suse + derived versions)</p> <p>More will be added as distro data is collected. If yours is missing please show us how to get this information and we'll try to add it.</p> <p>See <b>-rx</b>, <b>-rxx</b>, and <b>-ra</b> for installed package count information.</p>  </dd> 
<dt><b>-R , <b>--raid</b></b></dt> 
<dd>Show RAID data. Shows RAID devices, states, levels, device/array size, and components. See extra data with <b>-x</b> / <b>-xx</b>. <p>md-raid: If device is resyncing, also shows resync progress line.</p> <p>Note: supported types: lvm raid, md-raid, softraid, ZFS, and hardware RAID. Other software RAID types may be added, if the software RAID can be made to give the required output.</p> <p>The component ID numbers work like this: mdraid: the numerator is the actual mdraid component number; lvm/softraid/ZFS: the numerator is auto-incremented counter only. Eg. <b>Online: 1: sdb1</b></p> <p>If hardware RAID is detected, shows basic information. Due to complexity of adding hardware RAID device disk / RAID reports, those will only be added if there is demand, and reasonable reporting tools.</p>  </dd> 
<dt><b>--recommends</b></dt> 
<dd>Checks inxi application dependencies and recommends, as well as directories, then shows what package(s) you need to install to add support for each feature.  </dd> 
<dt><b>-s , <b>--sensors</b></b></dt> 
<dd>Show report from sensors if sensors installed/configured: Motherboard/CPU/GPU temperatures; detected fan speeds. GPU temperature when available. Nvidia shows screen number for multiple screens. IPMI sensors are also used (root required) if present. <p>See Advanced options <b>--sensors-use</b> or <b>--sensors-exclude</b> if you want to use only a subset of all sensors, or exclude one (currently only for <b>lm-sensors</b> and <b>/sys</b> sourced data).</p> <p>For current Linux, will fallback gracefully to using <b>/sys/class/hwmon</b> as sensor data source if <b>lm-sensors</b> is not installed. You can compare the two by using <b>--force sensors-sys</b> option with <b>-s</b>.</p> </dd> 
<dt><b>--slots</b></dt> 
<dd>Show PCI slots with type, speed, and status information.  </dd> 
<dt><b>--swap</b></dt> 
<dd>See <b>-j</b>  </dd> 
<dt><b>-S , <b>--system</b></b></dt> 
<dd>Show System information: host name, kernel, desktop environment (if in X), distro. With <b>-xx</b> show dm - or startx - (only shows if present and running if out of X), and if in X, with <b>-xxx</b> show more desktop info, e.g. taskbar or panel.  </dd> 
<dt><b>-t , <b>--processes</b></b></dt> 
<dd>[<b>c</b>|<b>m</b>|<b>cm</b>|<b>mc NUMBER</b>] Show processes. If no arguments, defaults to <b>cm</b>. If followed by a number, shows that number of processes for each type (default: <b>5</b>; if in IRC, max: <b>5</b>) <p>Make sure that there is no space between letters and numbers (e.g. write as <b>-t cm10</b>).</p>  </dd> 
<dt><b>-t c</b></dt> 
<dd>- CPU only. With <b>-x</b>, also shows memory for that process on same line.  </dd> 
<dt><b>-t m</b></dt> 
<dd>- memory only. With <b>-x</b>, also shows CPU for that process on same line. If the <b>-I</b> or <b>-m</b> lines are not triggered, will also show the system RAM used/total information. <p>See <b>-m</b> for explanation of <b>System RAM:</b> fields and values.</p>  </dd> 
<dt><b>-t cm</b></dt> 
<dd>- CPU+memory. With <b>-x</b>, shows also CPU or memory for that process on same line.  </dd> 
<dt><b>-u , <b>--uuid</b></b></dt> 
<dd>Show UUIDs. Use with <b>-j</b>, <b>-M</b> <b>-o</b>, <b>-p</b>, and <b>-P</b> to show partition/system board (not common) UUIDs. Requires one of those options. <p>Sample: <b>-opju</b>.</p>  </dd> 
<dt><b>-U , <b>--update</b></b></dt> 
<dd>Note - Maintainer may have disabled this function. <p>If inxi <b>-h</b> has no listing for <b>-U</b> then it's disabled.</p> <p>Auto-update inxi or pinxi. Note: if you installed as root, you must be root to update, otherwise user is fine. Also installs / updates current man page to: <b>/usr/local/share/man/man1</b> (if <b>/usr/local/share/man/</b> exists AND there is no inxi man page in <b>/usr/share/man/man1</b>, otherwise it goes to <b>/usr/share/man/man1</b>). This requires that you be root to write to that directory. See <b>--man</b> or <b>--no-man</b> to force or disable man install.</p> <p><b>-U</b> accepts the following options (inxi and pinxi):</p> <p>No arg - Get from main git branch.</p> <p>3 - Get the dev server (smxi.org) version. Be aware that pinxi when taken from here can be very unstable during active development! The inxi version is the stable master branch version. Also useful to update if you have SSL issues and <b>--no-ssl</b> works.</p> <p>4 - Get the dev server (smxi.org) FTP version (same as 3 version). Use if SSL issues and <b>--no-ssl</b> doesn't work. For very old systems with SSL 1, you will probably need to use this option, which bypasses HTTP downloading, and uses straight FTP to get the file from smxi.org server.</p> <p>[http|https|ftp] - Get a version of $self_name from your own server. Use the full download path, e.g.</p> <p><b>inxi -U https://myserver.com/inxi</b></p> <p>For failed downloads, use the debug option <b>--dbg 1</b> in addition to get more verbose failure reports.</p>  </dd> 
<dt><b>--usb</b></dt> 
<dd>See <b>-J</b>.  </dd> 
<dt><b>-v , <b>--verbosity</b></b></dt> 
<dd>Report verbosity levels. If no verbosity level number is given, 0 is assumed. Should not be used with <b>-b</b> or <b>-e</b> since the option that triggers the most features will override the one with fewer. <p>Supported levels: <b>0-8</b></p> <p>Can be used together with other options.</p> <p>Examples: <b>inxi -v 4 </b> or <b>inxi -v4</b> or <b>inxi --verbosity 4</b> or <b>inxi -zv8</b></p>  </dd> 
<dt><b>-v 0</b></dt> 
<dd>- Simple report. Same as: <b>inxi</b> (with no options).  </dd> 
<dt><b>-v 1</b></dt> 
<dd>- Basic report: System (<b>-S</b>); basic CPU (cores, type, average clock speed, and min/max speeds, if available); Graphics (<b>-G</b>); basic Disk; Info (<b>-I</b>).  </dd> 
<dt><b>-v 2</b></dt> 
<dd>- Adds: Machine (<b>-M</b>); Battery (<b>-B</b>) (if available); Networking devices (<b>-N</b>). Same as <b>inxi -b</b>.  </dd> 
<dt><b>-v 3</b></dt> 
<dd>- Adds: full CPU (<b>-C</b>); advanced network (<b>-n</b>); triggers <b>-x</b> extra data option.  </dd> 
<dt><b>-v 4</b></dt> 
<dd>- Adds: full Drive (<b>-D</b>); system Partitions (<b>-P</b>) (if present): <b>/ /home /var/ /boot</b>.  </dd> 
<dt><b>-v 5</b></dt> 
<dd>- Adds: memory/RAM (<b>-m</b>); audio device (<b>-A</b>); bluetooth (<b>-E</b>) (if present); RAID data (<b>-R</b>) (if present); partition label (<b>-l</b>) and UUID (<b>-u</b>); swap (<b>-j</b>); sensors (<b>-s</b>),  </dd> 
<dt><b>-v 6</b></dt> 
<dd>- Adds: full mounted partitions (<b>-p</b>); unmounted partitions (<b>-o</b>); optical drives (<b>-d</b>); USB (<b>-J</b>); triggers <b>-xx</b> extra data option.  </dd> 
<dt><b>-v 7</b></dt> 
<dd>- Adds: full CPU flags/features (<b>-f</b>); advanced network IP (<b>-i</b>); triggers <b>-xxx</b>; forces battery (<b>-B</b>), bluetooth (<b>-E</b>), Logical devices (<b>-L</b>) and RAID (<b>-R</b>) regardless whether data was found for them or not.  </dd> 
<dt><b>-v 8</b></dt> 
<dd>- Adds: PCI slots (<b>--slots</b>); GPU advanced EDID data (<b>--edid</b>); Repos (<b>-r</b>); Processes (<b>-tcm</b>); triggers <b>-a</b> admin data option. This is all the available system data.  </dd> 
<dt><b>--version, <b>--vf</b></b></dt> 
<dd>inxi full version and license information. Prints information then exits.  </dd> 
<dt><b>--version-short, <b>--vs</b></b></dt> 
<dd>inxi single line version information. Prints information if not short form (which shows version info already). Does not exit unless used without any other options. Can be used with normal line options, and prints version info line as first line of output.  </dd> 
<dt><b>-w , <b>--weather [location]</b></b></dt> 
<dd>DO NOT USE THIS FEATURE FOR AUTOMATED WEATHER UPDATES! Automated or excessive use will lead to your being blocked from any further access. This feature is not meant for widget type weather monitoring, or Conky type use. It is meant to get weather when you need to see it, for example, on a remote server. If you did not type the weather option in manually, it's an automated request. <p>Adds weather line for your current location (by IP address) if no location requested. To get weather for an alternate location, add <b>[location]</b>. See also <b>-x</b>, <b>-xx</b>, <b>-xxx</b> options. Please note that your distribution's maintainer may chose to disable this feature.</p> <p>With optional <b>[location]</b> - get weather/time for an alternate location. Accepts postal/zip code[, country], city,state pair, or latitude,longitude. Note: city/country/state names must not contain spaces. Replace spaces with the '<b>+</b>' sign. Don't place spaces around any commas. Postal code is not reliable except for North America and maybe the UK. Try postal codes with and without country code added. Note that City,State applies only to USA, otherwise it's City,Country. If country name (english) does not work, try 2 character country code (e.g. Spain: es; Great Britain: gb).</p> <p>See <i>https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2</i> for current 2 letter country codes.</p> <p>Use only ASCII letters in city/state/country names.</p> <p>Examples: <b>-w</b> OR <b>-w 95623,us</b> OR <b>-w Boston,MA</b> OR <b>-w 45.5234,-122.6762</b> OR <b>-w new+york,ny</b> OR <b>-w bodo,norway</b>.</p>  </dd> 
<dt><b>--weather-source, <b>--ws [source-id]</b></b></dt> 
<dd>[<b>1-9</b>] Switches weather data source. Possible values are <b>1-9</b>. <b>1-4</b> will generally be active, and <b>5-9</b> may or may not be active, so check. <b>1</b> may not support city / country names with spaces (even if you use the <b>+</b> sign instead of space). <b>2</b> offers pretty good data, but may not have all small city names for <b>-w location</b>. <p>Please note that the data sources are not static per value, and can change any time, or be removed, so always test to verify which source is being used for each value if that is important to you. Data sources may be added or removed on occasions, so try each one and see which you prefer. If you get unsupported source message, it means that number has not been implemented.</p>  </dd> 
<dt><b>--weather-unit, <b>--wu [unit]</b></b></dt> 
<dd>[<b>m</b>|<b>i</b>|<b>mi</b>|<b>im</b>] Sets weather units to metric (<b>m</b>), imperial (<b>i</b>), metric (imperial) (<b>mi</b>, default), imperial (metric) (<b>im</b>). If metric or imperial not found,sets to default value, or <b>N/A</b>.  </dd>
</dl> <h2>FILTER OPTIONS</h2>
<p>The following options allow for applying various types of filtering to the output.</p>

<dl> 
<dt><b>--filter , <b>--filter-override</b></b></dt> 
<dd>See <b>-z</b>, <b>-Z</b>.  </dd> 
<dt><b>--filter-label, <b>--filter-uuid</b>, <b>--filter-vulnerabilities</b></b></dt> 
<dd>See <b>--zl</b>, <b>--zu</b>, <b>--zv</b>.  </dd> 
<dt><b>--host</b></dt> 
<dd>Turns on hostname in System line. Overrides inxi config file value (if set): <p><b>SHOW_HOST='false'</b> - Same as: <b>SHOW_HOST='true'</b></p> <p>This is an absolute override, the host will always show no matter what other switches you use.</p>  </dd> 
<dt><b>--no-host</b></dt> 
<dd>Turns off hostname in System line. This is default when using <b>-z</b>, for anonymizing inxi report for posting on forums or IRC. Overrides configuration value (if set): <p><b>SHOW_HOST='true'</b> - Same as: <b>SHOW_HOST='false'</b></p> <p>This is an absolute override, the host will not show no matter what other switches you use.</p>  </dd> 
<dt><b>-z, <b>--filter</b></b></dt> 
<dd>Adds security filters for IP addresses, serial numbers, MAC, location (<b>-w</b>), and user home directory name. Removes Host:. On by default for IRC clients.  </dd> 
<dt><b>--za, <b>--filter-all</b></b></dt> 
<dd>Shortcut to trigger <b>-z</b>, <b>--zl</b>, <b>--zu</b>, <b>--zv</b>. All the filters, that is.  </dd> 
<dt><b>--zl, <b>--filter-label</b></b></dt> 
<dd>Filter partition label names from <b>-j</b>, <b>-o</b>, <b>-p</b>, <b>-P</b>, and <b>-Sa</b> (root=LABEL=...). Generally only useful in very specialized cases.  </dd> 
<dt><b>--zu, <b>--filter-uuid</b></b></dt> 
<dd>Filter partition UUIDs from <b>-j</b>, <b>-o</b>, <b>-p</b>, <b>-P</b>, <b>-Sa</b> (root=UUID=...), <b>-Mxxx</b> board UUID. Useful in specialized cases.  </dd> 
<dt><b>--zv, <b>--filter-v</b>, <b>--filter-vulnerabilities</b></b></dt> 
<dd>Filter Vulnerabilities report from <b>-Ca</b>. Generally only useful in very specialized cases.  </dd> 
<dt><b>-Z , <b>--filter-override </b>, <b>--no-filter</b></b></dt> 
<dd>Absolute override for output filters. Useful for debugging networking issues in IRC for example.  </dd>
</dl> <h2>OUTPUT CONTROL OPTIONS</h2>
<p>The following options allow for modifying the output in various ways.</p>

<dl> 
<dt><b>-c , <b>--color</b> [<b>0</b>-<b>42</b>]</b></dt> 
<dd>Set color scheme. If no scheme number is supplied, 0 is assumed.  </dd> 
<dt><b>-c [<b>94</b>-<b>99</b>]</b></dt> 
<dd>These color selectors run a color selector option prior to inxi starting which lets you set the config file value for the selection. <p>NOTE: All configuration file set color values are removed when output is piped or redirected. You must use the explicit runtime <b>-c [color number]</b> option if you want color codes to be present in the piped/redirected output.</p> <p>Color selectors for each type display (NOTE: IRC and global only show safe color set):</p>  </dd> 
<dt><b>-c 94</b></dt> 
<dd>- Console, out of X.  </dd> 
<dt><b>-c 95</b></dt> 
<dd>- Terminal, running in X - like xTerm.  </dd> 
<dt><b>-c 96</b></dt> 
<dd>- GUI IRC, running in X - like XChat, Quassel, Konversation etc.  </dd> 
<dt><b>-c 97</b></dt> 
<dd>- Console IRC running in X - like irssi in xTerm.  </dd> 
<dt><b>-c 98</b></dt> 
<dd>- Console IRC not in X.  </dd> 
<dt><b>-c 99</b></dt> 
<dd>- Global - Overrides/removes all settings. <p>Setting a specific color type removes the global color selection.</p>  </dd> 
<dt><b>--export [json|screen|xml]</b></dt> 
<dd>See <b>--output</b>.  </dd> 
<dt><b>--export-file [full path to output fil]</b></dt> 
<dd>See <b>--output-file</b>.  </dd> 
<dt><b>--indent [11-xx]</b></dt> 
<dd>Change primary wide indent width. Generally useless. Only applied if output width is greater than max wrap width (see <b>--max-wrap</b>). Use configuration item <b>INDENT</b> to make permanent.  </dd> 
<dt><b>--indents [0-10]</b></dt> 
<dd>Change primary wrap mode, second, and <b>-y1</b> level indents. First indent level only applied if output width is less than max wrap width (see <b>--max-wrap</b>). 0 disables all wrapped indents and all second level indents. Use configuration item <b>INDENTS</b> to make permanent.  </dd> 
<dt><b>--max-wrap, <b>--wrap-max [integer]</b></b></dt> 
<dd>Overrides default or configuration set line starter wrap width value. Wrap max is the maximum width that inxi will wrap line starters (e.g. <b>Info:</b>) to their own lines, with data lines indented default 2 columns (use <b>--indents</b> to change). <p>If terminal/console width or <b>--width</b> is less than wrap width, wrapping of line starter occurs. If <b>80</b> or less, no wrapping will occur. Overrides internal default value (110) and user configuration value <b>MAX_WRAP</b>.</p>  </dd> 
<dt><b>--output, <b> --export [json|screen|xml]</b></b></dt> 
<dd>Change data output type. Requires <b>--output-file</b>. <b>screen</b> is the inxi default mode, and is useful only to override a configuration file value. <p>See this page <i>https://smxi.org/docs/inxi-json-xml-output.htm</i> BEFORE you post an issue about not understanding, or being unable to use, the output format! That gives a fairly complete explanation of what the output means, and how to work with it. It is not a tutorial, and it will not teach you to program, if you don't know how to work with json/xml structures using a proper language, then this feature is not meant for you.</p>  </dd> 
<dt><b>--output-file, <b> --export-file [full path to output file|print]</b></b></dt> 
<dd>This is the file to write the output to. The given directory path must exist. <p>To print the data type results to stdout, use <b>print</b>.</p>  </dd> 
<dt><b>--separator, <b>--sep [character(s)]</b></b></dt> 
<dd>Change the default report key: value separator <b>:</b> to something else. Make permanent with configuration item <b>SEP2_CONSOLE</b>.  </dd> 
<dt><b>--wrap-max [integer]</b></dt> 
<dd>See <b>--max-wrap</b>.  </dd> 
<dt><b>-y, <b>--width [integer]</b></b></dt> 
<dd>This is an absolute width override which sets the output line width max. Overrides <b>COLS_MAX_IRC</b>, <b>COLS_MAX_NO_DISPLAY</b>, <b>COLS_MAX_CONSOLE</b> configuration items, or the actual widths of the terminal. <p>* <b>-y</b> - sets default width of 80 columns. <br/> * <b>-y [60-xxx]</b> - sets width to given number. Must be 60 or more. <br/> * <b>-y 1</b> - switches to a single indented key/value pair per line, and removes all long line wrapping (similar to <b>dmidecode</b> output). Not recommended for use with <b>-Y</b>; <br/> * <b>-y -1</b> - removes width limits (if assigned by configuration items).</p> <p>Examples: <br/> <b>inxi -exx -y 130</b> <br/> <b>inxi -exxy</b> <br/> <b>inxi -bay1</b></p>  </dd> 
<dt><b>-Y, <b>--height</b>, <b>--less [-3-[integer]</b></b></dt> 
<dd>Control output height. Useful when in console, and scrollback not available. Breaks output flow based on values provided. <p>* <b>-Y 0</b> or <b>-Y</b> - Set default max height to terminal height. <br/> * <b>-Y [1-xxx]</b> - set max output block height height in lines. <br/> * <b>-Y -1</b> - Print out one primary data item block (like <b>CPU:</b>, <b>System:</b>) at a time. Useful for very long outputs like <b>-ea</b>, <b>-v8</b>, etc. Not available for <b>-h</b>. <br/> * <b>-Y -2</b> - Do not disable output colors when redirected or piped to another program. Useful if piping output to <b>less -R</b> for example. This does not limit the height otherwise since the expectation it is being piped to another program like <b>less</b> which will handle that. <br/> * <b>-Y -3</b> - Restore default unlimited output lines if <b>LINES_MAX</b> configuration item set.</p> <p>Recommended to use the following for very clean up and down scrollable output out of display, while retaining the color schemes, which are normally removed with piping or redirect:</p> <p><b>pinxi -v8Y -2 | less -R</b></p> <p>Note: since it's not possible for inxi to know how many actual terminal lines are being used by terminal wrapped output, with <b>-y 1</b> , it may be better in general to use a fixed height like:</p> <p><b>-y 1 -Y 20</b> instead of: <b>-y 1 -Y</b></p>  </dd>
</dl> <h2>EXTRA DATA OPTIONS</h2>
<p>These options can be triggered by one or more <b>-x</b>. Alternatively, the <b>-v</b> options trigger them in the following way: <b>-v 3</b> adds <b>-x</b>; <b>-v 6</b> adds <b>-xx</b>; <b>-v 7</b> adds <b>-xxx</b></p>
<p>These extra data triggers can be useful for getting more in-depth data on various options. They can be added to any long form option list, e.g.: <b>-bxx</b> or <b>-Sxxx</b></p>
<p>There are 3 extra data levels: <br/> <b>-x</b>, <b>-xx</b>, <b>-xxx</b> <br/> OR <br/> <b>--extra 1</b>, <b>--extra 2</b>, <b>--extra 3</b></p>
<p>The following details show which lines / items display extra information for each extra data level.</p>

<dl> 
<dt><b>-x -A</b></dt> 
<dd>- Adds (if available and/or relevant) <b>vendor:</b> item, which shows specific vendor [product] information. <p>- Adds version/port(s)/driver version (if available) for each device.</p> <p>- Adds PCI/USB ID of each device.</p> <p>- Adds inactive sound servers/APIs, if detected.</p>  </dd> 
<dt><b>-x -B</b></dt> 
<dd>- Adds battery <b>health:</b> (uncommon. If other than 'good', always shows for <b>-B</b>. <p>- Adds battery temperature, in C (uncommon).</p> <p>- Adds vendor/model, battery status (if battery present).</p> <p>- Adds attached battery powered peripherals (<b>Device-[number]:</b>) if detected (keyboard, mouse, etc.).</p> <p>- Adds battery <b>volts:</b>, <b>min:</b> voltages. Note that if difference is critical, that is current voltage is too close to minimum voltage, shows without <b>-x</b>.</p>  </dd> 
<dt><b>-x -C</b></dt> 
<dd>- Adds bogomips to CPU speed report (if available). <p>- Adds <b>L1:</b> and <b>L3:</b> cache types if either are present/available. For BSD or legacy Linux, uses dmidecode + doas/sudo/root. Force use of dmidecode cache values by adding <b>--dmidecode</b>. This will override /sys based cache data, which tends to be better, so in general don't do that.</p> <p>- Adds <b>boost: [enabled|disabled]</b> if detected, aka <b>turbo</b>. Not all CPUs have this feature.</p> <p>- Adds CPU <b>Flags-basic:</b> (short list). Use <b>-f</b> to see full flag/feature list.</p> <p>- Adds CPU microarchitecture + revision (e.g. Sandy Bridge, K8, ARMv8, P6, etc.). Only shows data if detected. Newer microarchitectures will have to be added as they appear, and require the CPU family ID, model ID, and stepping.</p> <p>- Adds, if smt (Simultaneous MultiThreading) is available but disabled, after <b>type:</b> data <b>smt: disabled</b>. <b>type: MT</b> means it's enabled. See <b>-Cxxx</b>.</p> <p>Examples: <br/> <b>arch: Sandy Bridge rev: 2</b> <br/> <b>arch: K8 rev.F+ rev: 2</b></p> <p>If unable to non-ambiguosly determine architecture, will show something like: <b>arch: Amber Lake note: check rev: 9</b></p> <p>- Adds CPU highest speed after <b>avg: [speed] high: [speed]</b> if greater than 1 core and cores have different speeds. Linux only.</p>  </dd> 
<dt><b>-x -d</b></dt> 
<dd>- Adds more items to <b>Features</b> line of optical drive; dds rev version to optical drive.  </dd> 
<dt><b>-x -D</b></dt> 
<dd>- Adds drive temperature with disk data. <p>Method 1: Systems running Linux kernels ~5.6 and newer should have <b>drivetemp</b> module data available. If so, drive temps will come from /sys data for each drive, and will not require root or hddtemp. This method is MUCH faster than using hddtemp. Note that NVMe drives do not require <b>drivetemp</b>.</p> <p>If your <b>drivetemp</b> module is not enabled, enable it:</p> <p><b>modprobe drivetemp</b></p> <p>Once enabled, add <b>drivetemp</b> to <b>/etc/modules</b> or <b>/etc/modules-load.d/***.conf</b> so it starts automatically.</p> <p>If you see drive temps running as regular user and you did not configure system to use doas/sudo hddtemp, then your system supports this feature. If no /sys data is found, inxi will try to use hddtemp methods instead for that drive. Hint: if temp is /sys sourced, the temp will be to 1 decimal, like 34.8, if hddtemp sourced, they will be integers.</p> <p>Method 2: if you have hddtemp installed, if you are root or if you have added to <b>/etc/sudoers</b> (sudo v. 1.7 or newer):</p> <p><b>&lt;username&gt; ALL = NOPASSWD: /usr/sbin/hddtemp (sample)</b></p> <p>doas users: see <b>man doas.conf</b> for setup.</p> <p>You can force use of <b>hddtemp</b> for all drives using <b>--hddtemp</b>.</p> <p>- If free LVM volume group size detected (root required), show <b>lvm-free:</b> on Local Storage line. This is how much unused space the VGs contain, that is, space not assigned to LVs.</p>  </dd> 
<dt><b>-x -E (<b>--bluetooth</b>)</b></dt> 
<dd>- Adds (if available and/or relevant) <b>vendor:</b> item, which shows specific vendor [product] information. <p>- Adds PCI/USB Bus ID of each device.</p> <p>- Adds driver version (if available) for each device.</p> <p>- Adds (if available, <b>btmgmt</b>, <b>hciconfig</b> only) LMP (HCI if no LMP data, and HCI if HCI/LMP versions are different) version (if available) for each HCI ID.</p>  </dd> 
<dt><b>-x -G</b></dt> 
<dd>- Adds GPU micro-architecture (if AMD/Intel/Nvidia and detected). <p>- Adds PCI/USB ID of each device.</p> <p>- Adds (if available and/or relevant) <b>vendor:</b> item, which shows specific vendor [product] information.</p> <p>- <b>X.org:</b> Adds (for single GPU, nvidia driver) screen number that GPU is running on.</p> <p>- Adds device temperature for each discrete device (Linux only).</p> <p>- For EGL, adds active/inactive platform report.</p> <p>- For OpenGL (<b>X.org</b> only) adds direct render status, GLX version.</p> <p>- For Vulkan, adds device count.</p>  </dd> 
<dt><b>-x -i</b></dt> 
<dd>- Adds IP v6 additional scope data, like Global, Site, Temporary for each interface. <p>Note that there is no way we are aware of to filter out the deprecated IP v6 scope site/global temporary addresses from the output of <b>ifconfig</b>. The <b>ip</b> tool shows that clearly.</p> <p><b>ip-v6-temporary</b> - (<b>ip</b> tool only), scope global temporary. Scope global temporary deprecated is not shown</p> <p><b>ip-v6-global</b> - scope global (<b>ifconfig</b> will show this for all types, global, global temporary, and global temporary deprecated, <b>ip</b> shows it only for global)</p> <p><b>ip-v6-link</b> - scope link (<b>ip</b>/<b>ifconfig</b>) - default for <b>-i</b>.</p> <p><b>ip-v6-site</b> - scope site (<b>ip</b>/<b>ifconfig</b>). This has been deprecated in IPv6, but still exists. <b>ifconfig</b> may show multiple site values, as with global temporary, and global temporary deprecated.</p> <p><b>ip-v6-unknown</b> - unknown scope</p>  </dd> 
<dt><b>-x -I</b></dt> 
<dd>- Adds current init system (and init rc in some cases, like OpenRC). With <b>-xx</b>, shows init/rc version number, if available. <p>- Adds default system compilers. With <b>-xx</b>, also show other installed compiler versions.</p> <p>- Adds current runlevel/target (not available with all init systems).</p> <p>- Adds total packages discovered in system. See <b>-xx</b> and <b>-a</b> for per package manager type reports. Moves to <b>Repos</b> if <b>-rx</b>.</p> <p>If your package manager is not supported, please file an issue and we'll add it. That requires the full output of the query or method to discover all installed packages on your system, as well of course as the command or method used to discover those.</p> <p>- If in shell (i.e. not in IRC client), adds shell version number, if available.</p>  </dd> 
<dt><b>-x -j (<b>--swap</b>)</b></dt> 
<dd>Add <b>mapper:</b>. See <b>-x -o</b>.  </dd> 
<dt><b>-x -J (<b>--usb</b>)</b></dt> 
<dd>- For Devices, adds driver(s). <p>- Adds, if available, USB speed in base 10 bits/s (Si) units <b>Mb/s</b> or <b>Gb/s</b> (may be incorrect on BSDs due to non reliable data source). These are base 10 bits per second. This unit corresponds to the standard units the USB consortium uses to indicate speeds, but not to how most of the rest of your system reports sizes. Use <b>-Jxx</b> to add base 2 IEC Byte/second speeds.</p>  </dd> 
<dt><b>-x -L (<b>--logical</b>)</b></dt> 
<dd>- Adds <b>dm: dm-x</b> to VG &gt; LV and other Device types. This can help tracking down which device belongs to what.  </dd> 
<dt><b>-x -m, <b>--memory-modules</b></b></dt> 
<dd>- If present, adds maximum memory module/device size in the Array line. Only some systems will have this data available. Shows estimate if it can generate one.  </dd> 
<dt><b>-x -N</b></dt> 
<dd>- Adds (if available and/or relevant) <b>vendor:</b> item, which shows specific vendor [product] information. <p>- Adds version/port(s)/driver version (if available) for each device;</p> <p>- Adds PCI/USB ID of each device.</p> <p>- Adds device temperature for each discrete device (Linux only).</p>  </dd> 
<dt><b>-x -o, <b>-x -p</b>, <b>-x -P</b></b></dt> 
<dd>- Adds <b>mapper:</b> (the <b>/dev/mapper/</b> partition ID) if mapped partition. <p>Example: <b>ID-4: /home ... dev: /dev/dm-6 mapped: ar0-home</b></p>  </dd> 
<dt><b>-x -r</b></dt> 
<dd>- Adds Package info. See <b>-Ix</b>  </dd> 
<dt><b>-x -R</b></dt> 
<dd>- md-raid: Adds second RAID Info line with extra data: blocks, chunk size, bitmap (if present). Resync line, shows blocks synced/total blocks. <p>- Hardware RAID: Adds driver version, Bus ID.</p>  </dd> 
<dt><b>-x -s</b></dt> 
<dd>- Adds basic voltages: 12v, 5v, 3.3v, vbat (<b>ipmi</b>, <b>lm-sensors /</b> <b>/sys/class/hwmon</b> if present).  </dd> 
<dt><b>-x -S</b></dt> 
<dd>- Adds Kernel compiler version. <p>- Adds to <b>Distro:</b> <b>base:</b> if detected. System base will only be seen on a subset of distributions. The distro must be both derived from a parent distro (e.g. Mint from Ubuntu), and explicitly added to the supported distributions for this feature. Due to the complexity of distribution identification, these will only be added as relatively solid methods are found for each distribution system base detection.</p>  </dd> 
<dt><b>-x --slots</b></dt> 
<dd>- Adds slot <b>bus-ID:</b>, if found.  </dd> 
<dt><b>-x -t (<b>--processes</b>)</b></dt> 
<dd>- Adds memory use report to CPU (<b>-xt c</b>), and CPU use to memory (<b>-xt m</b>).  </dd> 
<dt><b>-x -w</b></dt> 
<dd>- Adds humidity and barometric pressure. <p>- Adds wind speed and direction.</p>  </dd> 
<dt><b>-xx -A</b></dt> 
<dd>- Adds vendor:product ID for each device. <p>- Adds PCIe speed and lanes item (Linux only, if detected).</p> <p>- Adds for USB devices USB rev, speed, lanes (lanes Linux only).</p> <p>- Adds <b>with: [item] </b><b>status: [state/plugin]</b> helper daemons/plugins for the sound API/server.</p>  </dd> 
<dt><b>-xx -B</b></dt> 
<dd>- Adds current power use, in watts (if available). <p>- Adds serial number.</p> <p>- Adds a <b>charging:</b> container for all charging specific information.</p> <p>- Adds charge cycles (NOTE: there appears to be a problem with the Linux kernel obtaining the cycle count, so this often shows <b>0</b>. There's nothing that can be done about this glitch, the data is simply not available as of 2018-04-03), Since 0 isn't a real value, shows N/A if not found or 0.</p>  </dd> 
<dt><b>-xx -D</b></dt> 
<dd>- Adds HDD/SSD drive serial number. <p>- Adds drive speed (if available). This is the theoretical top speed of the device as reported. This speed may be restricted by system board limits, eg. a SATA 3 drive on a SATA 2 board may report SATA 2 speeds, but this is not completely consistent, sometimes a SATA 3 device on a SATA 2 board reports its design speed.</p> <p>NVMe drives: adds lanes, and (per direction) speed is calculated with lane speed * lanes * PCIe overhead. PCIe 1 and 2 have data rates of GT/s * .8 = Gb/s (10 bits required to transfer 8 bits of data). PCIe 3 and greater transfer data at a rate of GT/s * 128/130 * lanes = Gb/s (130 bits required to transfer 128 bits of data).</p> <p>For a PCIe 3 NVMe drive, with speed of <b>8 GT/s</b> and <b>4</b> lanes (<b>8GT/s * 128/130 * 4 = 31.6 Gb/s</b>):</p> <p><b>speed: 31.6 Gb/s lanes: 4</b></p> <p>- Adds HDD/SSD drive duid, if available. Some BSDs have it.</p> <p>- Adds for USB drives USB rev, speed, lanes (lanes Linux only).</p>  </dd> 
<dt><b>-xx -E (<b>--bluetooth</b>)</b></dt> 
<dd>- Adds vendor:product ID of each device. <p>- Adds PCIe speed and lanes item (Linux only, and if PCIe bluetooth, which is rare).</p> <p>- Adds for USB devices USB rev, speed, lanes (lanes Linux only).</p> <p>- Adds (<b>hciconfig </b>only) LMP subversion (and/or HCI revision if applicable) for each device.</p>  </dd> 
<dt><b>-xx -G</b></dt> 
<dd>Triggers much more complete Screen/Monitor report. <p><b>X.org:</b> requires <b>xdpyinfo</b> or <b>xrandr</b>, and the advanced per monitor feature requires <b>xrandr</b>.</p> <p><b>Wayland:</b> requires any tool capable of showing monitor and resolution information. <b>Sway</b> has <b>swaymsg</b>, <b>weston-info</b> or <b>wayland-info</b> can show Wayland information on any Wayland compositor, and <b>wlr-randr</b> can show Wayland information for any <b>wlroots</b> based compositor.</p> <p>Further note that all references to <b>Displays</b>, <b>Screens</b>, and <b>Monitors</b> are referring to the <b>X</b> or <b>Wayland</b> technical terms, not normal consumer usage.</p> <p><b>X.org:</b> 1 <b>Display</b> runs 1 or more <b>Screens</b>, and 1 <b>Screen</b> runs 1 or more <b>Monitors</b>.</p> <p><b>Wayland:</b> The <b>Display</b> is the primary container, and it can contain 1 or more <b>Monitors</b>.</p> <p>- Adds vendor:product ID of each device.</p> <p>- Adds PCIe speed and lanes item (Linux only, and if PCIe device and detected).</p> <p>- Adds for USB devices USB rev, speed, lanes (lanes Linux only).</p> <p>- Adds output port IDs, active, off (connected but disabled, like a closed laptop lid) and empty. Example:</p> <p><b>ports: active: DVI-I-1,VGA-1 empty: HDMI-A-1</b></p> <p>- Adds <b>Display</b> ID. X.org: the Display running the Screen that runs the Monitors; Wayland: the Display that runs the monitors.</p> <p>- Adds compositor, if found (always shows for Wayland).</p> <p>- <b>Wayland:</b> Adds to <b>Display</b> <b>d-rect:</b> if &gt; 1 monitors in Display. This is the size of the rectangle Wayland creates to situate the monitors in.</p> <p>- <b>X.org:</b> If available, shows <b>alternate:</b> Xorg drivers. This means a driver on the default list of drivers Xorg automatically checks for the device, but which is not installed. For example, if you have <b>nouveau</b> driver, <b>nvidia</b> would show as alternate if it was not installed. Note that <b>alternate:</b> does NOT mean you should have it, it's just one of the drivers Xorg checks to see if is present and loaded when checking the device. This can let you know there are other driver options. Note that if you have explicitly set the driver in <b>xorg.conf</b>, Xorg will not create this automatic check driver list.</p> <p>- <b>Xorg:</b> Adds total number of <b>Screens</b> listed for the current <b>Display</b>.</p> <p>- <b>Xorg:</b> Adds default <b>Screen</b> ID if Screen (not monitor!) total is greater than 1.</p> <p>- <b>X.org:</b> Adds <b>Screen</b> line, which includes the ID (<b>Screen: 0</b>) then <b>s-res</b> (Screen resolution), <b>s-dpi</b>. Remember, this is an Xorg <b>Screen</b>, NOT a monitor screen, and the information listed is about the Xorg Screen! It may at times be the same as a single monitor system, but usually it's different in some ways. Note that the physical monitor dpi and the Xorg dpi are not necessarily the same thing, and can vary widely.</p> <p>- Adds <b>Monitor</b> lines. Monitors are a subset of a <b>Screen</b> (X.org) or <b>Display</b> (Wayland), each of which can have one or more monitors. Normally a dual monitor setup is 2 monitors run by one Xorg Screen/Wayland Display.</p> <p>- <b>res:</b> is the current monitor mode, along with the frequency <b>hz:</b>.</p> <p>- <b>pos: [primary,]{position string|row-col}</b> (X.org: requires <b>xrandr</b>; Wayland: requires <b>swaymsg</b> [sway], <b>wlr-randr</b> [wlroots based compositors], <b>weston-info</b> / <b>wayland-info</b> [all]). Uses either explicit <b>primary</b> value or +0+0 position if no primary monitor value set. <b>pos:</b> does not show for single monitor setups, or if no position data was found.</p> <p>Position is text (left, center, center-l, center-r, right, top, top-left, top-center, top-right, middle, middle-c, middle-r, bottom, bottom-l, bottom-c, bottom-r) if monitors fit within the following grids: 1x2, 1x3, 1x4, 2x1, 2x2, 2x3, 3x1, 3x2, 3x3. If layout not supported in text, uses [row-nu]-[column-nu] instead to indicate the monitor's position in its grid.</p> <p>The position is based on the upper left corner of each monitor relative to the grid of monitors that the <b>Xorg</b> <b>Screen</b> is composed of.</p> <p>- <b>diag:</b> monitor screen diagonal in mm (inches). Note that this is the real monitor size, not the Xorg full Screen diagonal size, which can be quite different.</p> <p>- For EGL, shows platform by specific platforms, with driver and egl version if different from the main one.</p> <p>- For OpenGL, adds ES version (<b>es-v</b>) if available. If the Display line did not find an X11 display ID, the ID (e.g. <b>:0.0</b>) will show here instead.</p> <p>- For OpenGL, Vulkan, adds <b>device-ID</b>, if available.</p> <p>- For Vulkan, adds per Device ID report (type, driver, device-ID).</p>  </dd> 
<dt><b>-xx -I</b></dt> 
<dd>- Addes <b>Power:</b> parent for power data children <b>uptime:</b> and adds <b>wakeups:</b>. Wakeups shows how many times the machine has been woken from suspend state during current uptime period (if available, Linux only). 0 value means the machine has not been suspended. <p>- Adds init type version number (and rc if present).</p> <p>- Adds alternate (<b>alt:</b>) detected installed compiler versions (if present).</p> <p>- Adds system default runlevel/target, if detected. Supports Systemd / Upstart /SysVinit type defaults.</p> <p>- Shows <b>Packages:</b> counts by discovered package manager types (<b>pm:</b>). In cases where only 1 pm had results, does not show total after <b>Packages:</b>. Does not show installed package managers with 0 packages. See <b>-a</b> for full report. Moves to <b>Repos</b> if <b>-rxx</b>.</p> <p>- Adds parent program (or pty/tty) that started shell, if not IRC client.</p>  </dd> 
<dt><b>-xx -j (<b>--swap</b>), <b>-xx -p</b>, <b>-xx -P</b></b></dt> 
<dd>- Adds swap priority to each swap partition (for <b>-P</b>) used, and for all swap types (for <b>-j</b>).  </dd> 
<dt><b>-xx -J (<b>--usb</b>)</b></dt> 
<dd>- Adds vendor:chip id. <p>- Adds USB lanes. Uses tx (transmit) lane count for total unless rx and tx counts are different (eg: <b>lanes: rx: 2 tx: 4</b>). Linux only. See <b>-Ja</b> for sample report.</p>  </dd> 
<dt><b>-xx -L (<b>--logical</b>)</b></dt> 
<dd>- Adds internal LVM Logical volumes, like raid image and meta data volumes. <p>- Adds full list of Components, sub-components, and their physical devices.</p> <p>- For LVM RAID, adds a RAID report line (if not <b>-R</b>). Read up on LVM documentation to better understand their use of the term 'stripes'.</p>  </dd> 
<dt><b>-xx -m, <b>--memory-modules</b></b></dt> 
<dd>- Adds memory device Manufacturer. <p>- Adds memory device Part Number (<b>part-no:</b>). Useful for ordering new or replacement memory sticks etc. Part numbers are unique, particularly if you use the word <b>memory</b> in the search as well. With <b>-xxx</b>, also shows serial number.</p> <p>- Adds single/double bank memory, if data is found. Note, this may not be 100% right all of the time since it depends on the order that data is found in <b>dmidecode</b> output for <b>type 6</b> and <b>type 17</b>.</p> <p>- Adds, if present, memory array voltage. Only some legacy systems will have this data available.</p> <p>- Adds memory module current configured operating voltage, if available.</p>  </dd> 
<dt><b>-xx -M</b></dt> 
<dd>- Adds chassis information, if data is available. Also shows BIOS ROM size if using <b>dmidecode</b>. <p>- Adds board part number (<b>part-nu:</b>) if available. This is not commonly found.</p>  </dd> 
<dt><b>-xx -N</b></dt> 
<dd>- Adds vendor:product ID for each device. <p>- Adds PCIe speed and lanes item (Linux only, and if PCIe device and detected).</p> <p>- Adds for USB devices USB rev, speed, lanes (lanes Linux only).</p>  </dd> 
<dt><b>-xx -r</b></dt> 
<dd>- Adds to <b>Packages:</b> info. See <b>-Ixx</b>  </dd> 
<dt><b>-xx -R</b></dt> 
<dd>- md-raid: Adds superblock (if present) and algorithm. If resync, shows progress bar. <p>- Hardware RAID: Adds Chip vendor:product ID.</p>  </dd> 
<dt><b>-xx -s</b></dt> 
<dd>- Adds DIMM/SOC voltages, if present (<b>ipmi</b> only).  </dd> 
<dt><b>-xx -S</b></dt> 
<dd> <p>- Adds desktop toolkit (<b>tk:</b>), if available (Xfce/KDE/Trinity/Gnome etc).</p> <p>- Adds, if run in X, window manager (<b>wm:</b>), if available. Not all window managers are supported. File issue to request a missing one. Some desktops support using more than one window manager, so this can be useful to see what window manager is actually running. If none found, shows nothing. Uses a less accurate fallback tool <b>wmctrl</b> if <b>ps</b> tests fail to find data.</p> <p>- Adds display/login manager (<b>dm:</b>/<b>lm:</b>), if present. If none, shows N/A. Supports most known display/login managers, including elogind, entrance, gdm, gdm3, greetd, kdm, lemurs, lightdm, lxdm, ly, mdm, mlogind, nodm, sddm, seatd, slim, slimski, tint, wdm, xdm, and several others, added as discovered.</p>  </dd> 
<dt><b>-xx --slots</b></dt> 
<dd>- Adds slot length. <p>- Adds slot voltage, if available.</p>  </dd> 
<dt><b>-xx -w</b></dt> 
<dd>- Adds wind chill, heat index, and dew point, if available. <p>- Adds cloud cover, rain, snow, or precipitation (amount in previous hour to observation time), if available.</p>  </dd> 
<dt><b>-xxx -A</b></dt> 
<dd>- Adds, if present, serial number. <p>- Adds, if present, PCI/USB class ID.</p>  </dd> 
<dt><b>-xxx -B</b></dt> 
<dd>- Adds battery temperature (uncommon). <p>- Adds battery build date (uncommon).</p> <p>- Adds battery chemistry (e.g. <b>Li-ion</b>)).</p> <p>- Adds location (only available from <b>dmidecode</b> derived output.</p> <p>- Adds battery charging type (uncommon).</p> <p>- Adds attached device <b>rechargeable: [yes|no]</b> information.</p>  </dd> 
<dt><b>-xxx -C</b></dt> 
<dd>- Adds CPU voltage and external clock speed (this is the motherboard speed). Requires doas/sudo/root and <b>dmidecode</b>. <p>- Adds, if smt (Simultaneous MultiThreading) data is available, after <b>type:</b> data <b>smt: [status]</b>. <br/> <b>smt: [status]</b> <br/> <b>MT</b> in <b>type:</b> will show if smt is enabled in general. 3 values are possible: [<b>enabled|disabled|&lt;unsupported&gt;</b>]. <b>&lt;unsupported&gt;</b> means the CPU does not support SMT.</p>  </dd> 
<dt><b>-xxx -D</b></dt> 
<dd>- Adds HDD/SSD drive firmware revision number (if available). <p>- Adds drive partition scheme (in most cases), e.g. <b>scheme: GPT</b>. Currently not able to detect all schemes, but handles the most common, e.g. <b>GPT</b> or <b>MBR</b>.</p> <p>- Adds drive tech (<b>HDD</b>/<b>SSD</b>), rotation speed (in some but not all cases), e.g. <b>tech: HDD rpm: 7200</b>, or <b>tech: SSD</b> if positive SSD identification was made. If no HDD, rotation, or positive SSD ID found, shows <b>tech: N/A</b>. Not all HDD spinning disks report their speed, so even if they are spinning, no rpm data will show.</p>  </dd> 
<dt><b>-xxx -E (<b>--bluetooth</b>)</b></dt> 
<dd>- Adds, if present, PCI/USB class ID. <p>- Adds, if present, bluetooth device class ID.</p> <p>- Adds (<b>hciconfig </b>only) HCI version, revision.</p>  </dd> 
<dt><b>-xxx -G</b></dt> 
<dd>- Adds, if present, Device PCI/USB class ID. <p>- Adds to Device <b>serial:</b> number (if found).</p> <p>- <b>Xorg:</b> Adds to <b>Screen:</b> <b>s-size:</b> and <b>s-diag:</b>. (Screen size data requires <b>xdpyinfo</b>). This is the X.org Screen dimensions, NOT the Monitor size!</p> <p>- Expands monitor <b>res:</b> to current <b>mode:</b>, <b>hz:</b>, <b>scale:</b>, and if scale != 1, scaled <b>to:</b> resolution.</p> <p>- Adds to Monitors (if detected) size (<b>size: 277x156mm (10.9x6.1&quot;)</b>). Note that this is the real physical monitor size, not the Xorg Screen/Wayland Display size, which can be quite different (1 Xorg Screen / Wayland Display can for instance contain two or more monitors).</p> <p>- Adds to Monitors <b>modes: min: max:</b> (if detected). These are the smallest and largest monitor modes found, using an inexact method, so might not always be right.</p> <p>- Adds to Monitors <b>serial:</b> number (if detected).</p> <p>- For EGL, shows hardware based driver(s) (<b>hw:</b>), with the related hardware, like AMD or Intel.</p> <p>- For Vulkan, adds layer count, per device driver hardware vendor (not displayed if device name is present with <b>-a</b>).</p>  </dd> 
<dt><b>-xxx -I</b></dt> 
<dd>- For <b>Power:</b> adds supported system power <b>states:</b>, active <b>suspend:</b> type, active <b>hibernate:</b> type. See <i>https://www.kernel.org/doc/html/v4.15/admin-guide/pm/sleep-states.html</i> for full explanation of states and actions. <p>- For <b>Shell:</b> adds <b>(su|sudo|login)</b> to shell name if present.</p> <p>- For <b>Shell:</b> adds <b>default:</b> shell if different from running shell, and default shell <b>v:</b>, if available.</p> <p>- For <b>running-in:</b> adds <b>(SSH)</b> to parent, if present. SSH detection uses the <b>whoami</b> test.</p>  </dd> 
<dt><b>-xxx -J (<b>--usb</b>)</b></dt> 
<dd>- Adds, if present, serial number for non hub devices. <p>- Adds <b>interfaces:</b> for non hub devices.</p> <p>- Adds, if present, USB class ID.</p> <p>- Adds, if non 0, max power in mA.</p>  </dd> 
<dt><b>-xxx -m, <b>--memory-modules</b></b></dt> 
<dd>- Adds memory bus width: primary bus width, and if present, total width. e.g. <p><b>width (bits): data: 64 total: 72</b></p> <p>Note that total / data widths are mixed up sometimes in dmidecode output, so inxi will take the larger value as the total if present. <b>Data</b> width usually corresponds to the CPU bits. <b>Total</b> can reflect EEC or Dual Channel widths. If no total width data is found, shows:</p> <p><b>width: N/A</b></p> <p>- Adds device type detail, e.g. <b>type: DDR3 detail: Synchronous</b>.</p> <p>- Adds device serial number.</p> <p>- Adds memory module current, max, and min voltages, if they are available and different from each other. If they are the identical, displays same as <b>-xxm</b> voltage report. Use <b>-ma</b> to always see them.</p>  </dd> 
<dt><b>-xxx -M</b></dt> 
<dd>- Adds, if present, board/chassis UUID, This is also activated by <b>--uuid</b>.  </dd> 
<dt><b>-xxx -N</b></dt> 
<dd>- Adds, if present, serial number. <p>- Adds, if present, PCI/USB class ID.</p>  </dd> 
<dt><b>-xxx -R</b></dt> 
<dd>- md-raid: Adds system mdraid support types (kernel support, read ahead, RAID events) <p>- zfs-raid: Adds portion allocated (used) by RAID array/device.</p> <p>- Hardware RAID: Adds rev, ports, and (if available and/or relevant) <b>vendor:</b> item, which shows specific vendor [product] information.</p>  </dd> 
<dt><b>-xxx -S</b></dt> 
<dd>- Adds current kernel clock source, if available (Linux only). <p>- Adds (if present), window manager (<b>wm</b>) version number.</p> <p>- Adds, if in X, or with <b>--display</b>, bar/dock/menu/panel/tray components (<b>with:</b>). If none found, shows nothing. Examples: cairo-dock, docky, gnome-panel, lxpanel, tint2, trayer, lxqt-panel, xfce4-panel and many others.</p> <p>- Adds (if present) <b>tools:</b> item for all detected running screensavers, screen lockers. Note that not all screen lockers run as daemons/services, some are just programs called by other tools or actions.</p> <p>- Adds (if available, and in display), virtual terminal (<b>vt</b>) number. These are the same as <b>ctrl+alt+F[x]</b> numbers usually. Some systems have this, some don't, it varies.</p> <p>- Adds (if present), display/login manager (<b>dm</b>) version number.</p>  </dd> 
<dt><b>-xxx -w </b></dt> 
<dd>- Adds location (city state country), observation altitude (if available), weather observation time (if available), sunset/sunrise (if available).  </dd>
</dl> <h2>ADMIN EXTRA DATA OPTIONS</h2>
<p>These options are triggered with <b>--admin</b> or <b>-a</b>. Admin options are advanced report options, and are more technical, and mostly of interest to system administrators or other machine admins.</p>
<p>The <b>--admin</b> option sets <b>-xxx</b>, and only has to be used once. It will trigger the following features:</p>

<dl> 
<dt><b>-a -A</b></dt> 
<dd>- Adds, if present, possible <b>alternate:</b> kernel modules capable of driving each <b>Device-x</b> (not including the current <b>driver:</b>). If no non-driver modules found, shows nothing. NOTE: just because it lists a module does NOT mean it is available in the system, it's just something the kernel knows could possibly be used instead. <p>- Adds PCIe generation, and, if different than running PCIe generation, speed or lanes, <b>link-max: gen: speed: lanes:</b> (only items different from primary shown).</p> <p>- Adds list of detected audio server tools (<b>tools: [tools]</b>) to API/Server lines, like alsamixer, jack_control, pactl, pavuctl, pw-cli, sndioctl, etc.</p> <p>- Adds for USB devices USB mode (Linux only).</p>  </dd> 
<dt><b>-a -C</b></dt> 
<dd>- Adds CPU generation, process node, and built years, if detected. For Intel, only will show if Core generation, otherwise the arch value is enough. For AMD, only shows Zen generation. <p>- Adds microarchitecture <b>level:</b> (v1,v2,v3,v4) (64 bit Intel/AMD CPUs only). This information is used for setting compile time optimization switches in for example GCC. These levels were introduced in 2020.</p> <p>Because this a CPU flag based test, and these levels when &gt; 2 are not always 100% based on exposed CPU flags (eg OSXSAVE), for &gt; v2, adds <b>note: check</b>.</p> <p>- Adds CPU family, model-id, and stepping (replaces <b>rev</b> of <b>-Cx</b>). Format is <b>hexadecimal (decimal)</b> if greater than 9, otherwise <b>hexadecimal</b>.</p> <p>- Adds CPU microcode. Format is <b>hexadecimal</b>.</p> <p>- Adds socket type (for motherboard CPU socket, if available). If results doubtful will list two socket types and <b>note: check</b>. Requires doas/sudo/root and <b>dmidecode</b>. The item in parentheses may simply be a different syntax for the same socket, but in general, check this before trusting it.</p> <p>Sample: <b>socket: 775 (478) note: check</b> <br/> Sample: <b>socket: AM4</b></p> <p>- Adds DMI CPU base and boost/turbo speeds. Requires doas/sudo/root and <b>dmidecode</b>. In some cases, like with overclocking or 'turbo' or 'boost' modes, voltage and external clock speeds may be increased, or short term limits raised on max CPU speeds. These are often not reflected in /sys based CPU <b>min/max:</b> speed results, but often are using this source.</p> <p>Samples: <br/> CPU not overclocked, with boost, like Ryzen:</p> <pre><b>Speed (MHz): </b>
<b>  avg: 2861 </b>
<b>  high: 3250 </b>
<b>  min/max: 1550/3400 </b>
<b>  boost: enabled</b>
<b>  base/boost: 3400/3900</b> </pre> Overclocked 2900 MHz CPU, with no boost available: <pre><b>Speed (MHz): </b>
<b>  avg: 2345 </b>
<b>  high: 2900 </b>
<b>  min/max: 800/2900</b>
<b>  base/boost: 3350/3000</b></pre> Overclocked 3000 MHz CPU, with boosted max speed: <pre><b>Speed (MHz): </b>
<b>  avg: 3260</b>
<b>  high: 4190</b>
<b>  min/max: 1200/3001</b>
<b>  base/boost: 3000/4000</b></pre> <p>Note that these numbers can be confusing, but basically, the <b>base</b> number is the actual normal top speed the CPU runs at without boost mode, and the <b>boost</b> number is the max speed the CPU reports itself able to run at. The actual max speed may be higher than either value, or lower. The <b>boost</b> number appears to be hard-coded into the CPU DMI data, and does not seem to reflect actual max speeds that overclocking or other combinations of speed boosters can enable, as you can see from the example where the CPU is running at a speed faster than the min/max or base/boost values.</p> <p>Note that the normal <b>min/max:</b> speeds do NOT show actual overclocked OR boost/turbo mode speeds, and appear to be hard-coded values, not dynamic real values. The <b>base/boost:</b> values are sometimes real, and sometimes not. <b>base</b> appears in general to be real.</p> <p>- Adds frequency <b>scaling: governor:.. driver:..</b> if found/available. Also adds scaling min/max speeds if different from standard CPU min/max spees (not common).</p> <p>- Adds description of cache topology per cpu. Linux only.</p> <p>- Creates new <b>Topology:</b> line after the <b>Info:</b> line. Moves cache data to this line from <b>Info:</b> line.</p> <p>Topology line contains, if available and/or relevant: physical CPU count (<b>cpus:</b>); per physical CPU <b>dies:</b>, <b>clusters:</b>, <b>cores:</b>; threads per core, if &gt; 1 (<b>tpc:</b>); how many <b>threads:</b> (if more threads than cores); smt status (if no smt status found, shows <b>N/A</b>).</p> <p>Not all CPUs have or report dies or clusters. Some may have dies but no clusters, some clusters but no dies, some dies and clusters, and some neither dies nor clusters. This is a function of how the CPU topology reports itself to the kernel. Note that core counts are per physical CPU, not per die or cluster. Clusters are per die, and in cases of &gt; 1 dies, will show as: <b>clusters:</b> <b>2x4</b>.</p> <p>If complex CPU type, like Alder lake, <b>cores:</b> will have a more granular breakdown of how many mt (multi-threaded) and how many st (single-threaded) cores there are in the physical cpu (<b>mt-cores:</b>, <b>st-cores:</b>); For complex CPU types like ARM SoC devices with 2 CPU types, with different core counts and/or <b>min/max:</b>) frequencies, <b>variant:</b> per type found, with relevant differences shown, like <b>cores:</b>, <b>min/max:</b>, etc.</p>    <pre><b>CPU:</b>
<b>  Info:</b>
<b>    model: AMD EPYC 7281</b>
<b>    bits: 64</b>
<b>    type: MT MCP MCM SMP</b>
<b>    arch: Zen</b>
<b>      gen: 1</b>
<b>    level: v3</b>
<b>      note: check</b>
<b>    process: GF 14nm</b>
<b>    built: 2017-19</b>
<b>    family:0x17 (23)</b>
<b>    model-id:1</b>
<b>    stepping: 2</b>
<b>    microcode: 0x8001250</b>
<b>  Topology:</b>
<b>    cpus: 2</b>
<b>      dies: 4</b>
<b>      cores: 16</b>
<b>      threads: 32</b>
<b>        tpc: 2</b>
<b>   cache:</b>
<b>     L1: 2x 1.5 MiB (3 MiB)</b>
<b>       desc: d-16x32 KiB; i-16x64 KiB</b>
<b>     L2: 2x 8 MiB (16 MiB)</b>
<b>       desc: 16x512 KiB</b>
<b>     L3: 2x 32 MiB (64 MiB)</b>
<b>       desc: 8x4 MiB</b>
<b>  Speed (MHz):</b>
<b>    avg: 1195</b>
<b>    high: 1197</b>
<b>    min/max: 1200/2100</b>
<b>    boost: enabled</b>
<b>    scaling:</b>
<b>      driver: acpi-cpufreq</b>
<b>      governor: ondemand</b>
<b>    cores:</b>
<b>      1: 1195</b>
<b>      2: 1196</b>
<b>      ....</b>
<b>    bogomips: 267823</b></pre> <p>Or this Raptor Lake with 1 die, 4 clusters, and efficiency and perforance cores:</p>  <pre><b>CPU:</b>
<b>  Info:</b>
<b>    model: 13th Gen Intel Core i5-1345U</b>
<b>    bits: 64</b>
<b>    type: MST AMCP</b>
<b>    arch: Raptor Lake</b>
<b>    level: v3</b>
<b>      note: check</b>
<b>    built: 2022+</b>
<b>    process: Intel 7 (10nm)</b>
<b>    family: 6</b>
<b>    model-id: 0xBA (186)</b>
<b>    stepping: 3</b>
<b>    microcode: 0x411C</b>
<b>  Topology:</b>
<b>    cpus: 1</b>
<b>      dies: 1</b>
<b>      clusters: 4</b>
<b>      cores: 10</b>
<b>      threads: 12</b>
<b>        mt: 2</b>
<b>          tpc: 2</b>
<b>        st: 8</b>
<b>    smt: enabled</b>
<b>    cache:</b>
<b>      L1: 928 KiB</b>
<b>        desc: d-8x32 KiB, 2x48 KiB; i-2x32 KiB, 8x64 KiB</b>
<b>      L2: 6.5 MiB</b>
<b>        desc: 2x1.2 MiB, 2x2 MiB</b>
<b>      L3: 12 MiB</b>
<b>        desc: 1x12 MiB</b>
<b>  Speed (MHz):</b>
<b>    avg: 1535</b>
<b>    high: 2820</b>
<b>    min/max: 400/4700:3500</b>
<b>    scaling:</b>
<b>      driver: intel_pstate</b>
<b>      governor: powersave</b>
<b>    cores:</b>
<b>      1: 0</b>
<b>      2: 400</b>
<b>      3: 429</b>
<b>      4: 926</b>
<b>      5: 1244</b>
<b>      6: 1139</b>
<b>      7: 2680</b>
<b>      8: 1021</b>
<b>      9: 2582</b>
<b>      10: 2744</b>
<b>      11: 2820</b>
<b>      12: 2445</b>
<b>    bogomips: 59904</b>
<b>  Flags: avx avx2 ht lm nx pae sse sse2 sse3 sse4_1 sse4_2 ssse3 vmx</b></pre> <p>- Adds CPU Vulnerabilities (bugs) as known by your current kernel. Lists by <b>Type: ... (status|mitigation): ....</b> for systems that support this feature (Linux kernel 4.14 or newer, or patched older kernels).</p>  </dd> 
<dt><b>-a -d,<b>-a -D</b></b></dt> 
<dd>- Adds logical and physical block size in bytes. <p>Using <b>smartctl</b> (requires doas/sudo/root privileges).</p> <p>- Adds device model family, like <b>Caviar Black</b>, if available.</p> <p>- Adds SATA type (eg 1.0, 2.6, 3.0) if a SATA device.</p> <p>- Adds device kernel major:minor number (Linux only).</p> <p>- Adds SMART report line: status, enabled/disabled, health, powered on, cycles, and some error cases if out of range values. Note that for Pre-fail items, it will show the VALUE and THRESHOLD numbers. It will also fall back for unknown attributes that are or have been failing and print out the Attribute name, value, threshold, and failing message. This way even for unhandled Attribute names, you should get a solid report for full failure cases. Other cases may show if inxi believes that the item may be approaching failure. This is a guess so make sure to check the drive and smartctl full output to verify before taking any further action.</p> <p>- Adds, for USB or other external drives, actual model name/serial if available, and different from enclosure model/serial, and corrects block sizes if necessary.</p> <p>- Adds for USB drives USB mode (Linux only).</p> <p>- Adds in drive temperature for some drives as well, and other useful data.</p>  </dd> 
<dt><b>-a -E (<b>--bluetooth</b>)</b></dt> 
<dd>- Adds (<b>hciconfig</b> only) extra line to <b>Report:</b>, <b>Info:</b>. Includes, if available, ACL MTU, SCO MTU, Link policy, Link mode, and Service Classes. <p>- Adds PCIe generation, and, if different than running PCIe generation, speed or lanes, <b>link-max: gen: speed: lanes:</b> (only items different from primary shown. Bluetooth PCIe rare).</p> <p>- Adds for USB devices USB mode (Linux only).</p> <p>- Adds, if present, bluetooth <b>status:</b> discoverable, active discoverable, and pairing items.</p>  </dd> 
<dt><b>-a -G</b></dt> 
<dd>- Adds, if present, possible <b>alternate:</b> kernel modules capable of driving each <b>Device-x</b> (not including the current <b>loaded:</b>). If no non-driver modules found, shows nothing. NOTE: just because it lists a module does NOT mean it is available in the system, it's just something the kernel knows could possibly be used instead. <p>- Adds (AMD/Intel/Nvidia, if available) <b>process: [node] built: [years]</b> to <b>arch:</b> item.</p> <p>- Adds (if Linux and Nvidia device) non-free support information (if available). This can be useful for forum support people to determine if the card supports current active legacy Nvidia driver branches, or if the card nonfree driver is EOL or active. Note that if card is current, shows basic series and status.</p> <p>Includes extended non free Nvidia legacy informatin (Linux and Nvidia only), and <b>arch:</b> reports (AMD/Intel/Nvidia). Useful to help diagnose driver support issues, shows extra data that can help diagnose/debug. Adds <b>code:</b> item if found and not the same as <b>arch:</b>.</p> <p>- Adds for USB devices USB mode (Linux only).</p>  <pre><b>inxi -Gaz</b>
<b>Graphics:</b>
<b>  Device-1: NVIDIA NV34 [GeForce FX 5200] driver: nouveau v: kernel</b>
<b>    non-free: 173.14.xx status: legacy (EOL) last: kernel: 3.12 xorg: 1.15</b>
<b>    release: 173.14.39 arch: Rankine code: NV3x process: 130-150nm </b>
<b>    built: 2003-05 ports: active: VGA-1 empty: DVI-I-1,TV-1 </b>
<b>    bus-ID: 01:00.0 chip-ID: 10de:0322 class-ID: 0300</b>
<b>  Display: x11 server: X.Org v: 21.1.3 driver: X: loaded: nouveau</b>
<b>    unloaded: fbdev,modesetting,vesa alternate: nv,nvidia gpu: nouveau</b>
<b>    display-ID: :0 screens: 1</b></pre> <p>With <b>-y1</b>:</p>  <pre><b>inxi -Gaz -y1</b>
<b>Graphics:</b>
<b>  Device-1: NVIDIA NV34 [GeForce FX 5200]</b>
<b>    driver: nouveau</b>
<b>      v: kernel</b>
<b>      non-free:</b>
<b>        series: 173.14.xx</b>
<b>        status: legacy (EOL)</b>
<b>        last:</b>
<b>          kernel: 3.12</b>
<b>          xorg: 1.15</b>
<b>          release: 173.14.39</b>
<b>    arch: Rankine</b>
<b>      code: NV3x</b>
<b>      process: 130-150nm</b>
<b>      built: 2003-05</b>
<b>    ports:</b>
<b>      active: VGA-1</b>
<b>      empty: DVI-I-1,TV-1</b>
<b>    bus-ID: 01:00.0</b>
<b>    chip-ID: 10de:0322</b>
<b>    class-ID: 0300</b></pre> <p>- Adds PCIe generation, and, if different than running PCIe generation, speed or lanes, <b>link-max: gen: speed: lanes:</b> (only items different from primary shown).</p> <p>- Adds to Monitors <b>built:</b>, <b>gamma:</b>, <b>ratio:</b> (if found).</p> <p>- Adds to OpenGL device memory and unified status, if present.</p> <p>- Adds to Vulkan full device report, with full device names, ids, drivers, driver versions, surfaces.</p> <p>- Adds <b>Info: Tools:</b> item. Tools are arranged into the following categories: <b>api:</b> (for EGL, OpenGL, Vulkan etc.), <b>de:</b> (specific to a desktop environment), <b>gpu</b> (GPU monitoring and tweaking), <b>wl:</b> (Wayland specific), <b>x11</b> (x11 specific).</p> <p>X.org sample (with both <b>xdpyinfo</b> and <b>xrandr</b> data available), one scaled monitor:</p> <pre><b>inxi -aGz</b>
<b>Graphics:</b>
<b>  Device-1: Advanced Micro Devices [AMD/ATI] Cedar [Radeon HD</b>
<b>    5000/6000/7350/8350 Series] vendor: XFX Pine driver: radeon</b>
<b>    v: kernel alternate: amdgpu arch: TeraScale-2 code: Evergreen</b>
<b>    process: TSMC 32-40nm built: 2009-15 pcie: gen: 1 speed: 2.5 GT/s</b>
<b>    lanes: 16 link-max: gen: 2 speed: 5 GT/s ports:</b>
<b>    active: DVI-I-1,VGA-1 empty: HDMI-A-1 bus-ID: 0b:00.0</b>
<b>    chip-ID: 1002:68f9 class-ID: 0300 temp: 52.0 C</b>
<b>  Display: x11 server: X.Org v: 21.1.14 with: Xwayland v: 24.1.3</b>
<b>    compositor: xfwm4 v: 4.18.0 driver: X: loaded: modesetting</b>
<b>    dri: r600 gpu: radeon display-ID: :0.0 screens: 1</b>
<b>  Screen-1: 0 s-res: 2432x1024 s-dpi: 96</b>
<b>    s-size: 641x270mm (25.24x10.63&quot;) s-diag: 696mm (27.38&quot;)</b>
<b>  Monitor-1: DVI-I-1 pos: primary,left model: Samsung SyncMaster</b>
<b>    serial: &lt;filter&gt; built: 2004 res: mode: 1280x1024 hz: 60</b>
<b>    scale: 100% (1) gamma: 1.2 size: 338x270mm (13.31x10.63&quot;)</b>
<b>    diag: 433mm (17&quot;) ratio: 5:4 modes: max: 1280x1024 min: 720x400</b>
<b>  Monitor-2: VGA-1 pos: right model: Dell 1908FP serial: &lt;filter&gt;</b>
<b>    built: 2008 res: mode: 1280x1024 hz: 60 scale: 111% (0.9)</b>
<b>    to: 1152x922 dpi: 86 gamma: 1.4 size: 376x301mm (14.8x11.85&quot;)</b>
<b>    diag: 482mm (19&quot;) ratio: 5:4 modes: max: 1280x1024 min: 720x400</b>
<b>  API: EGL v: 1.5 hw: drv: amd r600 platforms: device: 0 drv: r600</b>
<b>    device: 1 drv: swrast gbm: drv: kms_swrast surfaceless: drv: r600</b>
<b>    x11: drv: r600 inactive: wayland</b>
<b>  API: OpenGL v: 4.5 vendor: mesa v: 24.2.4-1 glx-v: 1.4</b>
<b>    direct-render: yes renderer: AMD CEDAR (DRM 2.50.0 /</b>
<b>    6.11.5-1-liquorix-amd64 LLVM 19.1.1) device-ID: 1002:68f9</b>
<b>    memory: 1000 MiB unified: no</b>
<b>  API: Vulkan v: 1.3.296 layers: 3 device: 0 type: cpu</b>
<b>    name: llvmpipe (LLVM 19.1.1 256 bits) driver: N/A</b>
<b>    device-ID: 10005:0000 surfaces: xcb,xlib</b>
<b>  Info: Tools: api: clinfo, eglinfo, glxinfo, vulkaninfo</b>
<b>    de: xfce4-display-settings gpu: radeontop x11: xdriinfo, xdpyinfo,</b>
<b>    xprop, xrandr</b></pre> <p>Wayland sample, with Sway/swaymsg, scaled monitor:</p> <pre><b></b>
<b>inxi -aGz</b>
<b>Graphics:</b>
<b>  Device-1: Intel 2nd Generation Core Processor Family Integrated</b>
<b>    Graphics vendor: Lenovo driver: i915 v: kernel arch: Gen-6</b>
<b>    code: Sandybridge process: Intel 32nm built: 2011 ports:</b>
<b>    active: LVDS-1 empty: DP-1, DP-2, DP-3, HDMI-A-1, HDMI-A-2,</b>
<b>    HDMI-A-3, VGA-1 bus-ID: 00:02.0 chip-ID: 8086:0116 class-ID: 0300</b>
<b>  Device-2: Chicony integrated camera driver: uvcvideo type: USB</b>
<b>    rev: 2.0 speed: 480 Mb/s lanes: 1 mode: 2.0 bus-ID: 1-1.6:4</b>
<b>    chip-ID: 04f2:b221 class-ID: 0e02</b>
<b>  Display: wayland server: X.org v: 1.21.1.13 compositor: Sway</b>
<b>    v: 1.9 driver: X: loaded: modesetting unloaded: fbdev,vesa</b>
<b>    dri: crocus gpu: i915 display-ID: 1</b>
<b>  Monitor-1: LVDS-1 model: AU Optronics 0x313c built: 2010 res:</b>
<b>    mode: 1366x768 hz: 60 scale: 110% (1.1) to: 1241x698 dpi: 112</b>
<b>    gamma: 1.2 size: 309x173mm (12.17x6.81&quot;) diag: 354mm (13.9&quot;) </b>
<b>    ratio: 16:9 modes: 1366x768</b>
<b>  API: EGL v: 1.5 hw: drv: intel crocus platforms: device: 0</b>
<b>    drv: crocus device: 1 drv: swrast gbm: drv: crocus surfaceless:</b>
<b>    drv: crocus wayland: drv: crocus inactive: x11</b>
<b>  API: OpenGL v: 4.5 compat-v: 3.3 vendor: mesa v: 24.2.4-1</b>
<b>    note: incomplete (EGL sourced) renderer: Mesa Intel HD Graphics</b>
<b>    3000 (SNB GT2), llvmpipe (LLVM 19.1.1 256 bits)</b>
<b>  API: Vulkan v: 1.3.290 layers: 3 device: 0 type: cpu</b>
<b>    name: llvmpipe (LLVM 19.1.1 256 bits) driver: N/A</b>
<b>    device-ID: 10005:0000 surfaces: wayland</b>
<b>  Info: Tools: api: eglinfo, glxinfo, vulkaninfo</b>
<b>    de: xfce4-display-settings wl: swaymsg, wayland-info, wlr-randr</b>
<b>    x11: xdriinfo, xdpyinfo, xprop, xrandr</b></pre>  </dd> 
<dt><b>-a -I</b></dt> 
<dd>- Adds to <b>Power:</b> other hibernate and suspend available (<b>avail:</b>) states, hibernate suspend <b>image:</b> size, and if any suspend failures (<b>fails:</b>), how many. <p>- Adds power daemons/services (<b>services:</b>) running. Note not all services are daemons.</p> <p>- Adds to Packages number of lib packages detected per package manager. Also adds detected package managers with 0 packages listed. Adds package manager tools (supported: rpm, dpkg, pkgtool) Moves to <b>Repos</b> if <b>-ra</b>.</p> <p>- Adds service control tool, tested for in the following order: <b>systemctl</b> <b>rc-service rcctl service sv /etc/rc.d /etc/init.d</b>. Can be useful to know which you need when using an unfamiliar machine.</p>  <pre><b>inxi -aI</b>
<b>Info:</b>
<b>  Memory: total: N/A available: 31.27 GiB used: 14.9 GiB (47.7%)</b>
<b>  Processes: 651 Power: uptime: 8d 21h 32m states: freeze,mem,disk</b>
<b>    suspend: deep avail: s2idle wakeups: 14 fails: 3 hibernate: platform</b>
<b>    avail: shutdown,reboot,suspend,test_resume image: 12.49 GiB</b>
<b>    services: upowerd,xfce4-power-manager Init: systemd v: 255</b>
<b>    target: graphical (5) default: graphical tool: systemctl</b>
<b>  Packages: pm: dpkg pkgs: 3960 libs: 2184 tools: apt,apt-get,aptitude</b>
<b>    pm: rpm pkgs: 0 Compilers: gcc: 13.2.0 alt: 5/6/8/9/10/11/12 Shell: Bash</b>
<b>    v: 5.2.21 running-in: xfce4-terminal pinxi: 3.3.32</b></pre>  </dd> 
<dt><b>-a -j (<b>--swap</b>), <b>-a -P</b> [swap], <b>-a -P</b> [swap]</b></dt> 
<dd>- Adds swappiness and vfs cache pressure, and a message to indicate if the value is the default value or not (Linux only, and only if available). If not the default value, shows default value as well, e.g. <p>For <b>-P</b> per swap physical partition:</p> <p><b>swappiness: 60 (default) cache-pressure: 90 (default 100)</b></p> <p>For <b>-j</b> row 1 report:</p> <p><b>Kernel: swappiness: 60 (default) cache-pressure: 90 (default 100)</b></p> <p>- Adds zswap data for row 1 report:</p> <p><b>zswap: [yes/no] compressor: [type] max-pool: xx%</b></p> <p>- Adds for zram swap type: active compression type, available compression types, and max compression streams.</p> <p>- Adds device kernel major:minor number (Linux only).</p>  </dd> 
<dt><b>-a -J (<b>--usb)</b></b></dt> 
<dd>- Adds, if available, USB speed in IEC units <b>MiB/s</b> or <b>GiB/s</b> (may be incorrect on BSDs due to non reliable data source). These are base 2 Bytes per second. <p>- Adds USB mode (Linux only), which is the technical terms the USB group uses to describe USB revisions. In cases where speed and rev are an unknown combination, (and probably at least one is wrong) shows message.</p> <p>There are no granular data sources in BSDs for accurate revision/lane/speed information, so mode cannot be determined.</p> <p>Sample:</p> <pre><b></b>
<b>Hub-1: 1-0:1 info: hi-speed hub with single TT ports: 14 rev: 2.0 </b>
<b>  speed: 480 Mb/s (57.2 MiB/s) lanes: 1 mode: 2.0 chip-ID: 1d6b:0002</b>
<b>  class-ID: 0900</b>
<b>Device-1: 1-4:2 info: Wacom ET-0405A [Graphire2 (4x5)] type: mouse</b>
<b>  driver: usbhid,wacom interfaces: 1 rev: 1.1 speed: 1.5 Mb/s (183 KiB/s) </b>
<b>  lanes: 1 mode: 1.0 power: 40mA chip-ID: 056a:0011 class-ID: 0301</b>
<b>Hub-2: 2-0:1 info: Super-speed hub ports: 8 rev: 3.1 </b>
<b>  speed: 10 Gb/s (1.16 GiB/s) lanes: 1 mode: 3.2 gen-2x1 chip-ID: 1d6b:0003 </b>
<b>  class-ID: 0900</b>
<b>Device-1: 2-8:5 info: SanDisk Ultra type: mass storage driver: usb-storage</b>
<b>  interfaces: 1 rev: 3.0 speed: 5 Gb/s (596.0 MiB/s) lanes: 1 mode: 3.2 gen-1x1 </b>
<b>  power: 896mA chip-ID: 0781:5581 class-ID: 0806</b>
<b>  serial: &lt;filter&gt;</b></pre>  </dd> 
<dt><b>-a -L (<b>--logical)</b></b></dt> 
<dd>- Expands Component report, shows size / maj-min of components and devices, and mapped name for logical components. Puts each component/device on its own line. <p>- Adds maj-min to LV and other devices.</p>  </dd> 
<dt><b>-a -m</b></dt> 
<dd>- Expands volts to include curr/min/max values even if they are all identical. <p>- Adds RAM module firmware version, if detected. Not common.</p>  </dd> 
<dt><b>-a -n, <b>-a -N</b>, <b>-a -i</b></b></dt> 
<dd>- Adds, if present, possible <b>alternate:</b> kernel modules capable of driving each <b>Device-x</b> (not including the current <b>driver:</b>). If no non-driver modules found, shows nothing. NOTE: just because it lists a module does NOT mean it is available in the system, it's just something the kernel knows could possibly be used instead. <p>- Adds PCIe generation, and, if different than running PCIe generation, speed or lanes, <b>link-max: gen: speed: lanes:</b> (only items different from primary shown).</p> <p>- Adds for USB devices USB mode (Linux only).</p> <p>- Adds <b>Info:</b> line (<b>-n</b>, <b>-i</b> only), with running network type <b>services:</b>. Note not all services are daemons. For example, <b>NetworkManager</b> can be started with <b>--no-daemon</b> flag.</p>  </dd> 
<dt><b>-a -o</b></dt> 
<dd>- Adds device kernel major:minor number (Linux only).  </dd> 
<dt><b>-a -p,<b>-a -P</b></b></dt> 
<dd>- Adds raw partition size, including file system overhead, partition table, e.g. <p><b>raw-size: 60.00 GiB</b>.</p> <p>- Adds percent of raw size available to <b>size:</b> item, e.g.</p> <p><b>size: 58.81 GiB (98.01%)</b>.</p> <p>Note that <b>used: 16.44 GiB (34.3%)</b> percent refers to the available size, not the raw size.</p> <p>- Adds partition filesystem block size if found (requires root and blockdev).</p> <p>- Adds device kernel major:minor number (Linux only).</p>  </dd> 
<dt><b>-a -r</b></dt> 
<dd>- Adds to <b>Packages:</b> report. See <b>-Ia</b>  </dd> 
<dt><b>-a -R</b></dt> 
<dd>- Adds device kernel major:minor number (mdraid, Linux only). <p>- Adds, if available, component size, major:minor number (Linux only). Turns Component report to 1 component per line.</p>  </dd> 
<dt><b>-a -S</b></dt> 
<dd>- Adds alternate kernel clock sources, if available (Linux only). <p>- Adds kernel boot parameters to <b>Kernel</b> section (if detected). Support varies by OS type.</p> <p>- Adds advanced desktop (<b>info:</b>) item, and version. Currently supports KDE Frameworks and version.</p> <p>- Adds other available (<b>avail:</b>) screensavers/lockers in <b>tools:</b> section. These are ones installed, but not necessarily active or running.</p>  </dd> 
<dt><b>-a --slots</b></dt> 
<dd>- Adds PCI children of the main slot bus ID, and their types and class IDs, recursively. Linux only, and only if detected. Sample:  <pre><b>Slot: 0</b>
<b>  type: PCIe</b>
<b>  lanes: 16</b>
<b>  status: in use</b>
<b>  length: long</b>
<b>  volts: 3.3</b>
<b>  bus-ID: 00:03.1</b>
<b>    children:</b>
<b>      1: 07:00.0</b>
<b>        class-ID: 0300</b>
<b>        type: display</b>
<b>      2: 07:00.1</b>
<b>        class-ID: 0403</b>
<b>        type: audio</b></pre>  </dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt><b>--alt 40</b></dt> 
<dd>Bypass <b>Perl</b> as a downloader option. Priority is: Perl (HTTP::Tiny), Curl, Wget, Fetch, (OpenBSD only) ftp.  </dd> 
<dt><b>--alt 41</b></dt> 
<dd>Bypass <b>Curl</b> as a downloader option. Priority is: Perl (HTTP::Tiny), Curl, Wget, Fetch, (OpenBSD only) ftp.  </dd> 
<dt><b>--alt 42</b></dt> 
<dd>Bypass <b>Fetch</b> as a downloader option. Priority is: Perl (HTTP::Tiny), Curl, Wget, Fetch, (OpenBSD only) ftp.  </dd> 
<dt><b>--alt 43</b></dt> 
<dd>Bypass <b>Wget</b> as a downloader option. Priority is: Perl (HTTP::Tiny), Curl, Wget, Fetch, OpenBSD only: ftp  </dd> 
<dt><b>--alt 44</b></dt> 
<dd>Bypass <b>Curl</b>, <b>Fetch</b>, and <b>Wget</b> as downloader options. This basically forces the downloader selection to use <b>Perl 5.x</b> <b>HTTP::Tiny</b>, which is generally slower than <b>Curl</b> or <b>Wget</b> but it may help bypass issues with downloading.  </dd> 
<dt><b>--bt-tool [bluetoothctl|bt-adapter|btmgmt|hciconfig|rfkill]</b></dt> 
<dd>See <b>--force [tool name]</b>. Used to set <b>-E</b> report tool.  </dd> 
<dt><b>--dig</b></dt> 
<dd>Shortcut. See <b>--force dig</b>.  </dd> 
<dt><b>--display [:&lt;integer&gt;]</b></dt> 
<dd>Will try to get display data out of X (does not usually work as root user). Default gets display info from display <b>:0</b>. If you use the format <b>--display :1</b> then it would get it from display <b>1</b> instead, or any display you specify. <p>Note that in some cases, <b>--display</b> will cause inxi to hang endlessly when running the option in console with Intel graphics. The situation regarding other free drivers such as nouveau/ATI is currently unknown. It may be that this is a bug with the Intel graphics driver - more information is required.</p> <p>You can test this easily by running the following command out of X/display server: <b>glxinfo -display :0</b></p> <p>If it hangs, <b>--display</b> will not work.</p>  </dd> 
<dt><b>--dmidecode</b></dt> 
<dd>Shortcut. See <b>--force dmidecode</b>.  </dd> 
<dt><b>--downloader [curl|fetch|perl|wget]</b></dt> 
<dd>Force inxi to use Curl, Fetch, Perl, or Wget for downloads.  </dd> 
<dt><b>--egl</b></dt> 
<dd>Shortcut. See <b>--force egl</b>.  </dd> 
<dt><b>--force [option(s)]</b></dt> 
<dd>Various force options to allow users to override defaults. Values can be given as a comma separated list: <p><b>inxi -MJ --force dmidecode,lsusb</b></p> <p>- <b>bluetoothctl</b> - Force use of bluetoothctl in <b>-E</b>.</p> <p>- <b>bt-adapter</b> - Force use of <b>bt-adapter</b> tool in <b>-E</b>.</p> <p>- <b>btmgmt</b> - Force use of <b>btmgmt</b> tool in <b>-E</b>.</p> <p>- <b>colors</b> - Do not remove colors from piped or redirected output. Same as <b>-Y -2</b>.</p> <p>- <b>cpuinfo</b> - Force use of <b>cpuinfo</b> over sys for cpu data in <b>-C</b>.</p> <p>- <b>dig</b> - Temporary override of <b>NO_DIG</b> configuration item. Only use to test w/wo dig. Restores default behavior for WAN IP, which is use dig if present.</p> <p>- <b>dmidecode</b> - Force use of <b>dmidecode</b>. This will override <b>/sys</b> data in some lines, e.g. <b>-M</b> or <b>-B</b>.</p> <p>- <b>egl</b> - Force use of <b>EGL</b> graphics API even if internal rules block it from running due to possible hanging. This is the case sometimes with Intel 32 bit Pentium 4 era Gen2 and older GPUs, but it's not consistent.</p> <p>- <b>hciconfig</b> - Force use of <b>hciconfig</b> tool in <b>-E</b>.</p> <p>- <b>hddtemp</b> - Force use of hddtemp instead of /sys temp data for disks.</p> <p>- <b>html-wan</b> - Temporary override of <b>NO_HTML_WAN</b> configuration item. Only use to test w/wo HTML downloaders for WAN IP. Restores default behavior for WAN IP, which is use HTML downloader if present and if dig failed.</p> <p>- <b>ifconfig</b> - Force use of IF tool ifconfig for <b>-i</b>.</p> <p>- <b>ip</b> - Force use of IF ip tool for <b>-i</b> (default).</p> <p>- <b>kscreen</b> - Wayland: Force <b>-G</b> monitor data source <b>kscreen-console</b>.</p> <p>- <b>lsusb</b> - Forces the USB data generator to use <b>lsusb</b> as data source (default). Overrides <b>USB_SYS</b> in user configuration file(s).</p> <p>- <b>man</b> - Force update / install of man page with <b>-U</b> if <b>pinxi</b> or using <b>-U 3</b> dev branch. (Only active if <b>-U</b> is is not disabled by maintainers). Default is to install always for <b>inxi</b>, and not for <b>pinxi</b>.</p> <p>- <b>no-dig</b> - Overrides default use of <b>dig</b> to get WAN IP address. Allows use of normal downloader tool to get IP addresses. Only use if dig is failing, since dig is much faster and more reliable in general than other methods.</p> <p>- <b>no-doas</b> - Skips the use of doas to run certain internal features (like <b>hddtemp</b>, <b>file</b>) with doas. Not related to running inxi itself with doas/sudo or super user. Some systems will register errors which will then trigger admin emails in such cases, so if you want to disable regular user use of doas (which requires configuration to setup anyway for these options) just use this option, or <b>NO_DOAS</b> configuration item. See <b>--no-sudo</b> if you need to disable both types.</p> <p>- <b>no-egl</b> - Skip eglinfo sourced EGL graphics API in <b>-G</b>. Use if Graphics hangs or running a debugger data set which hangs due to eglinfo bug ( only found on ancient Pentium 4 w/ Gen 2 GPUs).</p> <p>- <b>no-graphics-api</b> - Skip graphics API in <b>-G</b>.</p> <p>- <b>no-html-wan</b> - Overrides use of HTML downloaders to get WAN IP address. Use either only dig, or do not get wan IP. Only use if dig is failing, and the HTML downloaders are taking too long, or are hanging or failing.</p> <p>Make permanent with <b>NO_HTML_WAN='true'</b></p> <p>- <b>no-man</b> - Disables man page install with <b>-U</b> for master and active development branches. (Only active if <b>-U</b> is is not disabled by maintainers). No man install is default for <b>pinxi</b>. Man install is default for <b>inxi</b>.</p> <p>- <b>no-opengl</b> - Skip glxinfo sourced OpenGL graphics API in <b>-G</b>.</p> <p>- <b>no-ssl</b> - Skip SSL certificate checks for all downloader actions (<b>-U</b>, <b>-w</b>, <b>-i</b>). Use if your system does not have current SSL certificate lists, or if you have problems making a connection for any reason. Works with <b>Wget</b>, <b>Curl</b>, <b>Perl HTTP::Tiny</b> and <b>Fetch</b>.</p> <p>- <b>no-sudo </b> - Skips the use of sudo to run certain internal features (like <b>hddtemp</b>, <b>file</b>) with sudo. Not related to running inxi itself with sudo or superuser. Some systems will register errors which will then trigger admin emails in such cases, so if you want to disable regular user use of sudo (which requires configuration to setup anyway for these options) just use this option, or <b>NO_SUDO</b> configuration item.</p> <p>- <b>no-vulkan</b> - Skip vulkaninfo sourced Vulkan graphics API in <b>-G</b>.</p> <p>- <b>rfkill</b> - Force use of rfkill tool in <b>-E</b>. <b>rfkill</b> does not support mac address data.</p> <p>- <b>rpm</b>, <b>pkg</b> - Override disabled rpm package counts on primarily rpm run systems due to unacceptably slow execution times for this command on some systems:</p>  <pre><b>rpm -qa --nodigest --nosignature</b></pre> <p>Even on newer rpm systems, in virtual machines, running rpm package list query takes more than 0.15 seconds (compared to 0.01 to 0.05 for dpkg, pacman, pkgtool etc) for just this single feature, which is north of 10% of total execution time for <b>inxi -bar</b>. On bare metal this can hit 1 second or more in our tests. Older systems have taken up to 30 seconds to run this command!</p> <p>For systems that support running rpm along with the primary package installer (dpkg/apt, pacman, and pkgtool/slackpkg), there are not going to be many rpms, if any, installed, so the command runs in those cases (if inxi can determine it is running in that type of system).</p> <p>- <b>sensors-sys</b> - Force use of <b>/sys/class/hwmon</b> data for sensors (excluding ipmi sensors, which are their own line if present), skip <b>lm-sensors</b>. Generally useful for testing since sys data is used if no lm-sensors data was found anyway, but if <b>lm-sensors</b> was installed, and returned no data, it's most likely if not nearly certain that <b>/sys</b> will also not return data.</p> <p>- <b>swaymsg</b> - Wayland: Force <b>-G</b> monitor data source <b>swaymsg</b>.</p> <p>- <b>udevadm</b> - Forces use of udevadm as data source (currently <b>-m</b> RAM data).</p> <p>- <b>usb-sys</b> - Forces the USB data generator to use <b>/sys</b> as data source instead of <b>lsusb</b> (Linux only).</p> <p>- <b>vmstat</b> - Forces use of vmstat for memory data.</p> <p>- <b>wayland</b> - Wayland: Force use of Wayland data sources, disables x tools glxinfo, xrandr, xdpyinfo.</p> <p>- <b>wl-info</b> - Wayland: Force <b>-G</b> monitor data source <b>wayland-info</b> or <b>weston-info</b>.</p> <p>- <b>wlr-randr</b> - Wayland: Force <b>-G</b> monitor data source <b>wlr-randr</b>.</p> <p>- <b>wmctrl</b> - Force <b>System</b> item <b>wm</b> to use <b>wmctrl</b> as data source, override default <b>ps</b> source.</p>  </dd> 
<dt><b>--hddtemp</b></dt> 
<dd>Shortcut. See <b>--force hddtemp</b>.  </dd> 
<dt><b>--html-wan</b></dt> 
<dd>Shortcut. See <b>--force --html-wan</b>.  </dd> 
<dt><b>--ifconfig</b></dt> 
<dd>Shortcut. See <b>--force ifconfig</b>.  </dd> 
<dt><b>--man</b></dt> 
<dd>Shortcut. See <b>--force man</b>.  </dd> 
<dt><b>--no-dig</b></dt> 
<dd>Shortcut. See <b>--force no-dig</b>.  </dd> 
<dt><b>--no-doas</b></dt> 
<dd>Shortcut. See <b>--force no-doas</b>.  </dd> 
<dt><b>--no-egl</b></dt> 
<dd>Shortcut. See <b>--force no-egl</b>.  </dd> 
<dt><b>--no-html-wan</b></dt> 
<dd>Shortcut. See <b>--force no-html-wan</b>.  </dd> 
<dt><b>--no-man</b></dt> 
<dd>Shortcut. See <b>--force no-man</b>.  </dd> 
<dt><b>--no-opengl</b></dt> 
<dd>Shortcut. See <b>--force no-opengl</b>.  </dd> 
<dt><b>--no-sensor-force</b></dt> 
<dd>Overrides user set <b>SENSOR_FORCE</b> configuration value. Restores default behavior.  </dd> 
<dt><b>--no-ssl</b></dt> 
<dd>Shortcut. See <b>--force no-ssl</b>.  </dd> 
<dt><b>--no-sudo</b></dt> 
<dd>Shortcut. See <b>--force no-sudo</b>.  </dd> 
<dt><b>--pm-type [package manager name]</b></dt> 
<dd>For distro package maintainers only, and only for non apt, rpm, or pacman based systems. To be used to test replacement package lists for recommends for that package manager.  </dd> 
<dt><b>--rpm, <b>--pkg</b></b></dt> 
<dd>Shortcut. See <b>--force rpm</b>.  </dd> 
<dt><b>--sensors-default</b></dt> 
<dd>Overrides configuration values <b>SENSORS_USE</b> or <b>SENSORS_EXCLUDE</b> on a one time basis.  </dd> 
<dt><b>--sensors-exclude</b></dt> 
<dd>Linux only. Similar to <b>--sensors-use</b> except removes listed sensors from sensor data. Make permanent with <b>SENSORS_EXCLUDE</b> configuration item. Note that gpu, network, disk, and other specific device monitor chips are excluded by default. <p>Example: <b>inxi -sxx --sensors-exclude k10temp-pci-00c3</b></p>  </dd> 
<dt><b>--sensors-sys</b></dt> 
<dd>Shortcut. See <b>--force sensors-sys</b>  </dd> 
<dt><b>--sensors-use</b></dt> 
<dd>Linux only. Use only the (comma separated) sensor arrays for <b>-s</b> report. Make permanent with <b>SENSORS_USE</b> configuration item. Sensor array ID value must be the exact value shown in lm-sensors sensors output (lm-sensors only) or use <b>-s --dbg 18</b> ('main' =&gt;.. section) to see the sensor ID strings used internally. If you only want to exclude one (or more) sensors from the report, use <b>--sensors-exclude</b>. <p>Can be useful if the default sensor data used by inxi is not from the right sensor array. Note that all other sensor data will be removed, which may lead to undesired consequences. Please be aware that this can lead to many undesirable side-effects, since default behavior is to use all the sensors arrays and select which values to use from them following a set sequence of rules. So if you force one to be used, you may lose data that was used from another one.</p> <p>Most likely best use is when one (or two) of the sensor arrays has all the sensor data you want, and you just want to make sure inxi doesn't use data from another array that has inaccurate or misleading data.</p> <p>Note that gpu, network, disk, and other specific device monitor chips are excluded by default, and should not be added since they do not provide cpu, board, system, etc, sensor data.</p> <p>Example: <b>inxi -sxx --sensors-use nct6791-isa-0290,k10temp-pci-00c3</b></p>  </dd> 
<dt><b>--sleep [0-x.x]</b></dt> 
<dd>Usually in decimals. Change CPU sleep time for <b>-C</b> (current: <b> .35</b>). Sleep is used to let the system catch up and show a more accurate CPU use. Example: <p><b>inxi -Cxxx --sleep 0.15</b></p> <p>Overrides default internal value and user configuration value:</p> <p><b>CPU_SLEEP=0.25</b></p>  </dd> 
<dt><b>--tty</b></dt> 
<dd>Forces internal IRC flag to off. Used in unhandled cases where the program running inxi may not be seen as a shell/pty/tty, but it is not an IRC client. Put <b>--tty</b> first in option list to avoid unexpected errors. If you want a specific output width, use the <b>--width</b> option. If you want normal color codes in the output, use the <b>-c [color ID]</b> flag. <p>The sign you need to use this is extra numbers before the key/value pairs of the output of your program. These are IRC, not TTY, color codes. Please post a codeberg.org issue if you find you need to use <b>--tty</b> (including the full <b>-Ixxx</b> line) so we can figure out how to add your program to the list of whitelisted programs.</p> <p>You can see what inxi believed started it in the <b>-Ixxx</b> line, <b>Shell:</b> or <b>Client:</b> item. Please let us know what that result was so we can add it to the parent start program whitelist.</p> <p>In some cases, you may want to also use <b>--no-filter</b>/<b>-Z</b> option if you want to see filtered values. Filtering is turned on by default if <b>inxi</b> believes it is running in an IRC client.</p>  </dd> 
<dt><b>--usb-sys</b></dt> 
<dd>Shortcut. See <b>--force usb-sys</b>  </dd> 
<dt><b>--usb-tool</b></dt> 
<dd>Shortcut. See <b>--force lsusb</b>  </dd> 
<dt><b>--wan-ip-url [URL]</b></dt> 
<dd>Force <b>-i</b> to use supplied URL as WAN IP source. Overrides dig or default IP source urls. URL must start with http[s] or ftp. <p>The IP address from the URL must be the last item on the last (non-empty) line of the page content source code.</p> <p>Same as configuration value (example):</p> <p><b>WAN_IP_URL='https://mysite.com/ip.php'</b></p>  </dd> 
<dt><b>--wayland, <b>--wl</b></b></dt> 
<dd>Shortcut. See <b>--force wayland</b>.  </dd> 
<dt><b>--wm</b></dt> 
<dd>Shortcut. See <b>--force wmctl</b>.  </dd>
</dl> <h2>DEBUGGING OPTIONS</h2>
<dl> 
<dt><b>--dbg {[1-x][,[1-x]]}</b></dt> 
<dd>Accepts one or more comma separated dbg specific debugging numbers. <p><b>1</b> - Debug downloader failures. Turns off silent/quiet mode for curl, wget, and fetch. Shows more downloader action information. Shows some more information for Perl downloader.</p> <p><b>1-xx</b> - See codeberg.org <b>inxi-perl/docs/inxi-values.txt</b> for specific specialized debugging options. There are a lot.</p>  </dd> 
<dt><b>--debug [1-3]</b></dt> 
<dd>- On screen debugger output.  </dd> 
<dt><b>--debug 10</b></dt> 
<dd>- Basic logging. Check <b>$XDG_DATA_HOME/inxi/inxi.log</b> or <b>$HOME/.local/share/inxi/inxi.log</b> or <b>$HOME/.inxi/inxi.log</b>.  </dd> 
<dt><b>--debug 11</b></dt> 
<dd>- Full file/system info logging.  </dd> 
<dt><b>--debug 20</b></dt> 
<dd>Creates a tar.gz file of system data and collects the inxi report in a file. <p>* tree traversal data file(s) read from <b>/proc</b> and <b>/sys</b>, and other system data.</p> <p>* xorg conf and log data, xrandr, xprop, xdpyinfo, glxinfo etc.</p> <p>* data from dev, disks, partitions, etc.</p>  </dd> 
<dt><b>--debug 21</b></dt> 
<dd>Automatically uploads debugger data tar.gz file to <i>ftp.smxi.org</i>, then removes the debug data directory, but leaves the debug tar.gz file. See <b>--ftp</b> for uploading to alternate locations.  </dd> 
<dt><b>--debug 22</b></dt> 
<dd>Automatically uploads debugger data tar.gz file to <i>ftp.smxi.org</i>, then removes the debug data directory and the tar.gz file. See <b>--ftp</b> for uploading to alternate locations.  </dd> 
<dt><b>--debug-id [string]</b></dt> 
<dd>Insert string to file name for debugger. This is helpful so you can add for instance a username to a debugger dataset to make it easy to find. <p>Sample: <b>--debug 22 --debug-id mrmazda</b></p>  </dd> 
<dt><b>--fake-data-dir</b></dt> 
<dd>Developer only: Change default location of $fake_data_dir, which is where files are for <b>--fake {item}</b> items.  </dd> 
<dt><b>--ftp [ftp.yoursite.com/incoming]</b></dt> 
<dd>For alternate ftp upload locations: Example: <p><b>inxi --ftp </b><i>ftp.yourserver.com/incoming</i><b> --debug 21</b></p>  </dd>
</dl> <h2>DEBUGGING OPTIONS TO DEBUG DEBUGGER FAILURES</h2>
<p>Only use the following in conjunction with <b>--debug 2[012]</b>, and only use if you experienced a failure or hang, or were instructed to do so.</p>

<dl> 
<dt><b>--debug-proc</b></dt> 
<dd>Force debugger to parse <b>/proc</b> directory data when run as root. Normally this is disabled due to unpredictable data in /proc tree.  </dd> 
<dt><b>--debug-proc-print</b></dt> 
<dd>Use this to locate file that /proc debugger hangs on.  </dd> 
<dt><b>--debug-no-exit</b></dt> 
<dd>Skip exit on error when running debugger.  </dd> 
<dt><b>--debug-no-proc</b></dt> 
<dd>Skip /proc debugging in case of a hang.  </dd> 
<dt><b>--debug-no-sys</b></dt> 
<dd>Skip /sys debugging in case of a hang.  </dd> 
<dt><b>--debug-sys</b></dt> 
<dd>Force PowerPC debugger parsing of /sys as doas/sudo/root.  </dd> 
<dt><b>--debug-sys-print</b></dt> 
<dd>Use this to locate file that /sys debugger hangs on.  </dd>
</dl> <h2>SUPPORTED IRC CLIENTS</h2>
<p>BitchX, Gaim/Pidgin, ircII, Irssi, Konversation, Kopete, KSirc, KVIrc, Weechat, and Xchat. Plus any others that are capable of displaying either built-in or external program output.</p>
 <h2>RUNNING IN IRC CLIENT</h2>
<p>To trigger inxi output in your IRC client, pick the appropriate method from the list below:</p>
<dl> 
<dt><b>Hexchat, XChat, Irssi</b></dt> 
<dd>(and many other IRC clients) <b>/exec -o inxi [<b>options</b>]</b> If you don't include the <b>-o</b>, only you will see the output on your local IRC client.</dd> 
<dt><b>Konversation</b></dt> 
<dd><b>/cmd inxi</b> [<b>options</b>] <p>To run inxi in Konversation as a native program if your distribution or inxi package hasn't already done this for you, create this symbolic link:</p> <p>KDE 4: <b>ln -s /usr/local/bin/inxi /usr/share/kde4/apps/konversation/scripts/inxi</b></p> <p>KDE 5: <b>ln -s /usr/local/bin/inxi /usr/share/konversation/scripts/inxi</b></p> <p>If inxi is somewhere else, change the path <b>/usr/local/bin</b> to wherever it is located.</p> <p>If you are using KDE/QT 5, then you may also need to add the following to get the Konversation /inxi command to work:</p> <p><b>ln -s /usr/share/konversation /usr/share/apps/</b></p> <p>Make sure you also have the qdbus-qt5 package (Debian/Ubuntu + derived), qt5-qttools (Fedora/RHEL/SUSE + derived), qt5-tools (Arch + derived) installed (for KDE 5/QT 5, check distros for future package names), qt5-tools (Arch + derived). Check your distro if the program is missing. Depending on the distro, /usr/lib/qt5/bin/qdbus is required, which in Debian+ is provided by the above package.</p> <p>Then you can start inxi directly, like this:</p> <p><b>/inxi</b> [<b>options</b>]</p> </dd> 
<dt><b>WeeChat</b></dt> 
<dd><b>NEW: /exec -o inxi</b> [<b>options</b>] <p><b>OLD: /shell -o inxi</b> [<b>options</b>]</p> <p>Newer (2014 and later) WeeChats work pretty much the same now as other console IRC clients, with <b>/exec -o inxi </b>[<b>options</b>]. Newer WeeChats have dropped the <b>-curses</b> part of their program name, i.e.: <b>weechat</b> instead of <b>weechat-curses</b>.</p>  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>inxi will read its configuration/initialization files in the following order:</p>
<p><b>/etc/inxi.conf</b> contains the default configurations. These can be overridden by creating a <b>/etc/inxi.conf.d/inxi.conf</b> file (global override), which will prevent distro packages from changing or overwriting your edits. This method is recommended if you are using a distro packaged inxi and want to override some global configuration items from the package's default <b>/etc/inxi.conf</b> file but don't want to lose your changes on a package update.</p>
<p>In case the distro is using either <b>/usr/etc</b> or <b>/usr/local/etc</b> as non core tool default location, inxi will use those paths instead, with the <b>inxi.conf.d/inxi.conf</b> override option.</p>
<p>You can also override, per user, with a user configuration file found in one of the following locations (inxi will store its config file using the following precedence):</p>
<p>if <b>$XDG_CONFIG_HOME</b> is not empty, it will go there, else if <b>$HOME/.config/inxi.conf</b> exists, it will go there, and as a last default, the legacy location is used), i.e.:</p>
<p><b>$XDG_CONFIG_HOME/inxi.conf</b> &gt; <b>$HOME/.config/inxi.conf</b> &gt; <b>$HOME/.inxi/inxi.conf</b> &gt; <b>/usr/etc/inxi.conf</b> &gt; <b>/usr/etc/inxi.conf.d/inxi.conf</b> &gt; <b>/usr/local/etc/inxi.conf</b> &gt; <b>/usr/local/etc/inxi.conf.d/inxi.conf</b> &gt; <b>/etc/inxi.conf.d/inxi.conf</b> &gt; <b>/etc/inxi.conf</b></p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>See the documentation page for more complete information on how to set these up, and for a complete list of options:</p>
<p><i>https://smxi.org/docs/inxi-configuration.htm</i></p>
<dl> 
<dt><b>Basic Options</b></dt> 
<dd>Here's a brief overview of the basic options you are likely to want to use: <p><b>COLS_MAX_CONSOLE</b> The max display column width on terminal. If terminal/console width or <b>--width</b> is less than wrap width, wrapping of line starter occurs</p> <p><b>COLS_MAX_IRC</b> The max display column width on IRC clients.</p> <p><b>COLS_MAX_NO_DISPLAY</b> The max display column width in out of X / Wayland / desktop / window manager.</p> <p><b>CPU_SLEEP</b> Decimal value <b>0</b> or more. Default is usually around <b>0.35</b> seconds. Time that inxi will 'sleep' before getting CPU speed data, so that it reflects actual system state.</p> <p><b>DOWNLOADER</b> Sets default inxi downloader: curl, fetch, ftp, perl, wget. See <b>--recommends</b> output for more information on downloaders and Perl downloaders.</p> <p><b>FILTER_STRING</b> Default <b>&lt;filter&gt;</b>. Any string you prefer to see instead for filtered values.</p> <p><b>INDENT</b> Change primary indent width of wide mode output. See <b>--indent</b>.</p> <p><b>INDENTS</b> Change primary indents of narrow wrapped mode output, and second level indents. See <b>--indents</b>.</p> <p><b>LIMIT</b> Overrides default of <b>10</b> IP addresses per IF. This is only of interest to sys admins running servers with many IP addresses.</p> <p><b>LINES_MAX</b> Values: [-2-xxx]. See <b>-Y</b> for explanation and values. Use <b>-Y -3</b> to restore default unlimited output lines. Avoid using this in general unless the machine is a headless system and you want the output to be always controlled.</p> <p><b>MAX_WRAP</b> (or <b>WRAP_MAX</b>) The maximum width where the line starter wraps to its own line. If terminal/console width or <b>--width</b> is less than wrap width, wrapping of line starter occurs. Overrides default. See <b>--max-wrap</b>. If <b>80</b> or less, wrap will never happen.</p> <p><b>NO_DIG</b> Set to <b>1</b> or <b>true</b> to disable WAN IP use of <b>dig</b> and force use of alternate downloaders.</p> <p><b>NO_DOAS</b> Set to <b>1</b> or <b>true</b> to disable internal use of <b>doas</b>.</p> <p><b>NO_HTML_WAN</b> Set to <b>1</b> or <b>true</b> to disable WAN IP use of <b>HTML Downloaders</b> and force use of dig only, or nothing if dig disabled as well. Same as <b>--no-html-wan</b>. Only use if dig is failing, and HTML downloaders are hanging.</p> <p><b>NO_SUDO</b> Set to <b>1</b> or <b>true</b> to disable internal use of <b>sudo</b>.</p> <p><b>PARTITION_SORT</b> Overrides default partition report sort. See <b>--partition-sort</b> for options.</p> <p><b>PS_COUNT</b> The default number of items showing per <b>-t</b> type, <b>m</b> or <b>c</b>. Default is 5.</p> <p><b>SENSORS_CPU_NO</b> In cases of ambiguous temp1/temp2 (inxi can't figure out which is the CPU), forces sensors to use either value 1 or 2 as CPU temperature. See the above configuration page on smxi.org for full info.</p> <p><b>SENSORS_EXCLUDE</b> Exclude supplied sensor array[s] from sensor report. Override with <b>--sensors-default</b>. See <b>--sensors-exclude</b>.</p> <p><b>SENSORS_USE</b> Use only supplied sensor array[s]. Override with <b>--sensors-default</b>. See <b>--sensors-use</b>.</p> <p><b>SEP2_CONSOLE</b> Replaces default key / value separator of '<b>:</b>'. Test with <b>--separator</b>.</p> <p><b>USB_SYS</b> Forces all USB data to use <b>/sys</b> instead of <b>lsusb</b>.</p> <p><b>WAN_IP_URL</b> Forces <b>-i</b> to use supplied URL, and to not use dig (dig is generally much faster). URL must begin with http or ftp. Note that if you use this, the downloader set tests will run each time you start inxi whether a downloader feature is going to be used or not.</p> <p>The IP address from the URL must be the last item on the last (non-empty) line of the URL's page content source code.</p> <p>Same as <b>--wan-ip-url [URL]</b></p> <p><b>WEATHER_SOURCE</b> Values: [<b>0-9</b>]. Same as <b>--weather-source</b>. Values 4-9 are not currently supported, but this can change at any time.</p> <p><b>WEATHER_UNIT</b> Values: [<b>m</b>|<b>i</b>|<b>mi</b>|<b>im</b>]. Same as <b>--weather-unit</b>.</p>  </dd> 
<dt><b>Color Options</b></dt> 
<dd>It's best to use the <b>-c [94-99]</b> color selector tool to set the following values because it will correctly update the configuration file and remove any invalid or conflicting items, but if you prefer to create your own configuration files, here are the options. All take the integer value from the options available in <b>-c 94-99</b>. <p>NOTE: All default and configuration file set color values are removed when output is piped or redirected. You must use the explicit <b>-c [color number]</b> option if you want colors to be present in the piped/redirected output (creating a PDF for example).</p> <p><b>CONSOLE_COLOR_SCHEME</b> The color scheme for console output (not in X/Wayland).</p> <p><b>GLOBAL_COLOR_SCHEME</b> Overrides all other color schemes.</p> <p><b>IRC_COLOR_SCHEME</b> Desktop X/Wayland IRC CLI color scheme.</p> <p><b>IRC_CONS_COLOR_SCHEME</b> Out of X/Wayland, IRC CLI color scheme.</p> <p><b>IRC_X_TERM_COLOR_SCHEME</b> In X/Wayland IRC client terminal color scheme.</p> <p><b>VIRT_TERM_COLOR_SCHEME</b> Color scheme for virtual terminal output (in X/Wayland).</p>  </dd> 
<dt><b>Developer Options</b></dt> 
<dd>These are useful only for developers. <p><b>FAKE_DATA_DIR</b> - change default fake data directory location. See <b>--fake-data-dir</b>.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs using the following resources.</p>
<p>You may be asked to run the inxi debugger tool (see <b>--debug 21/22</b>), which will upload a data dump of system files for use in debugging inxi. These data dumps are very important since they provide us with all the real system data inxi uses to parse out its report.</p>
<dl> 
<dt><b>Issue Report</b></dt> 
<dd>File an issue report: <i>https://codeberg.org/smxi/inxi/issues</i></dd> 
<dt><b>Forums</b></dt> 
<dd>Post on inxi forums: <i>https://techpatterns.com/forums/forum-33.html</i></dd> 
<dt><b>IRC irc.oftc.net / <b>irc.libera.chat</b></b></dt> 
<dd>You can also visit channel:<i> #smxi</i> to post issues on either network.  </dd>
</dl> <h2>HOMEPAGE</h2>
<p><i>https://codeberg.org/smxi/inxi</i> - Home of inxi source repository</p>
<p><i>https://codeberg.org/smxi/pinxi</i> - Home of pinxi (inxi development version), docs and data.</p>
<p><i>https://smxi.org/docs/inxi.htm</i> - The main docs for inxi. See pinxi repository for more technical resources.</p>
<p><i>https://fosstodon.org/@smxi</i> - Follow @smxi on Mastodon!</p>
 <h2>AUTHOR AND CONTRIBUTORS TO CODE</h2>
<p><b>inxi</b> is a fork of <b>locsmif</b>'s very clever <b>infobash</b> script.</p>
<p>Original infobash author and copyright holder: Copyright (C) 2005-2007 Michiel de Boer aka locsmif</p>
<p>inxi version: Copyright (C) 2008-2025 Harald Hope</p>
<p>This man page was originally created by Gordon Spencer (aka aus9) and is maintained by Harald Hope (aka h2 or TechAdmin).</p>
<p>Initial CPU logic, konversation version logic, occasional maintenance fixes, and the initial xiin.py tool for /sys parsing (obsolete, but still very much appreciated for all the valuable debugger data it helped generate): Scott Rogers</p>
<p>Further fixes (listed as known):</p>
<p>Horst Tritremmel &lt;hjt at sidux.com&gt;</p>
<p>Steven Barrett (aka: damentz) - USB audio patch; swap percent used patch.</p>
<p>Jarett.Stevens - <b>dmidecode -M</b> patch for older systems with no <b>/sys</b>.</p>
 <h2>SPECIAL THANKS TO THE FOLLOWING</h2>
<p>The nice people at irc.oftc.net channels #linux-smokers-club and #smxi, who all really have to be considered to be co-developers because of their non-stop enthusiasm and willingness to provide real-time testing and debugging of inxi development over the years.</p>
<p>LinuxQuestions.org Slackware forum members, for major help with development and debugging new or refactored features, particularly the redone CPU logic of 2021-12.</p>
<p>Siduction forum members, who have helped get some features working by providing a large number of datasets that have revealed possible variations, particularly for the RAM <b>-m</b> option.</p>
<p>AntiX users and admins, who have helped greatly with testing and debugging, particularly for the 3.0.0 release.</p>
<p>ArcherSeven (Max), Brett Bohnenkamper (aka KittyKatt), and Iotaka, who always manage to find the weirdest or most extreme hardware and setups that help make inxi much more robust.</p>
<p>For the vastly underrated skill of report error/glitch catching, Pete Haddow. His patience and focus in going through inxi repeatedly to find errors and inconsistencies is much appreciated.</p>
<p>For a huge boost to BSD support, Stan Vandiver, who did a lot of testing and setup many remote access systems for testing and development.</p>
<p>For testing, bug finding, suggestions, feature requests, MrMazda. He has over the years has helped shape inxi into what it is today, in particular but not limited to, the Graphics features.</p>
<p>All the inxi package maintainers, distro support people, forum moderators, and in particular, sys admins with their particular issues, which almost always help make inxi better, and any others who contribute ideas, suggestions, and patches.</p>
<p>Without a wide range of diverse Linux kernel-based Free Desktop systems to test on, we could never have gotten inxi to be as reliable and solid as it's turning out to be.</p>
<p>And of course, a big thanks to locsmif, who figured out a lot of the core ideas, logic, and tricks originally used in inxi Gawk/Bash.</p>
