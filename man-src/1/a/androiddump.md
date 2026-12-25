---
title: "androiddump(1)"
name: "androiddump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-androiddump/"
description: "androiddump – Provide interfaces to capture from Android devices"
---

<p>androiddump – Provide interfaces to capture from Android devices</p> <h2>SYNOPSIS</h2>
<p>androiddump [ --help ] [ --version ] [ --extcap-version ] [ --debug ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --adb-server-ip=&lt;IP address&gt; ] [ --adb-server-tcp-port=&lt;TCP port&gt; ] [ --logcat-text=&lt;TRUE or FALSE&gt; ] [ --bt-server-tcp-port=&lt;TCP port&gt; ] [ --bt-forward-socket=&lt;TRUE or FALSE&gt; ] [ --bt-local-ip=&lt;IP address&gt; ] [ --bt-local-tcp-port=&lt;TCP port&gt; ]</p><p>androiddump --extcap-interfaces [ --adb-server-ip=&lt;IP address&gt; ] [ --adb-server-tcp-port=&lt;TCP port&gt; ]</p><p>androiddump --extcap-interface=&lt;interface&gt; [ --extcap-dlts ]</p><p>androiddump --extcap-interface=&lt;interface&gt; [ --extcap-config ]</p><p>androiddump --extcap-interface=&lt;interface&gt; --fifo=&lt;path to file or pipe&gt; --capture</p><h2>DESCRIPTION</h2>
<p><b>Androiddump</b> is a extcap tool that provide interfaces to capture from an Android device. There are only two requirements:</p>

<p>1.You must have the Android SDK and add it to your PATH environment variable. PATH should contain directory with tools like &quot;adb&quot; and &quot;android&quot;. Android SDK for various platform are available on: <i></i> &lt;https://developer.android.com/sdk/index.html#Other&gt;</p>

<p>2.You must have permission to capture from the Android device. Some Android devices require on-screen authentication.</p>
<p>Supported interfaces:</p>

<p>1.Logcat Main (binary [&lt;=Jelly Bean] or text)</p>

<p>2.Logcat System (binary [&lt;=Jelly Bean] or text)</p>

<p>3.Logcat Events (binary [&lt;=Jelly Bean] or text)</p>

<p>4.Logcat Radio (binary [&lt;=Jelly Bean] or text)</p>

<p>5.Logcat Crash (text; from Lollipop)</p>

<p>6.Bluetooth Hcidump [&lt;=Jelly Bean]</p>

<p>7.Bluetooth Bluedroid External Parser [Kitkat]</p>

<p>8.Bluetooth BtsnoopNet [&gt;=Lollipop]</p>

<p>9.WiFi/Ethernet tcpdump [needs tcpdump on phone]</p>
<p>Please note that Androiddump will work also for FirefoxOS or other Android-based operating systems.</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Print program arguments.</p>
<p>--version</p>
<p>Print program version.</p>
<p>--extcap-version</p>
<p>Print extcapized version.</p>
<p>--debug</p>
<p>Print additional messages.</p>
<p>--extcap-interfaces</p>
<p>List available interfaces.</p>
<p>--extcap-interface=&lt;interface&gt;</p>
<p>Use specified interfaces.</p>
<p>--extcap-dlts</p>
<p>List DLTs of specified interface.</p>
<p>--extcap-config</p>
<p>List configuration options of specified interface.</p>
<p>--extcap-capture-filter=&lt;capture filter&gt;</p>
<p>The capture filter. It corresponds to the value provided via the <b>tshark -f</b> option, and the Capture Filter field next to the interfaces list in the Wireshark interface.</p>
<p><br/>
<b>Note</b></p><p>This is only respected for Wifi/Ethernet (tcpdump) capturing, not for <br/> Bluetooth or logcat.</p>
 <p>--capture</p>
