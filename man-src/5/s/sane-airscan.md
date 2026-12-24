---
title: "sane-airscan(5)"
name: "sane-airscan"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-airscan/"
description: "sane-airscan – SANE backend for AirScan (eSCL) and WSD scanners and MFP"
---

<p><b>sane-airscan</b> - SANE backend for AirScan (eSCL) and WSD scanners and MFP</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-airscan</b> is the universal backend for &quot;driverless&quot; document scanning. Currently it supports two protocols:</p>
<dl> 
 
<dd> <pre>1. eSCL, also known as AirScan or AirPrint scan
2. WSD, also known as WS-Scan</pre> </dd> 
 

</dl> <h2>CONFIGURATION</h2>
<p>The sane-airscan loads its configuration files from the following places:</p>
<dl> 
 
<dd> <pre>1. /etc/sane.d/airscan.conf
2. /etc/sane.d/airscan.d/*</pre> </dd> 
 

</dl>
<p>The configuration file syntax is very similar to the .INI file syntax. It consist of sections, each section contains some variables. Comments are started from # or ; characters and continies until end of line</p>
<dl> 
 
<dd> <pre># This is a comment
[section 1]
variable 1 = value 1  ; and another comment
variable 2 = value 2</pre> </dd> 
 

</dl>
<p>Leading and trailing spaces of variable name and value are striped. If you want to preserve them, put name or value into quotes (&quot;like this&quot;).</p> <h2>CONFIGURATION OF DEVICES</h2>
<p>If scanner and computer are connected to the same LAN segment, everything expected to &quot;just work&quot; out of box, without any need of manual configuration.</p>
<p>However, in some cases manual configuration can be useful. For example:</p>
<dl> 
 
<dd> <pre>1. If computer and scanner are connected via IP router
2. There are a lot of devices on a corporate network, but
   only few of them are interesting
3. Automatic discovery works unreliable</pre> </dd> 
 

</dl>
<p>To manually configure a device, add the following section to the configuration file:</p>
<dl> 
 
<dd> <pre>[devices]
&quot;Kyocera eSCL&quot; = http://192.168.1.102:9095/eSCL, eSCL
&quot;Kyocera WSD&quot; = http://192.168.1.102:5358/WSDScanner, WSD
&quot;Device I do not want to see&quot; = disable</pre> </dd> 
 

</dl>
<p>The <b>[devices]</b> section contains all manually configured devices, one line per device, and each line contains a device name on a left side of equation and device URL on a rights side, followed by protocol (eSCL or WSD). If protocol is omitted, eSCL is assumed. You may also disable particular device by using the <b>disable</b> keyword instead of URL.</p>
<p>In addition, you can manually configure a device by directly passing its URL in a device name without adding it to the configuration file. This takes the format <b>protocol:Device Name:URL</b>. The examples above could be written as <b>escl:Kyocera eSCL:http://192.168.1.102:9095/eSCL</b> and <b>wsd:Kyocera WSD:http://192.168.1.102:5358/WSDScanner</b>.</p>
<p>To figure out URLs of available devices, the simplest way is to run the supplied <b><a href="/docs/linux/man/1-airscan-discover/">airscan-discover</a>(1)</b> tool on a computer connected with scanner to the same LAN segment. On success, this program will dump to its standard output a list of discovered devices in a format suitable for inclusion into the configuration file.</p>
<p>If running <b><a href="/docs/linux/man/1-airscan-discover/">airscan-discover</a>(1)</b> on the same LAN segment as a scanner is not possible, you will have to follow a hard way. Your administrator must know device IP address, consult your device manual for the eSCL port, and the URL path component most likely is the &quot;/eSCL&quot;, though on some devices it may differ. Discovering WSD URLs doing this way is much harder, because it is very difficult to guess TCP port and URL path, that in a case of eSCL.</p>
<p>For eSCL devices, the URL can also use the unix:// scheme, such as unix://scanner.sock/eSCL. The &quot;host&quot; from the URL is a file name that will be searched for in the directory specified by socket_dir (see below). When connecting to the scanner, all traffic will be sent to the specified UNIX socket instead of a TCP connection.</p>
<p>By default, sane-airscan treats all scanners as remote devices. This can be undesirable, if configuring a proxy that translates from eSCL/WSD to the SANE protocol, as <b><a href="/docs/linux/man/8-saned/">saned</a>(8)</b> ignores any device that isn't attached locally. By setting <b>pretend-local = true</b>, sane-airscan can make its devices accessible to the SANE network daemon.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>Miscellaneous options all goes to the <b>[options]</b> section. Currently the following options are supported:</p>
<dl> 
 
<dd> <pre>[options]
; If there are a lot of scanners around and you are only
; interested in few of them, disable auto discovery and
; configure scanners manually.
discovery = enable | disable
; Choose what SANE apps will show in a list of devices:
; scanner network name (the default) or hardware model name.
model = network | hardware
; If device supports both eSCL and WSD protocol, sane-airscan
; may either choose the &quot;best&quot; protocol automatically, or
; expose all variants for user, allowing manual protocol selection.
; The default is &quot;auto&quot;.
protocol = auto | manual
; Discovery of WSD devices may be &quot;fast&quot; or &quot;full&quot;. The &quot;fast&quot;
; mode works as fast as DNS-SD discovery, but in some cases
; may be unreliable. The &quot;full&quot; mode is slow and reliable.
; It is also possible to disable automatic discovery
; of WSD devices. The default is &quot;fast&quot;.
ws-discovery = fast | full | off
; Scanners that use the unix:// schema in their URL can only
; specify a socket name (not a full path). The name will be
; searched for in the directory specified here.
; The default is /var/run.
socket_dir = /path/to/directory
; Configure whether eSCL and WSD devices should be treated as
; if they were attached locally. The default behavior considers
; them as remote devices that are accessed over the network.
; This option has to be changed when exporting a scanner through
; saned. The default is &quot;false&quot;
pretend-local = false | true</pre> </dd> 
 

</dl> <h2>BLACKLISTING DEVICES</h2>
<p>This feature can be useful, if you are on a very big network and have a lot of devices around you, while interesting only in a few of them.</p>
<dl> 
 
<dd> <pre>[blacklist]
model = &quot;Xerox*&quot;       ; blacklist by model name
name  = &quot;HP*&quot;          ; blacklist by network name
ip    = 192.168.0.1    ; blacklist by address
ip    = 192.168.0.0/24 ; blacklist the whole subnet</pre> </dd> 
 

</dl>
<p>Network names come from DNS-SD, WS-Discovery doesn't provide this information. For filtering by network name to work, Avahi must be enabled and device must be discoverable via DNS-SD (not necessarily as a scanner, it's enough if WSD scanner is discoverable as a printer via DNS-SD).</p>
<p>Blacklisting only affects automatic discovery, and doesn't affect manually configured devices.</p> <h2>DEBUGGING</h2>
<p>sane-airscan provides very good instrumentation for troubleshooting without physical access to the problemmatic device.</p>
<p>Debugging facilities can be controlled using the <b>[debug]</b> section of the configuration file:</p>
<dl> 
 
<dd> <pre>[debug]
; Enable or disable console logging
enable = false | true
; Enable protocol trace and configure output directory
; for trace files. Like in shell, to specify path relative to
; the home directory, start it with tilda character, followed
; by slash, i.e., &quot;~/airscan/trace&quot;. The directory will
; be created automatically.
trace = path
; Hex dump all traffic to the trace file (very verbose!)
hexdump = false | true</pre> </dd> 
 

</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/sane.d/airscan.conf</b>, <b>/etc/sane.d/airscan.d/*</b></dt> 
<dd>The backend configuration files</dd> 
<dt><b>/usr/LIBDIR/sane/libsane-airscan.so</b></dt> 
<dd>The shared library implementing this backend</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_AIRSCAN</b></dt> 
<dd>This variable if set to <b>true</b> or non-zero numerical value, enables debug messages, that are printed to stderr</dd> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This variable alters the search path for configuration files. This is a colon-separated list of directories. These directories are searched for the airscan.conf configuration file and for the airscan.d subdirectory, before the standard path (/etc/sane.d) is searched.</dd> 
<dt><b>SANE_AIRSCAN_DEVICE</b></dt> 
<dd>This variable, if set, overrides all devices, manually configured in the configuration files and disables auto discovery.</dd>
<dd>It consists of three parameters, delimited by the colons (<b>:</b>):</dd> 
 
<dd><b>&quot;PROTO:DEVICE NAME:URL&quot;</b></dd> 
 
<dd>Where:</dd> 
 
<dd>- <b>PROTO</b> is either <b>escl</b> or <b>wsd</b>. <br/> - <b>DEVICE NAME</b> will appear in the list of devices. <br/> - <b>URL</b> is the device URL, using <b>http:</b> or <b>https:</b> schemes.</dd> 
 
<dd>Examples:</dd> 
 
<dd><b>&quot;escl:Kyocera eSCL:http://192.168.1.102:9095/eSCL&quot;</b> (eSCL) <br/> <b>&quot;wsd:Kyocera WSD:http://192.168.1.102:5358/WSDScanner&quot;</b> (WSD)</dd> 
 
<dd>The primary purpose of this variable is the automated testing of the <b>sane-airscan</b> backend.</dd></dl> <h2>BUGS AND SUPPORT</h2>
<p>If you have found a bug, please file a GitHub issue on a GitHub project page: <b>https://github.com/alexpevzner/sane-airscan</b></p> <h2>SEE ALSO</h2>
<p><b>sane(7), saned (8), <a href="/docs/linux/man/1-scanimage/">scanimage</a>(1), <a href="/docs/linux/man/1-xsane/">xsane</a>(1), <a href="/docs/linux/man/1-airscan-discover/">airscan-discover</a>(1)</b></p> <h2>AUTHOR</h2>
<p>Alexander Pevzner &lt;pzz@apevzner.com&gt;</p>
