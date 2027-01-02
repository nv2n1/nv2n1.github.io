---
title: "discover(1)"
name: "discover"
section: "1"
letter: "d"
url: "/docs/linux/man/1-discover/"
description: "discover – hardware detection utility"
---

<p>discover – hardware detection utility</p> <h2>SYNOPSIS</h2>
<p>discover [DATA_OPTIONS] [DISPLAY_OPTIONS] [--bus-summary] [bus ...]</p><p>discover [DATA_OPTIONS] [DISPLAY_OPTIONS] --type-summary [type ...]</p><p>discover [DATA_OPTIONS] --data-path=path/to/data ... [--data-version=version] [--normalize-whitespace] [--format=format string] [type | id ...]</p><dl> 
<dt>DATA_OPTIONS</dt> 

</dl><dl> 
<dt> •</dt> 
<dd><b>-d | --disable-bus=</b><i>bus</i><i></i></dd> 
<dt> •</dt> 
<dd><b>-e | --enable-bus=</b><i>bus</i><i></i></dd> 
<dt> •</dt> 
<dd><b>--insert-url=</b><i>url</i><i></i></dd> 
<dt> •</dt> 
<dd><b>--append-url=</b><i>url</i><i></i></dd> 
<dt> •</dt> 
<dd><b>-v | --verbose</b></dd>
</dl><dl> 
<dt>DISPLAY_OPTIONS</dt> 

</dl><dl> 
<dt> •</dt> 
<dd><b>--model | --no-model</b></dd> 
<dt> •</dt> 
<dd><b>--model-id | --no-model-id</b></dd> 
<dt> •</dt> 
<dd><b>--vendor | --no-vendor</b></dd> 
<dt> •</dt> 
<dd><b>--vendor-id | --no-vendor-id</b></dd>
</dl><h2>Description</h2>
<p><b>discover</b> provides an extensible hardware detection and reporting interface. Hardware information is stored in an XML data format and can be retrieved across the network.</p>
<p>Fundamental modes of operation:</p>
<dl> 
<dt> •</dt> 
<dd>Display a list of hardware devices based on type of device or system bus on which the devices reside, via <b>--type-summary</b> or <b>--bus-summary</b> (the latter of which is the default behavior).  </dd> 
<dt> •</dt> 
<dd>Query specified data for attached hardware, via <b>--data-path</b>.</dd>
</dl> <h2>Options</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Display a simple help message.</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Instruct the tool to provide feedback as it operates. This will affect the output as <b>discover</b> parses certain arguments, so this should appear early in the command line.</dd> 
<dt><b>-V | --version</b></dt> 
<dd>Display the tool name and version.</dd> 
<dt><b>-b | --bus-summary</b></dt> 
<dd>This is the default behavior: Display basic information regarding all devices on the appropriate buses. See <i>&quot;Selecting Buses&quot;</i> &gt;.</dd> 
<dt><b>-t | --type-summary</b></dt> 
<dd>Summarize devices by class of hardware. Examples of valid device types include <b>broadband</b>, <b>fixeddisk</b>, <b>display</b>, and <b>network</b>. See <i>&quot;Device Types&quot;</i> &gt;.</dd> 
<dt><b>--data-path=</b><i>path/to/data</i><i></i></dt> 
<dd>Query matching devices for detailed information. Device-specific data is stored in a hierarchical fashion, and the query argument comprises strings naming each level in that hierarchy.</dd> 
 
<dd>Typically, the top-level component of the data path will be the ``<i>platform</i>'' that will need the information, such as <b>linux</b> or <b>xfree86</b>. For example, to retrieve the Linux kernel module name for a piece of hardware, the <b>--data-path</b> argument would be <b>linux/module/name</b>.</dd> 
 
<dd>If multiple <b>--data-path</b> arguments are given and no format string (see <b>--format</b>) is provided, only the last path is used.</dd> 
 