<p>Start capturing from the specified interface and save it in the location specified with --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--adb-server-ip=&lt;IP address&gt;</p>
<p>Use other than default (127.0.0.1) ADB daemon’s IP address.</p>
<p>--adb-server-tcp-port=&lt;TCP port&gt;</p>
<p>Use other than default (5037) ADB daemon’s TCP port.</p>
<p>--logcat-text=&lt;TRUE or FALSE&gt;</p> <p>If TRUE then use text logcat rather then binary. This option only has an effect on Logcat interfaces. This have no effect from Lollipop where is no binary Logcat available.</p>
<p>Defaults to FALSE.</p> <p>--bt-server-tcp-port=&lt;TCP port&gt;</p> <p>Use other than default Bluetooth server TCP port on Android side. On Lollipop defaults is 8872, earlier 4330.</p> <p>--bt-forward-socket=&lt;TRUE or FALSE&gt;</p> <p>If TRUE then socket from Android side is forwarded to host side.</p>
<p>Defaults to FALSE.</p> <p>--bt-local-ip=&lt;IP address&gt;</p>
<p>Use other than default (127.0.0.1) IP address on host side for forwarded socket.</p>
<p>--bt-local-tcp-port=&lt;TCP port&gt;</p>
<p>Specify port to be used on host side for forwarded socket.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>androiddump --help</pre> <p>To see program version:</p>
 <pre>androiddump --version</pre> <p>To see interfaces:</p>
 <pre>androiddump --extcap-interfaces</pre> <p><b>Example output</b></p>
 <pre>interface {display=Android Logcat Main unknown MSM7627A}{value=android-logcat-main-MSM7627A}
interface {display=Android Logcat System unknown MSM7627A}{value=android-logcat-system-MSM7627A}
interface {display=Android Logcat Radio unknown MSM7627A}{value=android-logcat-radio-MSM7627A}
interface {display=Android Logcat Events unknown MSM7627A}{value=android-logcat-events-MSM7627A}
interface {display=Android Bluetooth Hcidump unknown MSM7627A}{value=android-bluetooth-hcidump-MSM7627A}</pre> <p>Human-readable display name of interfaces contains interface type, one of:</p>
 <pre>android-logcat-main (Android Logcat Main)
android-logcat-system (Android Logcat System)
android-logcat-radio (Android Logcat Radio)
android-logcat-events (Android Logcat Events)
android-logcat-text-main (Android Logcat Main)
android-logcat-text-system (Android Logcat System)
android-logcat-text-radio (Android Logcat Radio)
android-logcat-text-events (Android Logcat Events)
android-logcat-text-crash (Android Logcat Crash)
android-bluetooth-hcidump (Android Bluetooth Hcidump)
android-bluetooth-external-parser (Android Bluetooth External Parser)
android-bluetooth-btsnoop-net (Android Bluetooth Btsnoop Net)
android-tcpdump (Android tcpdump)</pre> <p>For tcpdump this is followed by target network device name (like eth0).</p>
<p>Then Android Device’s name if available, otherwise unknown.</p>
<p>Last part of it is DeviceID - the identificator of the device provided by Android SDK (see adb devices).</p>
<p>For example: Android Logcat Main unknown MSM7627A</p>

<p>•Android Logcat Main - user-friendly type of interface</p>

<p>•unknown - name of Android Device</p>

<p>•MSM7627A - device ID</p>
<p>To see interface DLTs:</p>
 <pre>androiddump --extcap-interface=android-bluetooth-hcidump-MSM7627A --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=99}{name=BluetoothH4}{display=Bluetooth HCI UART transport layer plus pseudo-header}</pre> <p>To see interface configuration options:</p>
 <pre>androiddump --extcap-interface=android-bluetooth-hcidump-MSM7627A --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--adb-server-ip}{display=ADB Server IP Address}{type=string}{default=127.0.0.1}
arg {number=1}{call=--adb-server-tcp-port}{display=ADB Server TCP Port}{type=integer}{range=0,65535}{default=5037}</pre> <p>To capture:</p>
 <pre>androiddump --extcap-interface=android-bluetooth-hcidump-MSM7627A --fifo=/tmp/bluetooth.pcapng --capture</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate the application.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4)</p> <h2>NOTES</h2>
<p><b>Androiddump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Michal Labedzki &lt;michal.labedzki[AT]tieto.com&gt;</p>
<p><b>Contributors</b> <br/> Roland Knall &lt;rknall[AT]gmail.com&gt;</p>
