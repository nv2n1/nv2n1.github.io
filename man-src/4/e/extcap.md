---
title: "extcap(4)"
name: "extcap"
section: "4"
letter: "e"
url: "/docs/linux/man/4-extcap/"
description: "extcap – The external capture interface"
---

<p>extcap – The external capture interface</p> <h2>DESCRIPTION</h2>
<p>The extcap (external capture) interface is a versatile plugin interface that allows external binaries to act as capture interfaces directly in Wireshark. It is used in scenarios, where the source of the capture is not a traditional capture model (live capture from an interface, from a pipe, from a file, etc). The typical example is connecting esoteric hardware of some kind to the main Wireshark application.</p>
<p>Without extcap, a capture can always be achieved by directly writing to a capture file:</p>
 <pre>the-esoteric-binary --the-strange-flag --interface=stream1 --file dumpfile.pcap &amp;
wireshark dumpfile.pcap</pre> <p>but the extcap interface allows for such a connection to be easily established and configured using the Wireshark GUI.</p>
<p>The extcap subsystem is made of multiple extcap binaries that are automatically called by the GUI in a row. In the following chapters we will refer to them as &quot;the extcaps&quot;.</p>
<p>Extcaps may be any binary or script within the <i>extcap/wireshark</i> or <i>extcap/stratoshark</i> directories. Please note that scripts need to be executable without prefacing a script interpreter before the call.</p>
<p>WINDOWS USERS: Because of restrictions directly calling the script may not always work. In such a case, a batch file may be provided, which then in turn executes the script. Please refer to doc/extcap_example.py for more information.</p>
<p>When Wireshark launches an extcap, it automatically adds its installation path (normally <i>C:\Program Files\Wireshark\</i>) to the DLL search path so that the extcap library dependencies can be found (it is not designed to be launched by hand). This is done on purpose. There should only be extcap programs (executables, Python scripts, ...) in the extcap folder to reduce the startup time and not have Wireshark trying to execute other file types.</p> <h2>GRAMMAR ELEMENTS</h2>
<p>Grammar elements:</p>
<p>arg (options)</p>
<p>argument for CLI calling</p>
<p>number</p>
<p>Reference # of argument for other values, display order</p>
<p>call</p>
<p>Literal argument to call (--call=...)</p>
<p>display</p>
<p>Displayed name</p>
<p>default</p>
<p>Default value, in proper form for type</p>
<p>range</p>
<p>Range of valid values for UI checking (min,max) in proper form</p>
<p>type</p> <p>Argument type for UI filtering for raw, or UI type for selector:</p>
 <pre>integer
unsigned
long (may include scientific / special notation)
double
string (display a textbox)
selector (display selector table, all values as strings)
editselector (selector table which can be overridden, all values as strings)
boolean (display checkbox)
booleanflag (display checkbox)
radio (display group of radio buttons with provided values, all values as strings)
fileselect (display a dialog to select a file from the filesystem, value as string)
multicheck (display a textbox for selecting multiple options, values as strings)
table (display a table that is populated by the user, selections can be configured, values as commandlines arguments)
password (display a textbox with masked text)
timestamp (display a calendar)</pre> <p>value (options)</p>  <pre>Values for argument selection
arg     Argument # this value applies to</pre> <h2>EXAMPLES</h2>
<p>Example 1:</p>
 <pre>arg {number=0}{call=--channel}{display=Wi-Fi Channel}{type=integer}{required=true}
arg {number=1}{call=--chanflags}{display=Channel Flags}{type=radio}
arg {number=2}{call=--interface}{display=Interface}{type=selector}
value {arg=0}{range=1,11}
value {arg=1}{value=ht40p}{display=HT40+}
value {arg=1}{value=ht40m}{display=HT40-}
value {arg=1}{value=ht20}{display=HT20}
value {arg=2}{value=wlan0}{display=wlan0}</pre> <p>Example 2:</p>
 <pre>arg {number=0}{call=--usbdevice}{USB Device}{type=selector}