<dd>See also the <b>--data-version</b> argument.</dd> 
<dt><b>--data-version=</b><i>version</i><i></i></dt> 
<dd>Specify a version string for the platform that will use the information specified by the argument to <b>--data-path</b>.</dd> 
 
<dd>This string must be in dotted-decimal notation in order to be matched against a range of values, and thus may be shorter than the real version.</dd> 
<dt><b>--format=</b><i>format string</i><i></i></dt> 
<dd>Dictate the output of the results of the queries specified by <b>--data-path</b> arguments. This format string should follow <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b> specifications, although only <b>%s</b> and appropriate flags, precision, and width values are supported (or make sense); literal text and <b>%%</b> can also be used. The behavior when the string is poorly formatted is undefined. See also <b>--normalize-whitespace</b>.</dd> 
<dt><b>-d | --disable-bus=</b><i>bus</i><i></i></dt> 
<dd>Use this option to override the list of buses to scan by default as defined in <b>discover.conf</b>. Use <i>all</i> as an argument to disable all buses; this is useful only if followed by <b>--enable-bus</b> (or <b>-e</b>) arguments.</dd> 
<dt><b>-e | --enable-bus=</b><i>bus</i><i></i></dt> 
<dd>Specify a bus to be scanned.</dd> 
<dt><b>--insert-url=</b><i>url</i><i></i></dt> 
<dd>Insert a URL at the head of the list of network resources to include in the search for hardware information. Earlier data overrides later data; to override the local data sources, insert URLs into the list. See also <b>--append-url</b>.</dd> 
<dt><b>--append-url=</b><i>url</i><i></i></dt> 
<dd>Append a URL to the end of the list of network resources to search for hardware information. See also <b>--insert-url</b>.</dd> 
<dt><b>--model</b></dt> 
<dd>Include the model description in summary information. This is enabled by default.</dd> 
<dt><b>--model-id</b></dt> 
<dd>Include the numeric model identifier in summary information.</dd> 
<dt><b>--no-model</b></dt> 
<dd>Do not include the model description in summary information.</dd> 
<dt><b>--no-model-id</b></dt> 
<dd>Do not include the numeric model identifier in summary information. This is the default.</dd> 
<dt><b>--vendor</b></dt> 
<dd>Include the vendor description in summary information. This is enabled by default.</dd> 
<dt><b>--vendor-id</b></dt> 
<dd>Include the numeric vendor identifier in summary information.</dd> 
<dt><b>--no-vendor</b></dt> 
<dd>Do not include the vendor description in summary information.</dd> 
<dt><b>--no-vendor-id</b></dt> 
<dd>Do not include the numeric vendor identifier in summary information. This is the default.</dd> 
<dt><b>--normalize-whitespace</b></dt> 
<dd>Consolidate whitespace in the results of a <b>--data-path</b> query. The default is not to do so, which faithfully reproduces all text in the raw XML data.</dd> 
 
<dd>With this option enabled, leading and trailing whitespace is removed, and any consecutive internal whitespaces are compressed to a single space character.</dd>
</dl> <h2>Selecting Buses</h2>
<p><b>discover.conf</b> defines two lists of system buses: one to scan by default (used by the <b>discover</b> command), and one never to scan (used by the <b>Discover</b> library).</p>
<p>You can override and/or extend the list of default buses with <b>--disable-bus</b> and <b>--enable-bus</b>. The list of buses <i>not</i> to scan cannot be overridden without changing <b>discover.conf</b>, so that list should be used only for buses that may be dangerous to probe.</p>
<p>Both arguments take the string ``<i>all</i>'' as a value.</p>
<p>If a bus summary is being performed, which is indicated either by the presence of <b>--bus-summary</b> or the absence of <b>--type-summary</b> and <b>--data-path</b>, any unattached arguments on the command line will be interpreted as the only buses to scan. This is equivalent to using <b>--disable-bus</b> <b>all</b> before invoking <b>--enable-bus</b> for the buses of interest.</p>
<p>The following buses are currently supported by <b>Discover</b>:</p>

<dl> 
<dt> •</dt> 
<dd><b>ata</b></dd> 
<dt> •</dt> 
<dd><b>pci</b></dd> 
<dt> •</dt> 
<dd><b>pcmcia</b></dd> 
<dt> •</dt> 
<dd><b>scsi</b></dd> 
<dt> •</dt> 
<dd><b>usb</b></dd>
</dl> <h2>Device Types</h2>
<p><b>Discover</b> defines its own device types, to which the device types used by each bus are mapped. <b>Discover</b> currently recognizes the following device types:</p>

<dl> 
<dt> •</dt> 
<dd><b>audio</b></dd> 
 
<dd>A device capable of producing an analog or digital sound signal is an <i>audio</i> device. Typically, any device commonly referred to as a ``<i>sound card</i>'' is classified by <b>Discover</b> as an audio device.</dd> 
<dt> •</dt> 
<dd><b>bridge</b></dd> 
 
<dd>A device that provides access to devices of a different type, commonly on a different bus, is a <i>bridge</i> device. For instance, consumer PCI chipsets often feature a bridge to ATA (also known as IDE) devices.</dd> 
<dt> •</dt> 
<dd><b>broadband</b></dd> 
 
<dd>An interface device to a computer communications network implemented on top of a technology not explicitly designed for that purpose is a <i>broadband</i> device. Examples include ISDN terminal adapters as well as DSL and cable ``<i>modems</i>''; analog phone-line modems are not included in this classification (see ``<i>modem</i>'' below).</dd> 
<dt> •</dt> 
<dd><b>display</b></dd> 
 
<dd>A device controlled by the host machine's CPU and capable of producing an analog or digital video signal for output purposes is a <i>display</i> device. Typically, any device commonly referred to as a ``<i>video card</i>'' is classified by <b>Discover</b> as a display device.</dd> 
<dt> •</dt> 
<dd><b>fixeddisk</b></dd> 
 
<dd>A high-speed, fixed magnetic storage device such as a hard disk drive is a <i>fixeddisk</i> device. Removable media devices such as floppy disk drives, CD-ROM drives, magneto-optical devices, tape drives, and Compact Flash card readers are not included in this classification.</dd> 
<dt> •</dt> 
<dd><b>humaninput</b></dd> 
 
<dd>A device that receives tactile input from a person for the purpose of directing a computer's activity is a <i>humaninput</i> device. Examples include keyboards, mice, trackballs, joysticks, gamepads, digital tablets manipulated with a stylus or finger, and so forth. Input devices that rely upon non-tactile means of determining a person's intent, such as speech-recognition devices or cameras, are not included in this classification.</dd> 
<dt> •</dt> 
<dd><b>imaging</b></dd> 
 
<dd>A device that captures still images for input purposes is an <i>imaging</i> device. Scanners and digital cameras are examples of imaging devices. Motion-capture devices such as television tuner cards, webcams, and digital video cameras are not included in this classification.</dd> 
<dt> •</dt> 
<dd><b>miscellaneous</b></dd> 
 
<dd>Any device that cannot logically be classified as another device type is a <i>miscellaneous</i> device.</dd> 
<dt> •</dt> 
<dd><b>modem</b></dd> 
 
<dd>An analog phone-line modulator/demodulator (modem) is classified by <b>Discover</b> as a <i>modem</i> device. No other kind of device is so classified.</dd> 
<dt> •</dt> 
<dd><b>network</b></dd> 
 
<dd>An interface device to a conventional computer data communications network that does not require the use of a terminal adapter is a <i>network</i> device. For example, Ethernet and Token Ring network interface cards are network devices. Analog phone-line modems; terminal adapters for technologies such as ISDN and DSL; and ``<i>cable modems</i>'' are not ``<i>network</i>'' devices.</dd> 
<dt> •</dt> 
<dd><b>optical</b></dd> 
 