value {arg=0}{call=/dev/sysfs/usb/foo/123}{display=Ubertooth One sn 1234}
value {arg=0}{call=/dev/sysfs/usb/foo/456}{display=Ubertooth One sn 8901}</pre> <p>Example 3:</p>
 <pre>arg {number=0}{call=--usbdevice}{USB Device}{type=selector}
arg {number=1}{call=--server}{display=IP address for log server}{type=string}{validation=(?:\d{1,3}\.){3}\d{1,3}}
flag {failure=Permission denied opening Ubertooth device}</pre> <p>Example 4:</p>
 <pre>arg {number=0}{call=--username}{display=Username}{type=string}
arg {number=1}{call=--password}{display=Password}{type=password}</pre> <p>Example 5: timestamp</p>
 <pre>arg {number=0}{call=--start}{display=Start Time}{type=timestamp}
arg {number=1}{call=--end}{display=End Time}{type=timestamp}</pre> <p>Example 6: multicheck</p>
 <pre>arg {number=0}{call=--device}{display=Device}{type=multicheck}
value {arg=0}{value=USBDEV}{display=USB devices}{enabled=false}
value {arg=0}{value=/dev/sysfs/usb/foo/123}{display=Ubertooth One sn 1234}{parent=USBDEV}
value {arg=0}{value=/dev/sysfs/usb/foo/456}{display=Ubertooth One sn 8901}{parent=USBDEV}
value {arg=0}{value=PCIDEV}{display=PCI devices}{enabled=false}
value {arg=0}{value=/sys/devices/pci123}{display=Device 1}{parent=PCIDEV}
value {arg=0}{value=/sys/devices/pci456}{display=Device 2}{parent=PCIDEV}</pre> <h2>TABLE FIELD</h2>
<p>The &quot;table&quot; field is a bit different, in that its values can have additional configuration options. The values can either be entered manually by the user, or a list of available values can be provided using the same API as &quot;multicheck&quot;. Unlike most APIs, the value is provided using a commandline-like API, separated by spaces instead of comas. For instance, a configured &quot;myparam&quot; attribute where the user selected three values (1, 2 and 3) would receive:</p>
 <pre>--myparam &quot;1 2 3&quot;</pre> <p>If a &quot;prefix&quot; is configured to be &quot;--p&quot;, it would receive the following:</p>
 <pre>--myparam &quot;--p 1 --p 2 --p 3&quot;</pre> <p>The values selected in a table field may have specific configuration options, if &quot;configurable=true&quot; for the &quot;multicheck&quot; field. In this case, the extcap will be called again when the user presses the configuration wheel that matches a value in the table, with the additional &quot;--extcap-config-option-name &lt;option_name&gt; --extcap-config-option-value &lt;option_value&gt;&quot; with no prefix. An extcap program should respond with an additional set of arguments, which will be opened in a popup. Once those are configured, the extcap might get the following, assuming for instance that an additional &quot;param1&quot; is requested when value is 1, and &quot;param2&quot; when value is 2.</p>
 <pre>--myparam &quot;--p 1 --param1 1 --p 2 --param2 true --p 3&quot;</pre> <h2>SECURITY CONSIDERATIONS</h2>
<p>•If you’re running Wireshark as root, we can’t save you.</p>

<p>•Dumpcap retains suid/setgid and group execute permissions for users in the “wireshark” group only.</p>

<p>•Third-party capture programs run with whatever privileges they’re installed with.</p>

<p>•If an attacker can write to a system binary directory, it’s game over.</p>

<p>•You can find your local extcap directory in <i>About › Folders</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), <a href="/docs/linux/man/1-androiddump/">androiddump</a>(1), sshdig(1), sshdump(1), randpktdump(1)</p> <h2>NOTES</h2>
<p><b>Extcap</b> is feature of <b>Wireshark</b>. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p>