<dd>An optical-technology storage device, often using read-only media, is an <i>optical</i> device. By far the most common examples of these devices are CD-ROM and DVD-ROM drives, including versions of these drives that can ``<i>burn</i>'' (write to) optical discs.</dd> 
<dt> •</dt> 
<dd><b>printer</b></dd> 
 
<dd>A device that renders visual output in a permanent or semi-permanent manner to a physical medium is a <i>printer</i>. Typically, any device colloquially referred to as a ``<i>printer</i>'' is also classified by <b>Discover</b> as a printer.</dd> 
<dt> •</dt> 
<dd><b>removabledisk</b></dd> 
 
<dd>Storage devices that feature removable media using just about any technology except that of magnetic tape, CD-ROM, and DVD-ROM drives are <i>removabledisk</i> devices. Examples include floppy disk drives, magneto-optical drives, and Compact Flash card readers.</dd> 
<dt> •</dt> 
<dd><b>tape</b></dd> 
 
<dd>A sequential-access mass storage device using magnetic tape is a <i>tape</i> device. Commonly used for archival and backup purposes, DAT drives are examples of tape devices.</dd> 
<dt> •</dt> 
<dd><b>video</b></dd> 
 
<dd>A device that produces a real-time digital video signal for input purposes is a <i>video</i> device. Webcams, digital video cameras, and television tuners are examples of video devices. Note that still digital cameras with ``<i>movie</i>'' capability are <i>not</i> considered video devices unless they can transmit the live video signal to the host in real time.</dd>
</dl> <h2>Examples</h2>
<p><b>Scan the local buses</b></p>

<pre># discover 
Intel Corporation 82815 Chipset Host Bridge and Memory Controller Hub 
unknown unknown 
unknown unknown 
unknown unknown 
Intel Corporation 82815 Chipset IDE controller 
Intel Corporation 82815 Chipset USB (A) 
Intel Corporation 82815 System Management bus controller 
ATI Technologies, Inc. Rage 128 Pro GL [PF] 
3Com Corporation 3c905C-TX [Fast Etherlink] 
Ensoniq ES1371 [AudioPCI-97] 
unknown unknown </pre>
<p><b>View PCI video cards</b></p>

<pre># discover -v --type-summary --disable-bus all --enable-bus pci display 
Disabled pci 
Disabled pcmcia 
Disabled scsi 
Disabled usb 
Enabled pci 
Loading XML data... pci Done 
Scanning buses... pci Done 
ATI Technologies, Inc. Rage 128 Pro GL [PF] </pre>
<p><b>Query for the driver module for</b> <b>XFree86 server version 4.2.0</b></p>

<pre># discover --data-path=xfree86/server/device/driver --data-version=4.2.0 display 
ati </pre>
<p><b>Get model and vendor</b> <b>information by type</b></p>

<pre>$ discover -t --no-model 
Intel Corporation 
NVIDIA Corporation 
3Com Corporation 
$ discover -t --no-vendor 
82815 System Management bus controller 
Vanta [NV6] 
3c905C-TX [Fast Etherlink] </pre> <h2>Files</h2>
<dl> 
<dt><b>/etc/discover.conf.d</b></dt> 
<dd>The directory containing configuration files that control the default behavior for both the <b>discover</b> tool and the <b>Discover</b> library.  </dd> 
<dt><b>file:///lib/discover/list.xml</b></dt> 
<dd>An XML file containing URLs with hardware information. This list can be extended with <b>--append-url</b> and <b>--extend-url</b>.  </dd>
</dl> <h2>Authors</h2>
<p>Josh Bressers, John R. Daily, and G. Branden Robinson developed the current implementation of <b>Discover</b> for Progeny Linux Systems.</p>
<p>The Linux implementation of the system-dependent interfaces is derived from <b>detect</b>, by MandrakeSoft SA.</p> <h2>See Also</h2>
<p>discover.conf(5), discover-modprobe(8)</p>
