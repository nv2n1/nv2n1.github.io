---

title: "btmon(1)"
name: "btmon"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btmon/"
description: "btmon – Bluetooth monitor"
---

<p>btmon - Bluetooth monitor</p> <h2>SYNOPSIS</h2>
<pre><code>btmon [OPTIONS ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-btmon/">btmon</a>(1) command provides access to the Bluetooth subsystem monitor infrastructure for reading HCI traces.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b><i> FILE,<b></b></i><b><b> --read</b></b><i><b> FILE</b></i></dt> 
<dd>Read traces in btsnoop format from <i>FILE</i>.</dd> 
<dt><b>-w</b><i> FILE,<b></b></i><b><b> --write</b></b><i><b> FILE</b></i></dt> 
<dd>Save traces in btsnoop format to <i>FILE</i>.</dd> 
<dt><b>-a</b><i> FILE,<b></b></i><b><b> --analyze</b></b><i><b> FILE</b></i></dt> 
<dd>Analyze traces in btsnoop format from <i>FILE</i>. It displays the devices found in the <i>FILE</i> with its packets by type. If gnuplot is installed on the system it also attempts to plot packet latency graph.</dd> 
<dt><b>-s</b><i> SOCKET,<b></b></i><b><b> --server</b></b><i><b> SOCKET</b></i></dt> 
<dd>Start monitor server socket.</dd> 
<dt><b>-p</b><i> PRIORITY,<b></b></i><b><b> --priority</b></b><i><b> PRIORITY</b></i></dt> 
<dd>Show only priority or lower for user log.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>PRIORITY</i></td> <td>NAME</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>3</b></td> <td>Error</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>4</b></td> <td>Warning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>6</b></td> <td>Information (Default)</td> </tr> <tr> <td style="border-right-style: solid;"><b>7</b></td> <td>Debug. <b>debug</b> can be used.</td> </tr>
</table> <dl> 
<dt><b>-i</b><i> NUM,<b></b></i><b><b> --index</b></b><i><b> NUM</b></i></dt> 
<dd>Show only specified controller. <i>hciNUM</i> is also acceptable. This is useful to capture the traces from the specific controller when the multiple controllers are presented.</dd> 
<dt><b>-d</b><i> TTY,<b></b></i><b><b> --tty</b></b><i><b> TTY</b></i></dt> 
<dd>Read data from <i>TTY</i>.</dd> 
<dt><b>-B</b><i> SPEED,<b></b></i><b><b> --rate</b></b><i><b> SPEED</b></i></dt> 
<dd>Set TTY speed. The default <i>SPEED</i> is 115300</dd> 
<dt><b>-V</b><i> COMPID,<b></b></i><b><b> --vendor</b></b><i><b> COMPID</b></i></dt> 
<dd>Set the default company identifier. The <i>COMPID</i> is a unique number assigned by the Bluetooth SIG to a member company and can be found/searched from the Bluetooth SIG webpage. <p>For example, Intel is 2 and Realtek is 93.</p> </dd> 
<dt><b>-M<i>,</i><b> --mgmt</b></b></dt> 
<dd>Open channel for mgmt events.</dd> 
<dt><b>-K<b>,</b><b> --kernel</b></b></dt> 
<dd>Open kmsg for kernel messages.</dd> 
<dt><b>-t<b>,</b><b> --time</b></b></dt> 
<dd>Show a time instead of time offset.</dd> 
<dt><b>-T<b>,</b><b> --date</b></b></dt> 
<dd>Show a time and date information instead of time offset.</dd> 
<dt><b>-N<b>,</b><b> --no-time</b></b></dt> 
<dd>Suppress the time offset display entirely.</dd> 
<dt><b>-S<b>,</b><b> --sco</b></b></dt> 
<dd>Dump SCO traffic in raw hex format.</dd> 
<dt><b>-A<b>,</b><b> --a2dp</b></b></dt> 
<dd>Dump A2DP stream traffic in a raw hex format.</dd> 
<dt><b>-I<b>,</b><b> --iso</b></b></dt> 
<dd>Dump ISO stream traffic in raw hex format. Required to see LE Audio isochronous data in the output.</dd> 
<dt><b>-E</b><i> IP,<b></b></i><b><b> --ellisys</b></b><i><b> IP</b></i></dt> 
<dd>Send Ellisys HCI Injection.</dd> 
<dt><b>-P<b>,</b><b> --no-pager</b></b></dt> 
<dd>Disable pager usage while reading the log file.</dd> 
<dt><b>-J</b><i> OPTIONS,<b></b></i><b><b> --jlink</b></b><i><b> OPTIONS</b></i></dt> 
<dd>Read data from RTT. Each options are comma(,) separated without spaces.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>OPTIONS</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DEVICE</b></td> <td>Required. Set the target device.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SERIALNO</b></td> <td>(Optional) Set the USB serial number. Default is <b>0</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>INTERFACE</b></td> <td>(Optional) Target interface. Default is <b>swd</b>.</td> </tr> <tr> <td style="border-right-style: solid;"><b>SPEED</b></td> <td>(Optional) Set target interface speed in kHz. Default is <b>1000</b>.</td> </tr>
</table> <dl> 
<dt><b>-R</b><i> OPTIONS,<b></b></i><b><b> --rtt</b></b><i><b> OPTIONS</b></i></dt> 
<dd>RTT control block parameters. Each options are comma(,) separated without spaces.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>OPTIONS</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ADDRESS</b></td> <td>(Optional) Address of RTT buffer. Default is <b>0x00</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AREA</b></td> <td>(Optional) Size of range to search in RTT buffer. Default is <b>0</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>NAME</b></td> <td>(Optional) Buffer name. Default is <b>btmonitor</b></td> </tr>
</table> <dl> 
<dt><b>-C</b><i> WIDTH,<b></b></i><b><b> --columns</b></b><i><b> WIDTH</b></i></dt> 
<dd>Output width if not a terminal</dd> 
<dt><b>-c</b><i> MODE,<b></b></i><b><b> --color</b></b><i><b> MODE</b></i></dt> 
<dd>Set output color. The possible <i>MODE</i> values are: <b>auto|always|never</b>. <p>Default value is <b>auto</b></p> </dd> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Show version</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show help options</dd>
</dl><h2>READING THE OUTPUT</h2>
<p>btmon output is organized as a stream of frames, each representing a single event in the Bluetooth subsystem. Understanding the output format is essential for debugging Bluetooth issues.</p> <h3>Line Prefixes</h3>
<p>Every frame begins with a single-character prefix that identifies its source and type:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Prefix</td> <td style="border-right-style: solid;">Meaning</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;</b></td> <td style="border-right-style: solid;"><b>HCI Command / Data TX</b></td> <td>Sent from host to controller (outgoing). HCI commands, ACL/SCO/ISO data transmitted to the controller.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&gt;</b></td> <td style="border-right-style: solid;"><b>HCI Event / Data RX</b></td> <td>Received from controller to host (incoming). HCI events, ACL/SCO/ISO data received from the controller.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>@</b></td> <td style="border-right-style: solid;"><b>Management traffic</b></td> <td>Management interface (MGMT) commands and events between bluetoothd and the kernel management layer.</td> </tr> <tr> <td style="border-right-style: solid;"><b>=</b></td> <td style="border-right-style: solid;"><b>System notes</b></td> <td>System-level annotations: kernel information, index changes, process log messages, and D-Bus signals.</td> </tr>
</table> <h3>HCI Traffic (<b>&lt;</b> and <b>&gt;</b>)</h3>
<p>HCI frames represent the actual communication between the host software and the Bluetooth controller hardware.</p>
<p><b>Anatomy of an HCI command line</b>:</p> 
<pre>&lt; HCI Command: Reset (0x03|0x0003) plen 0             #5 [hci0] 12:35:01.843185
│                    │    │    │          │              │  │       │
│                    │    │    │          │              │  │       └─ Timestamp
│                    │    │    │          │              │  └─ Controller
│                    │    │    │          │              └─ Frame number
│                    │    │    │          └─ Parameter length (bytes)
│                    │    │    └─ Full opcode (16-bit)
│                    │    └─ OGF|OCF (Opcode Group / Command Field)
│                    └─ Command name (human-readable)
└─ Direction: &lt; = Host to Controller (outgoing)
</pre>
<p><b>Anatomy of an HCI event line</b>:</p> 
<pre>&gt; HCI Event: Command Complete (0x0e) plen 4           #6 [hci0] 12:35:01.864922
│                              │      │                │  │       │
│                              │      │                │  │       └─ Timestamp
│                              │      │                │  └─ Controller
│                              │      │                └─ Frame number
│                              │      └─ Parameter length
│                              └─ Event code
│
└─ Direction: &gt; = Controller to Host (incoming)
</pre>
<p>The <b>&lt;</b> direction means the host is <b>sending</b> to the controller (commands and data). The <b>&gt;</b> direction means the controller is <b>sending</b> to the host (events and data). Think of it from the controller's perspective: <b>&lt;</b> is input going into the controller, <b>&gt;</b> is output coming from it.</p>
<p><b>HCI commands with parameters</b> are followed by indented detail lines:</p> 
<pre>&lt; HCI Command: LE Set Extende.. (0x08|0x0039) plen 2  #1 [hci0] 12:35:01.738352
        Extended advertising: Disabled (0x00)
        Number of sets: Disable all sets (0x00)
</pre>
<p><b>HCI event responses</b> reference the command they complete:</p> 
<pre>&gt; HCI Event: Command Complete (0x0e) plen 4           #6 [hci0] 12:35:01.864922
      Reset (0x03|0x0003) ncmd 2
        Status: Success (0x00)
</pre>
<p>Here <b>ncmd 2</b> indicates the controller can accept 2 more commands (HCI flow control). The indented body shows the command this event completes and the result status.</p>
<p><b>LE Meta Events</b> contain a subevent type:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 31           #487 [hci0] 12:36:18.974201
      LE Enhanced Connection Complete (0x0a)
        Status: Success (0x00)
        Handle: 2048
        Role: Peripheral (0x01)
        Peer address type: Public (0x00)
        Peer address: AA:BB:CC:DD:EE:FF (OUI Company)
        Connection interval: 60.00 msec (0x0030)
        Connection latency: 0 (0x0000)
        Supervision timeout: 9600 msec (0x03c0)
</pre>
<p><b>ACL Data</b> shows data plane traffic with handle and protocol decoding:</p> 
<pre>&lt; LE-ACL: Handle 2048 [66:B0:26:F1:D3:BC] [1/6] flags 0x00 dlen 16  #493 [hci0] 12:36:18.977915
│   │            │     │                   │          │         │    │    │     │
│   │            │     │                   │          │         │    │    │     └─ Timestamp
│   │            │     │                   │          │         │    │    └─ Controller
│   │            │     │                   │          │         │    └─ Frame number
│   │            │     │                   │          │         └─ Data length
│   │            │     │                   │          └─ flags
│   │            │     │                   └─ Buffer tracking (optional)
│   │            │     └─ Peer address (optional)
│   │            └─ Handle number
│   └─ Connection-type-aware label (e.g. BR-ACL, LE-ACL, BR-SCO, LE-ISO)
└─ Direction marker: '&lt;' = host-&gt;controller (TX), '&gt;' = controller-&gt;host (RX)
</pre>
<p>ACL data is automatically decoded into higher-layer protocols:</p> 
<pre>&lt; LE-ACL: Handle 2048 [2/6] flags 0x00 dlen 7  #494 [hci0] 12:36:18.978488
      ATT: Exchange MTU Request (0x02) len 2
        Client RX MTU: 517
&gt; LE-ACL: Handle 2048 flags 0x02 dlen 11       #497 [hci0] 12:36:19.000048
      SMP: Pairing Request (0x01) len 6
        IO capability: NoInputNoOutput (0x03)
        OOB data: Authentication data not present (0x00)
        Authentication requirement: Bonding, MITM, SC, No Keypresses, CT2 (0x2d)
        Max encryption key size: 16
</pre>
<h3>Management Traffic (<b>@</b>)</h3>
<p>Lines starting with <b>@</b> show management interface traffic -- the structured command/event protocol between <b>bluetoothd</b> and the kernel (see <b>doc/mgmt-protocol.rst</b>).</p>
<p><b>Anatomy of a management line</b>:</p> 
<pre>@ MGMT Command: Set Powered (0x0005) plen 1     {0x0001} [hci0] 12:35:04.033564
│                            │        │           │        │       │
│                            │        │           │        │       └─ Timestamp
│                            │        │           │        └─ Controller
│                            │        │           └─ MGMT socket ID
│                            │        └─ Parameter length
│                            └─ MGMT opcode
└─ @ = Management channel
</pre>
<p>The <b>{0x0001}</b> is the management socket identifier -- it distinguishes between multiple management clients (e.g. bluetoothd and btmgmt running simultaneously).</p>
<p><b>MGMT Open/Close</b> track when processes connect to the management channel:</p> 
<pre>@ MGMT Open: bluetoothd (privileged) version 1.23      {0x0001} 12:34:49.881936
@ MGMT Close: bluetoothd                               {0x0001} 12:35:01.866256
</pre>
<p>These show the process name, privilege level, and protocol version.</p>
<p><b>MGMT commands with parameters</b>:</p> 
<pre>@ MGMT Command: Set Powered (0x0005) plen 1     {0x0001} [hci0] 12:35:04.033564
        Powered: Enabled (0x01)
</pre>
<p><b>MGMT events</b> (responses and notifications):</p> 
<pre>@ MGMT Event: Command Complete (0x0001) plen 7  {0x0001} [hci0] 12:35:04.114789
      Set Powered (0x0005) plen 4
        Status: Success (0x00)
        Current settings: 0x004e0ac1
          Powered
          Secure Simple Pairing
</pre>
<p><b>MGMT without controller index</b> (global operations):</p> 
<pre>@ MGMT Command: Read Management Ver.. (0x0001) plen 0  {0x0001} 12:35:04.027771
@ MGMT Event: Command Complete (0x0001) plen 6         {0x0001} 12:35:04.027776
</pre>
<p>Notice there is no <b>[hci0]</b> -- these operate at the system level, not on a specific controller.</p> <h3>System Notes (<b>=</b>)</h3>
<p>Lines starting with <b>=</b> are system-level annotations injected by the kernel or by processes via the monitor channel. They are <b>not</b> HCI or MGMT protocol traffic.</p>
<p><b>Kernel information</b> (shown at startup):</p> 
<pre>= Note: Linux version 6.16.0-rc6-0903 (x86_64)                  12:34:49.881926
= Note: Bluetooth subsystem version 2.22                        12:34:49.881930
</pre>
<p><b>Index lifecycle</b> (controller added/removed/opened/closed):</p> 
<pre>= New Index: 00:11:22:33:44:55 (Primary,USB,hci0)        [hci0] 12:34:49.881932
= Open Index: 00:11:22:33:44:55                          [hci0] 12:34:49.881933
= Index Info: 00:11:22:33:44:55 (OUI Company)              [hci0] 12:34:49.881934
= Close Index: 00:11:22:33:44:55                         [hci0] 12:35:01.865125
</pre>
<ul> <li><b>New Index</b> -- a controller was registered with the kernel</li> <li><b>Open Index</b> -- a controller was activated</li> <li><b>Index Info</b> -- controller vendor information</li> <li><b>Close Index</b> -- a controller was deactivated</li>
</ul><p><b>Process log messages</b> (debug output from bluetoothd and other daemons):</p> 
<pre>= bluetoothd: src/adapter.c:connected_callback() hci0 devic..   12:36:18.975307
  │           │                                                  │
  │           │                                                  └─ Timestamp
  │           └─ Source file, function, and message (may be truncated)
  └─ Process name
</pre>
<p>These appear when <b>bluetoothd</b> is running with debug enabled (<b>-d</b>) or when a process writes to the kernel logging channel. They show the source file path, function name, and a log message -- invaluable for correlating daemon-internal decisions with the HCI traffic around them.</p>
<p><b>D-Bus activity</b> (signals and method calls):</p> 
<pre>= bluetoothd: [:1.21220:method_call] &gt; org.freedesktop.DBus..   12:34:53.912508
= bluetoothd: [:1.21220:method_return] &lt; [#5]                   12:34:53.912546
= bluetoothd: [signal] org.freedesktop.DBus.ObjectManager.I..   12:36:18.975691
</pre>
<p>The format is <b>[bus_name:message_type]</b> followed by <b>&gt;</b> (outgoing) or <b>&lt;</b> (incoming). Note that <b>&gt;</b> and <b>&lt;</b> within D-Bus system notes indicate D-Bus message direction, not HCI direction.</p> <h3>Right-Side Metadata</h3>
<p>Every line has metadata right-aligned at the end. The exact fields depend on the line type:</p> 
<pre>┌─ Main content (left-aligned, variable width)
│                                        ┌─ Frame # ─┐ ┌Controller┐ ┌─ Timestamp ─┐
│                                        │            │ │          │ │              │
&lt; HCI Command: Reset (0x03|0x0003) plen 0             #5 [hci0] 12:35:01.843185
&gt; HCI Event: Command Complete (0x0e) plen 4           #6 [hci0] 12:35:01.864922
@ MGMT Command: Set Powered (0x0005) plen 1     {0x0001} [hci0] 12:35:04.033564
= Note: Linux version 6.16.0-rc6-0903 (x86_64)                  12:34:49.881926
= Open Index: 00:11:22:33:44:55                          [hci0] 12:34:49.881933
</pre>
<p><b>Frame number</b> (<b>#N</b>): Sequential counter for HCI frames only. Useful for identifying specific packets in a trace. Only HCI traffic (<b>&lt;</b> and <b>&gt;</b>) gets frame numbers -- MGMT (<b>@</b>) and system notes (<b>=</b>) do not.</p>
<p><b>Controller</b> (<b>[hciN]</b>): Identifies which Bluetooth controller the frame belongs to. Absent for global operations (kernel notes, MGMT commands without a controller index).</p>
<p><b>MGMT socket ID</b> (<b>{0xNNNN}</b>): Shown on <b>@</b> lines instead of frame numbers. Identifies which management socket (process) sent the command.</p>
<p><b>Timestamp</b>: Always the rightmost field. The format depends on the command-line option used:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">Format</td> <td>Example</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>(default)</i></td> <td style="border-right-style: solid;">Seconds since trace start</td> <td><b>0.881932</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>-t</b></td> <td style="border-right-style: solid;">Time of day (HH:MM:SS.usec)</td> <td><b>12:35:01.843185</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>-T</b></td> <td style="border-right-style: solid;">Full date and time</td> <td><b>2026-01-13 12:34:49.881926</b></td> </tr>
</table> <h3>Indented Detail Lines</h3>
<p>Lines indented below a frame header contain the decoded payload of that frame. The indentation level indicates the protocol layer:</p> <ul> <li><b>First level</b> (6 spaces): direct payload of the HCI/MGMT frame</li> <li><b>Second level</b> (8 spaces): decoded fields within the payload</li> <li><b>Third level</b> (10+ spaces): nested protocol data (e.g. L2CAP inside ACL, ATT inside L2CAP)</li>
</ul><p>Example of protocol layering in ACL data:</p> 
<pre>&gt; ACL: Handle 2048 flags 0x02 dlen 11       #497 [hci0] 12:36:19.000048
      SMP: Pairing Request (0x01) len 6                          ← L2CAP/SMP layer
        IO capability: NoInputNoOutput (0x03)                    ← SMP fields
        OOB data: Authentication data not present (0x00)
        Authentication requirement: Bonding, MITM, SC (0x2d)
        Max encryption key size: 16
</pre>
<h3>Timestamp Notes</h3>
<p>When reading btsnoop files with <b>-t</b> or <b>-T</b>, timestamps reflect the wall-clock time recorded in the btsnoop file. The precision depends on the source:</p> <ul> <li><b>Live capture</b> (<b>btmon</b> monitor channel): Microsecond precision from the kernel.</li> <li><b>btsnoop files</b>: The btsnoop format stores timestamps as microseconds since epoch, so full microsecond precision is preserved. Trailing zeros in the display (e.g., <b>14:38:46.589000</b>) indicate the original capture source had millisecond granularity.</li>
</ul><p>The default timestamp mode shows seconds elapsed since the first packet in the trace, which is useful for measuring intervals between events without needing to know the absolute time.</p> <h3>Frame Numbers vs Line Numbers</h3>
<p>btmon assigns sequential <b>frame numbers</b> (<b>#N</b>) to HCI packets. These are stable identifiers for specific packets regardless of output formatting. However, when processing btmon text output with tools like <b>grep</b> or <b>sed</b>, the relevant unit is <b>line numbers</b> in the output file. The two are unrelated:</p> <ul> <li>A single frame may produce many output lines (header + decoded fields).</li> <li>Frame numbers only apply to HCI traffic (<b>&lt;</b> and <b>&gt;</b>). MGMT (<b>@</b>) and system notes (<b>=</b>) do not have frame numbers.</li> <li>When referencing specific packets, prefer frame numbers (<b>#487</b>) over line numbers, as frame numbers are stable across different terminal widths and formatting options.</li>
</ul><h3>Practical Reading Guide</h3>
<p><b>Typical command-response pair</b>:</p> 
<pre>&lt; HCI Command: Read BD ADDR (0x04|0x0009) plen 0     #13 [hci0] 12:35:04.057866
&gt; HCI Event: Command Complete (0x0e) plen 10         #14 [hci0] 12:35:04.058750
      Read BD ADDR (0x04|0x0009) ncmd 1
        Status: Success (0x00)
        Address: 00:11:22:33:44:55 (OUI Company)
</pre>
<p>Read this as: Frame #13, the host asked the controller for its Bluetooth address. Frame #14, the controller replied with success and the address <b>00:11:22:33:44:55</b>. The response arrived ~0.9ms later.</p>
<p><b>Typical MGMT flow showing relation to HCI</b>:</p> 
<pre>@ MGMT Command: Set Powered (0x0005) plen 1     {0x0001} [hci0] 12:35:04.033564
        Powered: Enabled (0x01)
&lt; HCI Command: Reset (0x03|0x0003) plen 0             #7 [hci0] 12:35:04.033907
&gt; HCI Event: Command Complete (0x0e) plen 4           #8 [hci0] 12:35:04.055753
      Reset (0x03|0x0003) ncmd 2
        Status: Success (0x00)
  ... (more HCI commands to configure the controller) ...
@ MGMT Event: Command Complete (0x0001) plen 7  {0x0001} [hci0] 12:35:04.114789
      Set Powered (0x0005) plen 4
        Status: Success (0x00)
</pre>
<p>Read this as: bluetoothd sent <b>Set Powered</b> via MGMT. The kernel translated this into a sequence of HCI commands (Reset, then configuration). After all HCI commands completed, the kernel sent the MGMT Command Complete event back to bluetoothd.</p>
<p><b>Connection establishment flow</b>:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 31           #487 [hci0] 12:36:18.974201
      LE Enhanced Connection Complete (0x0a)
        Status: Success (0x00)
        Handle: 2048
        Role: Peripheral (0x01)
        Peer address: AA:BB:CC:DD:EE:FF (OUI Company)
@ MGMT Event: Device Connec.. (0x000b) plen 13  {0x0001} [hci0] 12:36:18.974319
= bluetoothd: src/adapter.c:connected_callback() hci0 devic..   12:36:18.975307
&lt; ACL: Handle 2048 [1.. flags 0x00 dlen 16  #493 [hci0] 12:36:18.977915
      LE L2CAP: Connection Parameter Update Request (0x12) ident 1 len 8
&lt; ACL: Handle 2048 [2/6] flags 0x00 dlen 7  #494 [hci0] 12:36:18.978488
      ATT: Exchange MTU Request (0x02) len 2
        Client RX MTU: 517
</pre>
<p>Read this as: The controller reported a new LE connection (HCI event). The kernel forwarded this as a MGMT Device Connected event. bluetoothd logged its <b>connected_callback()</b>. Then data exchange began -- an L2CAP parameter update and ATT MTU negotiation over the new ACL connection.</p> <h2>ANALYZE MODE</h2>
<p>The <b>-a</b> (<b>--analyze</b>) option reads a btsnoop file and produces a statistical summary instead of the full decoded trace.</p> <h3>Usage</h3> 
<pre>$ btmon -a hcidump.log
</pre>
<h3>Output Contents</h3>
<p>Analyze mode reports, for each controller found in the trace:</p> <ul> <li><b>Packet counts</b>: Total HCI packets broken down by type (commands, events, ACL, SCO, ISO, vendor diagnostics, system notes, user logs, control messages).</li> <li><b>Per-connection statistics</b>: For each connection handle found:</li>
</ul> <ul> <li>Connection type (BR-ACL, LE-ACL, BR-SCO, BR-ESCO, LE-ISO)</li> <li>Device address</li> <li>TX and RX packet counts and completion counts</li> <li>Latency statistics (min, max, median) in milliseconds</li> <li>Packet size statistics (min, max, average) in octets</li> <li>Throughput estimate in Kb/s</li>
</ul>
<ul> <li><b>Per-channel statistics</b>: For each L2CAP channel within a connection, the same packet/latency/size statistics.</li> <li></li>
</ul> <dl> 
<dt><b><b>Latency plots</b>: If <b>gnuplot</b> is installed, ASCII-art latency</b></dt> 
<dd>distribution plots are rendered in the terminal.</dd>
</dl>
<h2>PROTOCOL ERROR CODES</h2>
<p>btmon automatically decodes error codes from multiple protocol layers. This section provides a reference for interpreting errors seen across ATT, SMP, and L2CAP layers.</p> <h3>ATT Error Codes</h3>
<p>ATT errors appear in <b>Error Response (0x01)</b> PDUs. Beyond the GATT discovery context (where <b>Attribute Not Found</b> is normal), these errors indicate real problems:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Error</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Invalid Handle</td> <td>Client used a handle that does not exist</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Read Not Permitted</td> <td>Characteristic does not allow reads</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Write Not Permitted</td> <td>Characteristic does not allow writes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Authentication Insufficient</td> <td>Operation requires an authenticated (MITM-protected) bond. Triggers SMP pairing if not yet bonded.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td style="border-right-style: solid;">Request Not Supported</td> <td>Server does not support this ATT operation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td style="border-right-style: solid;">Invalid Offset</td> <td>Read/write blob offset exceeds attribute length</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Authorization Insufficient</td> <td>Server requires additional authorization</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x09</td> <td style="border-right-style: solid;">Prepare Queue Full</td> <td>Too many prepared writes queued</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0a</td> <td style="border-right-style: solid;">Attribute Not Found</td> <td>No attributes in requested range. Normal termination for GATT discovery procedures.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0b</td> <td style="border-right-style: solid;">Attribute Not Long</td> <td>Attribute cannot be read with Read Blob</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0c</td> <td style="border-right-style: solid;">Insufficient Encryption Key Size</td> <td>Encryption key is too short</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0d</td> <td style="border-right-style: solid;">Invalid Attribute Value Length</td> <td>Write value length is incorrect for this attribute</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0e</td> <td style="border-right-style: solid;">Unlikely Error</td> <td>Generic unlikely error</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0f</td> <td style="border-right-style: solid;">Insufficient Encryption</td> <td>Link is not encrypted. Triggers encryption setup.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x10</td> <td style="border-right-style: solid;">Unsupported Group Type</td> <td>Attribute type is not a valid grouping type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x11</td> <td style="border-right-style: solid;">Insufficient Resources</td> <td>Server out of resources</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x12</td> <td style="border-right-style: solid;">Value Not Allowed</td> <td>Value is not within permitted range</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x80-0x9f</td> <td style="border-right-style: solid;">Application Error</td> <td>Application-specific error; meaning depends on the profile/service. ASCS uses these for ASE-specific errors.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0xfc</td> <td style="border-right-style: solid;">Write Request Rejected</td> <td>Write rejected (CSIP, ASCS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0xfd</td> <td style="border-right-style: solid;">CCC Descriptor Improperly Configured</td> <td>CCC must be enabled before certain operations</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0xfe</td> <td style="border-right-style: solid;">Procedure Already in Progress</td> <td>Another procedure is already running</td> </tr> <tr> <td style="border-right-style: solid;">0xff</td> <td style="border-right-style: solid;">Out of Range</td> <td>Value is outside valid range</td> </tr>
</table> <h3>L2CAP Connection Response Results</h3>
<p>L2CAP Connection Response and LE Connection Response include a result code:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Result</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0000</td> <td style="border-right-style: solid;">Connection successful</td> <td>Channel established normally</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0001</td> <td style="border-right-style: solid;">Connection pending</td> <td>Connection in progress (BR/EDR only)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0002</td> <td style="border-right-style: solid;">Connection refused - PSM not supported</td> <td>Remote does not have a server for this protocol</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0003</td> <td style="border-right-style: solid;">Connection refused - security block</td> <td>Security requirements not met</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0004</td> <td style="border-right-style: solid;">Connection refused - no resources</td> <td>Remote ran out of channel resources</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0005</td> <td style="border-right-style: solid;">Connection refused - invalid Source CID</td> <td>Source CID is invalid or already in use</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0006</td> <td style="border-right-style: solid;">Connection refused - Source CID already allocated</td> <td>CID collision</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0007</td> <td style="border-right-style: solid;">Connection refused - unacceptable parameters</td> <td>LE credit-based: MTU, MPS, or credits unacceptable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0008</td> <td style="border-right-style: solid;">Connection refused - invalid parameters</td> <td>Parameter values are invalid</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0009</td> <td style="border-right-style: solid;">Connection refused - insufficient authentication</td> <td>Not authenticated</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000a</td> <td style="border-right-style: solid;">Connection refused - insufficient authorization</td> <td>Not authorized</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000b</td> <td style="border-right-style: solid;">Connection refused - insufficient encryption key size</td> <td>Encryption key too short</td> </tr> <tr> <td style="border-right-style: solid;">0x000c</td> <td style="border-right-style: solid;">Connection refused - insufficient encryption</td> <td>Link not encrypted</td> </tr>
</table> <h3>Automating Error Detection</h3>
<p><b>Find all ATT errors</b> (excluding normal discovery termination):</p> 
<pre>grep -n &quot;Error Response&quot; output.txt
</pre>
<p>Then check whether each error is <b>Attribute Not Found (0x0a)</b> within a discovery sequence (normal) or a different error code (problem).</p>
<p><b>Find all authentication/encryption related errors</b>:</p> 
<pre>grep -n &quot;Authentication Insufficient\|Insufficient Encryption\|Insufficient Security\|security block&quot; output.txt
</pre>
<p>These indicate the link needs pairing or encryption. Check whether SMP pairing follows.</p>
<p><b>Find all L2CAP channel rejections</b>:</p> 
<pre>grep -n &quot;Connection refused&quot; output.txt
</pre>
<p><b>Cross-layer error correlation</b>:</p>
<p>Errors often cascade across layers. Common patterns:</p> <dl> 
<dt>1.</dt> 
<dd>ATT <b>Insufficient Encryption</b> (0x0f) → triggers HCI <b>LE Start Encryption</b> → <b>Encryption Change</b> success → ATT operation retried</dd> 
<dt>2.</dt> 
<dd>ATT <b>Authentication Insufficient</b> (0x05) → triggers SMP <b>Pairing Request</b> → pairing completes → ATT operation retried</dd> 
<dt>3.</dt> 
<dd>SMP <b>Pairing Failed</b> → <b>Disconnect Complete</b> with reason <b>Authentication Failure (0x05)</b></dd> 
<dt>4.</dt> 
<dd>L2CAP <b>Connection refused - security block</b> → triggers SMP pairing</dd>
</dl> <h2>HCI INITIALIZATION SEQUENCE</h2>
<p>Every btsnoop trace that captures controller startup begins with a dense block of HCI commands and events. This is the kernel's Bluetooth subsystem initializing the controller through a multi-stage sequence defined in <b>net/bluetooth/hci_sync.c</b>. Understanding this sequence helps distinguish normal initialization traffic from application-level issues.</p> <h3>Overview</h3>
<p>The kernel initializes a Bluetooth controller in four stages after opening the HCI device. Each stage sends a batch of HCI commands and waits for their completion before proceeding to the next. The full call chain is:</p> 
<pre>hci_power_on_sync
  └─ hci_dev_open_sync
       └─ hci_dev_init_sync
            ├─ hci_dev_setup_sync     (driver setup + quirks)
            └─ hci_init_sync
                 ├─ Stage 1: Reset + identity
                 ├─ Stage 2: Capabilities + buffer sizes
                 ├─ Stage 3: Event masks + policy
                 └─ Stage 4: Final configuration
</pre>
<p>After all four stages complete, a post-init phase (<b>hci_powered_update_sync</b>) configures runtime parameters like SSP, advertising, and scan settings.</p>
<p>For unconfigured devices (e.g. controllers that need firmware or a BD address programmed), only a minimal <b>Stage 0</b> runs to identify the hardware.</p> <h3>Stage 0: Reset and Basic Identity (Unconfigured Only)</h3>
<p>This stage runs only for unconfigured controllers that need setup before full initialization.</p>
<p><b>Commands sent:</b></p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Reset</b></td> <td>Reset the controller (skipped if <b>RESET_ON_CLOSE</b> quirk)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Version_Information</b></td> <td>Read hardware/firmware version</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Read_BD_ADDR</b></td> <td>Read the controller's Bluetooth address</td> </tr>
</table> <h3>Stage 1: Reset and Read Local Features</h3>
<p>Resets the controller and reads core identity and capability information.</p>
<p><b>Commands sent:</b></p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Reset</b></td> <td>Reset the controller</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Supported_Features</b></td> <td>Read LMP feature bitmask (BR/EDR, LE, SSP, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Version_Information</b></td> <td>Read HCI version, LMP version, manufacturer</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Read_BD_ADDR</b></td> <td>Read the public Bluetooth address</td> </tr>
</table> <h3>Stage 2: Read Capabilities and Setup</h3>
<p>Reads detailed capabilities, enables core features, and reads buffer sizes. This stage has three phases: common commands, BR/EDR-specific commands, and LE-specific commands.</p> <h3>Common Commands</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Supported_Commands</b></td> <td>Read the supported command bitmask (HCI 1.2+)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Simple_Pairing_Mode</b> (enable)</td> <td>Enable SSP if supported and configured</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Extended_Inquiry_Response</b> (clear)</td> <td>Clear EIR data when SSP is disabled</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Inquiry_Mode</b></td> <td>Set inquiry mode (RSSI or Extended, based on features)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Inquiry_Response_Transmit_Power_Level</b></td> <td>Read inquiry TX power if supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Extended_Features</b> (page 1)</td> <td>Read extended feature page 1 (SSP host, LE host, etc.)</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Write_Authentication_Enable</b></td> <td>Sync authentication state with <b>LINK_SECURITY</b> flag</td> </tr>
</table> <h3>BR/EDR Commands (if BR/EDR capable)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Buffer_Size</b></td> <td>Read ACL/SCO buffer sizes and count</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Class_of_Device</b></td> <td>Read current device class</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Name</b></td> <td>Read the stored local name</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Voice_Setting</b></td> <td>Read SCO voice setting (if supported)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Number_of_Supported_IAC</b></td> <td>Read number of supported inquiry access codes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Current_IAC_LAP</b></td> <td>Read current IAC LAP values</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Set_Event_Filter</b> (clear all)</td> <td>Clear any stored event filters</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Connection_Accept_Timeout</b></td> <td>Set connection accept timeout (~20 seconds)</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Write_Synchronous_Flow_Control_Enable</b></td> <td>Enable SCO flow control if supported</td> </tr>
</table> <h3>LE Commands (if LE capable)</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Local_Supported_Features</b></td> <td>Read LE feature bitmask</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_All_Local_Supported_Features</b></td> <td>Read extended LE features (if supported)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Buffer_Size</b> [v2] or [v1]</td> <td>Read LE ACL (and ISO) buffer sizes; v2 used when ISO capable</td> </tr> <tr> <td style="border-right-style: solid;"><b>LE_Read_Supported_States</b></td> <td>Read the LE state combination table</td> </tr>
</table> <h3>Stage 3: Event Masks, Link Policy, and Features</h3>
<p>Configures which events the controller should report, sets link policy, and reads extended feature pages. This is the longest stage.</p> <h3>Event Masks and Link Policy</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Set_Event_Mask</b></td> <td>Configure the main event mask based on controller capabilities</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Stored_Link_Key</b></td> <td>Read all stored link keys</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Default_Link_Policy_Settings</b></td> <td>Enable role switch, hold, sniff, park based on LMP features</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Page_Scan_Activity</b></td> <td>Read page scan interval and window</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Default_Erroneous_Data_Reporting</b></td> <td>Read error data reporting state (for wideband speech)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Page_Scan_Type</b></td> <td>Read page scan type (standard or interlaced)</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Read_Local_Extended_Features</b> (pages 2..N)</td> <td>Read all remaining extended feature pages</td> </tr>
</table>
<p><b>Event mask details:</b> For dual-mode controllers the kernel enables events for inquiry results (RSSI and extended), SSP (IO capability, user confirmation, passkey), synchronous connections, sniff subrating, encryption refresh, link supervision, and LE meta-events. For LE-only controllers a minimal mask covers only command completion, hardware errors, disconnection, and encryption changes.</p> <h3>LE Event Mask and Capabilities</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Set_Event_Mask</b></td> <td>Configure which LE sub-events are reported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Advertising_Channel_Tx_Power</b></td> <td>Read advertising TX power (legacy advertising only)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Transmit_Power</b></td> <td>Read min/max transmit power range</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Accept_List_Size</b></td> <td>Read filter accept list capacity</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Clear_Accept_List</b></td> <td>Clear the filter accept list</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Resolving_List_Size</b></td> <td>Read resolving list capacity (LL Privacy)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Clear_Resolving_List</b></td> <td>Clear the resolving list</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Set_Resolvable_Private_Address_Timeout</b></td> <td>Set RPA rotation timeout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Maximum_Data_Length</b></td> <td>Read max TX/RX octets and time (Data Length Extension)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Suggested_Default_Data_Length</b></td> <td>Read current default data length</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Read_Number_of_Supported_Advertising_Sets</b></td> <td>Read extended advertising set capacity</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_LE_Host_Supported</b></td> <td>Notify controller of host LE support (dual-mode only)</td> </tr> <tr> <td style="border-right-style: solid;"><b>LE_Set_Host_Feature</b></td> <td>Enable CIS Central (bit 32) and/or Channel Sounding (bit 47)</td> </tr>
</table>
<p><b>LE event mask details:</b> The kernel enables LE sub-events based on features: connection complete (enhanced if available), advertising reports (extended if available), long term key request, connection parameter request, data length change, PHY update, channel selection algorithm, periodic advertising events, CIS established/request (if CIS capable), BIG create/sync/info (if BIS capable), and channel sounding events (if CS capable).</p> <h3>Stage 4: Final Configuration</h3>
<p>Performs final setup: deletes stale keys, sets event mask page 2, reads codec information, enables Secure Connections, and configures LE data length and PHY defaults.</p> <h3>Keys, Codecs, and Secure Connections</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Delete_Stored_Link_Key</b> (all)</td> <td>Delete all stored link keys from controller</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Set_Event_Mask_Page_2</b></td> <td>Enable page 2 events (authenticated payload timeout, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Supported_Codecs</b> [v2] or [v1]</td> <td>Read supported codec IDs; v2 includes transport type info</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Local_Pairing_Options</b></td> <td>Read default pairing options (max encryption key size)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Get_MWS_Transport_Layer_Configuration</b></td> <td>Read MWS coexistence config if supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Read_Synchronization_Train_Parameters</b></td> <td>Read sync train params (Connectionless Peripheral Broadcast)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Secure_Connections_Support</b> (enable)</td> <td>Enable Secure Connections if SSP active</td> </tr> <tr> <td style="border-right-style: solid;"><b>HCI_Write_Default_Erroneous_Data_Reporting</b></td> <td>Enable/disable based on wideband speech setting</td> </tr>
</table> <h3>LE Data Length and PHY Defaults</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HCI Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>LE_Write_Suggested_Default_Data_Length</b></td> <td>Set default TX octets/time for new connections</td> </tr> <tr> <td style="border-right-style: solid;"><b>LE_Set_Default_PHY</b></td> <td>Set preferred PHY (1M always; 2M and Coded if supported)</td> </tr>
</table> <h3>Post-Initialization</h3>
<p>After the four stages complete, <b>hci_powered_update_sync</b> runs to apply runtime configuration:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Simple_Pairing_Mode</b></td> <td>Re-enable SSP + Secure Connections if configured</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_LE_Host_Supported</b></td> <td>Sync LE host support state</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">LE advertising setup</td> <td>Configure advertising parameters and data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>HCI_Write_Authentication_Enable</b></td> <td>Sync authentication enable state</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Scan/class/name/EIR updates</td> <td>Configure page scan, device class, local name, EIR data</td> </tr> <tr> <td style="border-right-style: solid;"><b>LE_Set_Random_Address</b></td> <td>Set static random address if no public address</td> </tr>
</table> <h3>Reading the Init Sequence in a Trace</h3>
<p>When examining a btsnoop trace, the initialization block is the first thing after the controller is opened. A typical dual-mode controller trace starts with:</p> 
<pre>&lt; HCI Command: Reset
&gt; HCI Event: Command Complete (Reset)
&lt; HCI Command: Read Local Supported Features
&gt; HCI Event: Command Complete (Read Local Supported Features)
&lt; HCI Command: Read Local Version Information
&gt; HCI Event: Command Complete (Read Local Version Information)
&lt; HCI Command: Read BD ADDR
&gt; HCI Event: Command Complete (Read BD ADDR)
... [Stage 2-4 commands follow]
</pre>
<p><b>Key things to look for:</b></p> <ul> <li><b>Missing commands</b>: If expected commands are absent, the controller may not support the corresponding feature. For example, no <b>LE_Read_Buffer_Size</b> means the controller is BR/EDR only.</li> <li><b>Command failures</b>: A <b>Status</b> other than <b>0x00</b> in a Command Complete event during init usually indicates a broken controller or unsupported feature. The kernel handles most gracefully, but persistent errors may prevent the adapter from functioning.</li> <li><b>Buffer sizes</b>: The values returned by <b>Read_Buffer_Size</b> and <b>LE_Read_Buffer_Size</b> determine how many in-flight packets the controller can hold. Small buffer counts can cause throughput issues.</li> <li><b>Feature bits</b>: The <b>Read_Local_Supported_Features</b> response reveals what the controller supports (LE, SSP, eSCO, etc.). Cross reference with the commands that follow — the kernel only sends commands for features the controller reports supporting.</li> <li><b>Event mask</b>: The <b>Set_Event_Mask</b> command shows exactly which events the host wants to receive. If an expected event never appears in the trace, check whether it was enabled in the mask.</li> <li><b>LE-only controllers</b>: These skip all BR/EDR commands (<b>Read_Buffer_Size</b>, <b>Read_Local_Name</b>, link policy, etc.) and use a minimal event mask. The trace will be noticeably shorter.</li> <li><b>Vendor commands</b>: Some controllers (Intel, Broadcom, Qualcomm, Realtek, MediaTek) insert vendor-specific HCI commands between stages for firmware download, configuration, or patch application. These appear as opcode groups <b>0x3F</b> (vendor) and are driver-specific.</li>
</ul><h2>CONNECTION TRACKING</h2>
<p>HCI uses <b>connection handles</b> (16-bit integers) to identify individual connections. Understanding how handles map to devices is essential for reading traces.</p> <h3>Handle Types</h3>
<p>Different connection types use different handle ranges, but these ranges are controller-specific and not standardized. The connection type can be determined by looking at the event that created the handle:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td style="border-right-style: solid;">Creation Event</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BR/EDR ACL</td> <td style="border-right-style: solid;">Connection Complete</td> <td>Classic Bluetooth data connection</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">LE ACL</td> <td style="border-right-style: solid;">LE (Enhanced) Connection Complete</td> <td>Low Energy data connection</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CIS</td> <td style="border-right-style: solid;">LE CIS Established</td> <td>Connected Isochronous Stream (LE Audio)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BIS</td> <td style="border-right-style: solid;">LE BIG Complete</td> <td>Broadcast Isochronous Stream (LE Audio)</td> </tr> <tr> <td style="border-right-style: solid;">SCO/eSCO</td> <td style="border-right-style: solid;">Synchronous Connection Complete</td> <td>Voice/audio synchronous connection (classic)</td> </tr>
</table>
<p>A single device may have multiple handles simultaneously. For example, an LE Audio device will have an LE ACL handle for control traffic and one or more CIS handles for audio streams. The <b>LE CIS Established</b> event includes the ACL connection handle that the CIS is associated with.</p> <h3>Controller Buffer Tracking</h3>
<p>Buffer tracking may show a indicator in square brackets:</p> 
<pre>&lt; ACL: Handle 2048 [1/6] flags 0x00 dlen 16
</pre>
<p>The <b>[1/6]</b> means this is buffer slot 1 of 6 available controller ACL buffers. This reflects the host-side HCI flow control: the host tracks how many buffers the controller has available and shows the current usage. When the controller sends <b>Number of Completed Packets</b> events, buffers are freed and the count decreases.</p> <h2>HCI ERROR AND DISCONNECT REASON CODES</h2>
<p>HCI status and disconnect reason codes use the same code space. These appear in <b>Status:</b> and <b>Reason:</b> fields throughout the trace. btmon decodes them automatically, but the hex values are useful for searching and filtering.</p> <h3>Common Disconnect Reasons</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Name</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Authentication Failure</td> <td>Pairing or encryption setup failed. Key may be stale or devices have mismatched security databases.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Connection Timeout</td> <td>The supervision timer expired. The remote device moved out of range or stopped responding. This is an RF link loss.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x13</td> <td style="border-right-style: solid;">Remote User Terminated Connection</td> <td>The remote device intentionally disconnected. This is the normal graceful disconnect.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x14</td> <td style="border-right-style: solid;">Remote Device Terminated due to Low Resources</td> <td>The remote device ran out of resources (memory, connection slots).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x15</td> <td style="border-right-style: solid;">Remote Device Terminated due to Power Off</td> <td>The remote device is powering down.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x16</td> <td style="border-right-style: solid;">Connection Terminated By Local Host</td> <td>The local BlueZ stack intentionally disconnected. Normal when bluetoothd initiates disconnect.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x1f</td> <td style="border-right-style: solid;">Unspecified Error</td> <td>Generic error. Often indicates a firmware issue.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x22</td> <td style="border-right-style: solid;">LMP/LL Response Timeout</td> <td>Link layer procedure timed out. The remote device stopped responding to LL control PDUs.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x28</td> <td style="border-right-style: solid;">Instant Passed</td> <td>A timing-critical operation missed its deadline. Often seen with connection parameter updates.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x2f</td> <td style="border-right-style: solid;">Insufficient Security</td> <td>The required security level (encryption, MITM protection) was not met.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x3b</td> <td style="border-right-style: solid;">Unacceptable Connection Parameters</td> <td>The remote rejected a connection parameter update.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x3d</td> <td style="border-right-style: solid;">Connection Terminated due to MIC Failure</td> <td>Encryption integrity check failed. Possible key mismatch or corruption.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x3e</td> <td style="border-right-style: solid;">Connection Failed to be Established</td> <td>Connection attempt failed entirely (e.g., the remote device did not respond to connection requests).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x3f</td> <td style="border-right-style: solid;">MAC Connection Failed</td> <td>MAC-level connection failure.</td> </tr> <tr> <td style="border-right-style: solid;">0x44</td> <td style="border-right-style: solid;">Operation Cancelled by Host</td> <td>The host cancelled the operation before it completed.</td> </tr>
</table> <h3>Full Error Code Table</h3>
<p>The complete set of HCI error codes (0x00-0x45) is defined in the Bluetooth Core Specification, Volume 1, Part F. btmon decodes all of them automatically in <b>Status:</b> and <b>Reason:</b> fields. The source mapping is in <b>monitor/packet.c</b> (<b>error2str_table</b>).</p> <h2>RECONSTRUCTING A GATT DATABASE FROM SNOOP TRACES</h2>
<p>A btsnoop trace contains the complete ATT protocol exchange used by GATT clients and servers to discover each other's services. By reading the discovery requests and responses, it is possible to reconstruct the full GATT database of a remote device -- even without access to the device itself.</p>
<p>This section explains the GATT discovery procedure and how each ATT operation appears in <b>btmon</b> output.</p> <h3>Overview of GATT Discovery</h3>
<p>GATT discovery is a multi-phase process where a client queries the server's attribute database using ATT protocol operations. The phases are:</p> <dl> 
<dt>1.</dt> 
<dd><b>Primary Service Discovery</b> -- Find all primary services and their handle ranges.</dd> 
<dt>2.</dt> 
<dd><b>Secondary Service Discovery</b> -- Find any secondary (included-only) services.</dd> 
<dt>3.</dt> 
<dd><b>Included Service Discovery</b> -- Find which services include other services.</dd> 
<dt>4.</dt> 
<dd><b>Characteristic Discovery</b> -- Find all characteristics within each service.</dd> 
<dt>5.</dt> 
<dd><b>Descriptor Discovery</b> -- Find all descriptors for each characteristic.</dd> 
<dt>6.</dt> 
<dd><b>Characteristic Value Reading</b> -- Read the values of readable characteristics.</dd>
</dl><p>Each phase uses a specific ATT operation and produces a request/response pattern in the trace. The client repeats each request with advancing handle ranges until the server responds with <b>Attribute Not Found</b>, indicating the end of that phase.</p> <h3>Phase 1: Primary Service Discovery (Read By Group Type)</h3>
<p>The client discovers primary services using <b>Read By Group Type</b> <b>Request</b> with the <b>Primary Service</b> UUID (0x2800) as the group type.</p>
<p><b>Request</b>:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 11       #516 [hci0] 0.124726
      ATT: Read By Group Type Request (0x10) len 6
        Handle range: 0x0001-0xffff
        Attribute group type: Primary Service (0x2800)
</pre>
<p>The first request always starts at handle 0x0001 and searches through 0xffff (the entire handle space).</p>
<p><b>Response</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 42       #523 [hci0] 0.240151
      ATT: Read By Group Type Response (0x11) len 37
        Attribute data length: 6
        Attribute group list: 6 entries
        Handle range: 0x0001-0x0009
        UUID: Generic Access Profile (0x1800)
        Handle range: 0x000a-0x0011
        UUID: Generic Attribute Profile (0x1801)
        Handle range: 0x0012-0x0014
        UUID: Device Information (0x180a)
        Handle range: 0x0015-0x0039
        UUID: Generic Telephony Bearer (0x184c)
        Handle range: 0x003a-0x0059
        UUID: Generic Media Control (0x1849)
        Handle range: 0x005a-0x005c
        UUID: Telephony and Media Audio (0x1855)
</pre>
<p>Each entry provides:</p> <ul> <li><b>Handle range</b> -- The start and end handle of the service. All attributes belonging to this service (characteristics, descriptors) have handles within this range.</li> <li><b>UUID</b> -- The service UUID. Standard 16-bit UUIDs are shown with their name (e.g., <b>Generic Access Profile</b>). 128-bit vendor-specific UUIDs appear as full UUID strings.</li>
</ul><p>The client continues by sending another request starting after the last handle in the response:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 11       #525 [hci0] 0.240641
      ATT: Read By Group Type Request (0x10) len 6
        Handle range: 0x005d-0xffff
        Attribute group type: Primary Service (0x2800)
</pre>
<p>This continues until the server responds with <b>Attribute Not Found</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9        #532 [hci0] 0.360069
      ATT: Error Response (0x01) len 4
        Read By Group Type Request (0x10)
        Handle: 0x005d
        Error: Attribute Not Found (0x0a)
</pre>
<p>This error indicates that no more primary services exist beyond handle 0x005d. The client now has the complete list of primary services.</p>
<p><b>Note:</b></p> <p>The <b>Attribute data length</b> field indicates the size of each entry in the response. A value of 6 means 16-bit UUIDs (2 bytes start handle + 2 bytes end handle + 2 bytes UUID). A value of 20 means 128-bit UUIDs (2 + 2 + 16). If the server has both 16-bit and 128-bit service UUIDs, they are returned in separate responses because all entries in a single response must have the same length.</p><h3>Phase 2: Secondary Service Discovery</h3>
<p>After primary services, the client may discover secondary services using the same <b>Read By Group Type Request</b> but with the <b>Secondary</b> <b>Service</b> UUID (0x2801):</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 11       #534 [hci0] 0.360752
      ATT: Read By Group Type Request (0x10) len 6
        Handle range: 0x0001-0xffff
        Attribute group type: Secondary Service (0x2801)
</pre>
<p>If no secondary services exist, the server responds with <b>Attribute Not Found</b>. Secondary services are not directly accessible to clients -- they are only reachable via include references from primary services.</p> <h3>Phase 3: Included Service Discovery (Read By Type)</h3>
<p>To discover which services include other services, the client uses <b>Read By Type Request</b> with the <b>Include</b> UUID (0x2802):</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 11       #540 [hci0] 0.480731
      ATT: Read By Type Request (0x08) len 6
        Handle range: 0x0001-0x005c
        Attribute type: Include (0x2802)
</pre>
<p>The handle range typically spans the entire discovered database. Each include declaration in the response identifies a service that is included by the service containing that handle.</p> <h3>Phase 4: Characteristic Discovery (Read By Type)</h3>
<p>For each service, the client discovers its characteristics using <b>Read By Type Request</b> with the <b>Characteristic</b> UUID (0x2803). The handle range is limited to the service's handle range.</p>
<p><b>Request</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 11       #531 [hci0] 0.360063
      ATT: Read By Type Request (0x08) len 6
        Handle range: 0x0008-0x0011
        Attribute type: Characteristic (0x2803)
</pre>
<p><b>Response</b>:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 27       #533 [hci0] 0.360714
      ATT: Read By Type Response (0x09) len 22
        Attribute data length: 7
        Attribute data list: 3 entries
        Handle: 0x0009
        Value[5]: 200a00052a
            Properties: 0x20
              Indicate (0x20)
            Value Handle: 0x000a
            Value UUID: Service Changed (0x2a05)
        Handle: 0x000c
        Value[5]: 0a0d00292b
            Properties: 0x0a
              Read (0x02)
              Write (0x08)
            Value Handle: 0x000d
            Value UUID: Client Supported Features (0x2b29)
        Handle: 0x000e
        Value[5]: 020f002a2b
            Properties: 0x02
              Read (0x02)
            Value Handle: 0x000f
            Value UUID: Database Hash (0x2b2a)
</pre>
<p>Each characteristic entry provides:</p> <ul> <li><b>Handle</b> -- The handle of the characteristic declaration attribute.</li> <li><b>Properties</b> -- A bitmask indicating supported operations: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td style="border-right-style: solid;">Property</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Broadcast</td> <td>Can be broadcast in advertising data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Read</td> <td>Can be read</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Write Without Response</td> <td>Can be written without acknowledgment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Write</td> <td>Can be written with acknowledgment</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x10</td> <td style="border-right-style: solid;">Notify</td> <td>Server can send notifications</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x20</td> <td style="border-right-style: solid;">Indicate</td> <td>Server can send indications</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x40</td> <td style="border-right-style: solid;">Authenticated Signed Writes</td> <td>Supports signed write commands</td> </tr> <tr> <td style="border-right-style: solid;">0x80</td> <td style="border-right-style: solid;">Extended Properties</td> <td>Has extended properties descriptor</td> </tr> </table> </li> <li><b>Value Handle</b> -- The handle where the characteristic's value is stored (always declaration handle + 1).</li> <li><b>Value UUID</b> -- The UUID identifying the characteristic type.</li>
</ul><p>The client continues with advancing handle ranges until it receives <b>Attribute Not Found</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9        #572 [hci0] 1.200228
      ATT: Error Response (0x01) len 4
        Read By Type Request (0x08)
        Handle: 0x005c
        Error: Attribute Not Found (0x0a)
</pre>
<h3>Phase 5: Descriptor Discovery (Find Information)</h3>
<p>Descriptors occupy the handles between a characteristic's value handle and the next characteristic declaration (or end of service). The client discovers them using <b>Find Information Request</b>.</p>
<p><b>Request</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9        #556 [hci0] 0.959965
      ATT: Find Information Request (0x04) len 4
        Handle range: 0x000b-0x000b
</pre>
<p>The handle range covers the gap between the characteristic value handle and the next characteristic declaration handle.</p>
<p><b>Response</b>:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 10       #561 [hci0] 0.961049
      ATT: Find Information Response (0x05) len 5
        Format: UUID-16 (0x01)
        Handle: 0x000b
        UUID: Client Characteristic Configuration (0x2902)
</pre>
<p>Common descriptor UUIDs:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID</td> <td style="border-right-style: solid;">Name</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x2900</td> <td style="border-right-style: solid;">Characteristic Extended Properties</td> <td>Additional property bits</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x2901</td> <td style="border-right-style: solid;">Characteristic User Description</td> <td>Human-readable description string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x2902</td> <td style="border-right-style: solid;">Client Characteristic Configuration (CCC)</td> <td>Enable/disable notifications or indications</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x2903</td> <td style="border-right-style: solid;">Server Characteristic Configuration</td> <td>Server-side broadcast configuration</td> </tr> <tr> <td style="border-right-style: solid;">0x2904</td> <td style="border-right-style: solid;">Characteristic Presentation Format</td> <td>Data format, exponent, unit</td> </tr>
</table> <h3>Phase 6: Reading Characteristic Values</h3>
<p>After discovery, the client may read characteristic values using <b>Read Request</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 7        #577 [hci0] 1.380203
      ATT: Read Request (0x0a) len 2
        Handle: 0x000f
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #579 [hci0] 1.380774
      ATT: Read Response (0x0b) len 16
        Value[16]: a470d508da8751a2a50b79da0250bfda
</pre>
<p>The <b>Handle</b> in the request corresponds to a characteristic value handle from the discovery phase. btmon shows the raw value bytes; the interpretation depends on the characteristic UUID.</p> <h3>Find By Type Value (Targeted Service Search)</h3>
<p>In addition to discovering all services, a client can search for a specific service UUID using <b>Find By Type Value Request</b>:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 13       #513 [hci0] 0.124195
      ATT: Find By Type Value Request (0x06) len 8
        Handle range: 0x0001-0xffff
        Attribute type: Primary Service (0x2800)
          UUID: Generic Attribute Profile (0x1801)
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 9        #515 [hci0] 0.124684
      ATT: Find By Type Value Response (0x07) len 4
        Handle range: 0x0008-0x0011
</pre>
<p>This returns only the handle range for the matching service, without iterating through all services. If the service is not found:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 9        #524 [hci0] 0.240607
      ATT: Error Response (0x01) len 4
        Find By Type Value Request (0x06)
        Handle: 0x0012
        Error: Attribute Not Found (0x0a)
</pre>
<h3>Bidirectional Discovery</h3>
<p>Both devices in a connection can act as GATT client and server simultaneously. In a btsnoop trace, you may see interleaved discovery in both directions:</p> <ul> <li><b>TX (``&lt;``) requests + RX (``&gt;``) responses</b> -- The local device (whose trace this is) is acting as a GATT client, discovering the remote device's services.</li> <li><b>RX (``&gt;``) requests + TX (``&lt;``) responses</b> -- The remote device is acting as a GATT client, discovering the local device's services.</li>
</ul><p>For example, the local server responding to the remote's discovery:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 11       #584 [hci0] 1.512006
      ATT: Read By Group Type Request (0x10) len 6
        Handle range: 0x0001-0xffff
        Attribute group type: Primary Service (0x2800)
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 66       #586 [hci0] 1.518778
      ATT: Read By Group Type Response (0x11) len 61
        Attribute data length: 6
        Attribute group list: 10 entries
        Handle range: 0x0001-0x0007
        UUID: Generic Access Profile (0x1800)
        Handle range: 0x0008-0x0011
        UUID: Generic Attribute Profile (0x1801)
        Handle range: 0x0012-0x0014
        UUID: Device Information (0x180a)
        Handle range: 0x0015-0x001e
        UUID: Coordinated Set Identification (0x1846)
        Handle range: 0x001f-0x0020
        UUID: Common Audio (0x1853)
        Handle range: 0x0021-0x0024
        UUID: Microphone Control (0x184d)
        Handle range: 0x0041-0x004b
        UUID: Volume Control (0x1844)
        Handle range: 0x006b-0x0073
        UUID: Broadcast Audio Scan (0x184f)
        Handle range: 0x0074-0x0086
        UUID: Published Audio Capabilities (0x1850)
        Handle range: 0x0087-0x0096
        UUID: Audio Stream Control (0x184e)
</pre>
<p>This shows the local device's own GATT database as seen by the remote. To reconstruct the remote device's database, focus on the TX requests and RX responses (the local device acting as client).</p> <h3>Building the Attribute Table</h3>
<p>To reconstruct the GATT database, extract the discovery responses and organize them into a table. Using the trace above as an example, the remote device at address 00:11:22:33:44:55 has:</p>
<p><b>Services</b> (from Read By Group Type Response):</p> 
<pre>Handle Range    UUID                            Service Name
──────────────  ──────────────────────────────  ────────────────────────────
0x0001-0x0009   0x1800                          Generic Access Profile
0x000a-0x0011   0x1801                          Generic Attribute Profile
0x0012-0x0014   0x180a                          Device Information
0x0015-0x0039   0x184c                          Generic Telephony Bearer
0x003a-0x0059   0x1849                          Generic Media Control
0x005a-0x005c   0x1855                          Telephony and Media Audio
</pre>
<p><b>Characteristics</b> (from Read By Type Response, within GAP 0x0001-0x0009):</p> 
<pre>Handle  Value Handle  Properties  UUID    Name
──────  ────────────  ──────────  ──────  ────────────────────────────────
0x0002  0x0003        Read        0x2a00  Device Name
0x0004  0x0005        Read        0x2a01  Appearance
0x0006  0x0007        Read        0x2a04  Peripheral Preferred Conn Params
0x0008  0x0009        Read        0x2aa6  Central Address Resolution
</pre>
<p><b>Characteristics</b> (within GATT 0x000a-0x0011):</p> 
<pre>Handle  Value Handle  Properties       UUID    Name
──────  ────────────  ───────────────  ──────  ────────────────────────────
0x000b  0x000c        Indicate         0x2a05  Service Changed
0x000e  0x000f        Read, Write      0x2b29  Client Supported Features
0x0010  0x0011        Read             0x2b2a  Database Hash
</pre>
<p><b>Descriptors</b> (from Find Information Response):</p> 
<pre>Handle  UUID    Name
──────  ──────  ────────────────────────────────────
0x000d  0x2902  Client Characteristic Configuration
</pre>
<p>The CCC descriptor at handle 0x000d belongs to the Service Changed characteristic (0x000c), because it falls between that value handle and the next characteristic declaration at 0x000e.</p> <h2>SMP PAIRING FLOW</h2>
<p>The Security Manager Protocol (SMP) handles pairing, key generation, and key distribution between Bluetooth devices. SMP traffic appears inside L2CAP on fixed CID 0x0006 (LE) or CID 0x0007 (BR/EDR). btmon decodes all SMP operations automatically.</p> <h3>Pairing Phases</h3>
<p>SMP pairing proceeds in three phases. Each phase produces a distinct pattern in the btmon output.</p>
<p><b>Phase 1: Feature Exchange</b></p>
<p>Pairing begins when one device sends a Security Request (peripheral) or the host initiates pairing directly. The initiator sends a Pairing Request and the responder replies with a Pairing Response:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 11       #497 [hci0] 0.026107
      SMP: Pairing Request (0x01) len 6
        IO capability: NoInputNoOutput (0x03)
        OOB data: Authentication data not present (0x00)
        Authentication requirement: Bonding, MITM, SC, CT2 (0x2d)
        Max encryption key size: 16
        Initiator key distribution: IdKey Sign (0x06)
        Responder key distribution: IdKey Sign (0x06)
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 11       #499 [hci0] 0.026894
      SMP: Pairing Response (0x02) len 6
        IO capability: KeyboardDisplay (0x04)
        OOB data: Authentication data not present (0x00)
        Authentication requirement: Bonding, SC, CT2 (0x29)
        Max encryption key size: 16
        Initiator key distribution: IdKey (0x02)
        Responder key distribution: IdKey (0x02)
</pre>
<p>Key fields to check:</p> <ul> <li><b>Authentication requirement</b> -- The <b>SC</b> flag indicates Secure Connections. Its absence means Legacy Pairing.</li> <li><b>IO capability</b> -- Determines the association model (Just Works, Passkey Entry, Numeric Comparison, OOB).</li> <li><b>Key distribution</b> -- Which keys each side will send after encryption is established. <b>IdKey</b> = Identity Resolving Key (IRK), <b>EncKey</b> = Long Term Key (legacy only), <b>Sign</b> = CSRK.</li>
</ul><p><b>Phase 2: Authentication (Secure Connections)</b></p>
<p>For Secure Connections pairing (<b>SC</b> flag set), both devices exchange public keys, then perform confirm/random value exchange:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 69       #501 [hci0] 0.098224
      SMP: Pairing Public Key (0x0c) len 64
        X: 1a2b3c4d...
        Y: 5e6f7a8b...
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 69       #503 [hci0] 0.148556
      SMP: Pairing Public Key (0x0c) len 64
        X: 9c8d7e6f...
        Y: 0a1b2c3d...
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #505 [hci0] 0.149003
      SMP: Pairing Confirm (0x03) len 16
        Confirm value: a1b2c3d4e5f6...
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #507 [hci0] 0.212884
      SMP: Pairing Random (0x04) len 16
        Random value: 1122334455...
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #509 [hci0] 0.213100
      SMP: Pairing Random (0x04) len 16
        Random value: 6677889900...
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #511 [hci0] 0.278003
      SMP: Pairing DHKey Check (0x0d) len 16
        E: aabbccddee...
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #513 [hci0] 0.278450
      SMP: Pairing DHKey Check (0x0d) len 16
        E: ffeeddccbb...
</pre>
<p>After DHKey Check, the initiator starts encryption at the HCI level:</p> 
<pre>&lt; HCI Command: LE Start Encryption (0x08|0x0019) plen 28  #515 [hci0] 0.279002
&gt; HCI Event: Encryption Change (0x08) plen 4              #517 [hci0] 0.342556
      Status: Success (0x00)
      Handle: 2048
      Encryption: Enabled with AES-CCM (0x01)
</pre>
<p><b>Phase 2: Authentication (Legacy Pairing)</b></p>
<p>Legacy pairing (no <b>SC</b> flag) skips the Public Key and DHKey Check exchanges. Only Confirm and Random values are exchanged:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #501 [hci0] 0.098224
      SMP: Pairing Confirm (0x03) len 16
        Confirm value: ...
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #503 [hci0] 0.162556
      SMP: Pairing Confirm (0x03) len 16
        Confirm value: ...
&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 21       #505 [hci0] 0.163003
      SMP: Pairing Random (0x04) len 16
        Random value: ...
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #507 [hci0] 0.228884
      SMP: Pairing Random (0x04) len 16
        Random value: ...
</pre>
<p><b>Phase 3: Key Distribution</b></p>
<p>After encryption is established, each device distributes keys as negotiated in Phase 1:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #519 [hci0] 0.343002
      SMP: Identity Information (0x08) len 16
        Identity resolving key: 00112233445566778899aabbccddeeff
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 12       #521 [hci0] 0.343556
      SMP: Identity Address Information (0x09) len 7
        Address type: Public (0x00)
        Address: 00:11:22:33:44:55
</pre>
<p>The Identity Address Information reveals the device's true public or static random address (as opposed to a Resolvable Private Address used during connection).</p>
<p>For Legacy Pairing, LTK distribution also appears:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 21       #519 [hci0] 0.343002
      SMP: Encryption Information (0x06) len 16
        Long term key: 00112233...
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 15       #521 [hci0] 0.343556
      SMP: Central Identification (0x07) len 10
        EDIV: 0x1234
        Rand: 0x0123456789abcdef
</pre>
<h3>Pairing Failure</h3>
<p>When pairing fails, one device sends a Pairing Failed PDU:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 6        #505 [hci0] 0.213002
      SMP: Pairing Failed (0x05) len 1
        Reason: Authentication requirements (0x03)
</pre>
<p>SMP failure reasons:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Reason</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Passkey Entry Failed</td> <td>User cancelled or entered wrong passkey</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">OOB Not Available</td> <td>OOB data expected but not provided</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Authentication Requirements</td> <td>Devices cannot agree on security level (e.g., one requires MITM but IO caps only allow Just Works)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Confirm Value Failed</td> <td>Cryptographic check failed; possible MITM attack</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Pairing Not Supported</td> <td>Remote does not support pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td style="border-right-style: solid;">Encryption Key Size</td> <td>Cannot agree on key size</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td style="border-right-style: solid;">Command Not Supported</td> <td>Received unrecognized SMP command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Unspecified Reason</td> <td>Generic failure</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x09</td> <td style="border-right-style: solid;">Repeated Attempts</td> <td>Pairing rate-limited; wait before retry</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0a</td> <td style="border-right-style: solid;">Invalid Parameters</td> <td>Invalid fields in SMP command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0b</td> <td style="border-right-style: solid;">DHKey Check Failed</td> <td>ECDH key agreement failed (SC only)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0c</td> <td style="border-right-style: solid;">Numeric Comparison Failed</td> <td>User rejected numeric comparison</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0d</td> <td style="border-right-style: solid;">BR/EDR Pairing In Progress</td> <td>Classic pairing already active</td> </tr> <tr> <td style="border-right-style: solid;">0x0e</td> <td style="border-right-style: solid;">Cross-Transport Key Derivation Not Allowed</td> <td>CTKD rejected by policy</td> </tr>
</table> <h3>Automating Pairing Analysis</h3>
<p><b>Identify all pairing attempts</b>:</p> 
<pre>grep -n &quot;Pairing Request\|Pairing Response\|Pairing Failed\|Pairing Public Key\|DHKey Check&quot; output.txt
</pre>
<p><b>Check pairing method (Secure Connections vs Legacy)</b>:</p> <ul> <li>If <b>Pairing Public Key</b> appears between Request/Response and Confirm: Secure Connections.</li> <li>If only Confirm/Random follow Request/Response: Legacy Pairing.</li> <li>Check the <b>Authentication requirement</b> line for the <b>SC</b> flag.</li>
</ul><p><b>Detect pairing failures</b>:</p> 
<pre>grep -n &quot;Pairing Failed&quot; output.txt
</pre>
<p><b>Correlate pairing with encryption</b>:</p>
<p>After successful pairing, expect <b>Encryption Change</b> with <b>Status: Success</b>. Search for:</p> 
<pre>grep -n &quot;Encryption Change\|Encryption:&quot; output.txt
</pre>
<p><b>Identify re-pairing on reconnect</b>:</p>
<p>Reconnections to a bonded device should show <b>Encryption Change</b> without SMP traffic (using stored keys). If SMP Pairing Request appears on reconnection, the bond was lost on one side.</p>
<p><b>Full pairing diagnosis pattern</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find <b>Pairing Request</b> -- note the handle, IO capabilities, auth requirements</dd> 
<dt>2.</dt> 
<dd>Find <b>Pairing Response</b> -- compare IO capabilities to determine association model</dd> 
<dt>3.</dt> 
<dd>Check for <b>Pairing Failed</b> -- if present, the reason code identifies the failure</dd> 
<dt>4.</dt> 
<dd>Check for <b>Encryption Change</b> with <b>Status: Success</b> -- confirms pairing completed</dd> 
<dt>5.</dt> 
<dd>Check for <b>Identity Address Information</b> -- reveals the device's true address</dd>
</dl><h2>L2CAP CHANNEL TRACKING</h2>
<p>L2CAP (Logical Link Control and Adaptation Protocol) multiplexes multiple logical channels over a single ACL connection. btmon decodes L2CAP signaling automatically and routes data to higher-layer protocol decoders based on the channel.</p> <h3>Fixed Channels</h3>
<p>Fixed channels have pre-assigned Channel Identifiers (CIDs) and do not require signaling to establish:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CID</td> <td style="border-right-style: solid;">Protocol</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0001</td> <td style="border-right-style: solid;">L2CAP Signaling (BR/EDR)</td> <td>Channel management for classic connections</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0002</td> <td style="border-right-style: solid;">Connectionless Reception</td> <td>Connectionless L2CAP data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0003</td> <td style="border-right-style: solid;">AMP Manager</td> <td>AMP (Alternate MAC/PHY) control</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0004</td> <td style="border-right-style: solid;">ATT</td> <td>Attribute Protocol (GATT operations)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0005</td> <td style="border-right-style: solid;">L2CAP Signaling (LE)</td> <td>Channel management for LE connections</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0006</td> <td style="border-right-style: solid;">SMP (LE)</td> <td>Security Manager Protocol</td> </tr> <tr> <td style="border-right-style: solid;">0x0007</td> <td style="border-right-style: solid;">SMP (BR/EDR)</td> <td>Security Manager over classic transport</td> </tr>
</table>
<p>In btmon output, fixed channel traffic is decoded directly without any L2CAP signaling preamble. For example, ATT on CID 0x0004 appears as:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 7    #494 [hci0] 0.004488
      ATT: Exchange MTU Request (0x02) len 2
        Client RX MTU: 517
</pre>
<h3>Dynamic Channels (BR/EDR)</h3>
<p>Classic Bluetooth uses L2CAP signaling on CID 0x0001 to establish dynamic channels. Each channel is identified by a PSM (Protocol/Service Multiplexer) that determines which protocol runs on it.</p>
<p><b>Channel establishment</b>:</p> 
<pre>&gt; ACL Data RX: Handle 256 flags 0x02 dlen 16    #142 [hci0] 2.034556
      L2CAP: Connection Request (0x02) ident 3 len 4
        PSM: 25 (0x0019)
        Source CID: 0x0040
&lt; ACL Data TX: Handle 256 flags 0x00 dlen 20    #144 [hci0] 2.035002
      L2CAP: Connection Response (0x03) ident 3 len 8
        Destination CID: 0x0041
        Source CID: 0x0040
        Result: Connection successful (0x0000)
        Status: No further information available (0x0000)
</pre>
<p>After connection, configuration is exchanged:</p> 
<pre>&gt; ACL Data RX: Handle 256 flags 0x02 dlen 20    #146 [hci0] 2.035556
      L2CAP: Configure Request (0x04) ident 4 len 8
        Destination CID: 0x0041
        Flags: 0x0000
        Option: MTU (0x01) [2]
          MTU: 1024
&lt; ACL Data TX: Handle 256 flags 0x00 dlen 18    #148 [hci0] 2.036003
      L2CAP: Configure Response (0x05) ident 4 len 6
        Source CID: 0x0040
        Flags: 0x0000
        Result: Success (0x0000)
</pre>
<p>Common PSM-to-protocol mappings:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">PSM</td> <td style="border-right-style: solid;">Protocol</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0001</td> <td style="border-right-style: solid;">SDP</td> <td>Service Discovery Protocol</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0003</td> <td style="border-right-style: solid;">RFCOMM</td> <td>Serial port emulation (SPP, HFP, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x000f</td> <td style="border-right-style: solid;">BNEP</td> <td>Bluetooth Network Encapsulation Protocol</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0017</td> <td style="border-right-style: solid;">AVCTP</td> <td>Audio/Video Control Transport (AVRCP)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0019</td> <td style="border-right-style: solid;">AVDTP</td> <td>Audio/Video Distribution Transport (A2DP)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001b</td> <td style="border-right-style: solid;">AVCTP Browsing</td> <td>AVRCP browsing channel</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x001f</td> <td style="border-right-style: solid;">ATT (BR/EDR)</td> <td>Attribute Protocol over classic transport</td> </tr> <tr> <td style="border-right-style: solid;">0x0027</td> <td style="border-right-style: solid;">EATT</td> <td>Enhanced Attribute Protocol</td> </tr>
</table> <h3>LE Credit-Based Channels</h3>
<p>LE connections use L2CAP signaling on CID 0x0005 for dynamic channels. The LE Credit Based Connection mechanism provides flow control:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 18   #600 [hci0] 1.824003
      LE L2CAP: LE Connection Request (0x14) ident 1 len 10
        PSM: 39 (0x0027)
        Source CID: 0x0040
        MTU: 517
        MPS: 251
        Credits: 10
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 18   #602 [hci0] 1.886556
      LE L2CAP: LE Connection Response (0x15) ident 1 len 10
        Destination CID: 0x0041
        MTU: 517
        MPS: 251
        Credits: 10
        Result: Connection successful (0x0000)
</pre>
<p>EATT (Enhanced ATT) uses PSM 0x0027 over LE Credit-Based channels to provide multiple parallel ATT bearers.</p> <h3>Connection Parameter Updates</h3>
<p>LE peripherals frequently request connection parameter changes via L2CAP signaling:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 16   #493 [hci0] 0.003915
      LE L2CAP: Connection Parameter Update Request (0x12) ident 1 len 8
        Min interval: 24
        Max interval: 40
        Peripheral latency: 0
        Timeout multiplier: 256
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 10   #495 [hci0] 0.066003
      LE L2CAP: Connection Parameter Update Response (0x13) ident 1 len 2
        Result: Connection Parameters accepted (0x0000)
</pre>
<p>A result of <b>Connection Parameters rejected (0x0001)</b> means the central denied the request.</p> <h3>Automating L2CAP Analysis</h3>
<p><b>Find all L2CAP channel establishments</b>:</p> 
<pre>grep -n &quot;Connection Request\|Connection Response\|LE Connection Request\|LE Connection Response&quot; output.txt
</pre>
<p><b>Track PSM usage</b> (identifies which protocols are active):</p> 
<pre>grep -n &quot;PSM:&quot; output.txt
</pre>
<p><b>Find connection parameter update issues</b>:</p> 
<pre>grep -n &quot;Parameter Update Request\|Parameter Update Response\|Parameters rejected&quot; output.txt
</pre>
<p><b>Find EATT channel setup</b>:</p> 
<pre>grep -n &quot;PSM: 39\|Enhanced Credit&quot; output.txt
</pre>
<p><b>Trace a specific L2CAP channel</b>: To follow traffic on a dynamic channel, note the Source CID and Destination CID from the Connection Request/Response pair. Then search for those CIDs in subsequent data frames.</p> <h3>Throughput Estimation</h3>
<p>btmon's <b>--analyze</b> (<b>-a</b>) mode computes per-channel statistics including throughput. For each L2CAP channel it reports:</p> <ul> <li><b>Speed</b>: Computed as <b>bytes * 8 / latency_sum_ms</b> where <b>latency_sum_ms</b> is the sum of inter-packet deltas (not wall-clock duration). This means idle gaps are excluded, so the figure represents the <i>active sending rate</i> rather than application-level throughput.</li> <li><b>Min/Avg/Max latency</b>: Per-packet inter-arrival time range.</li>
</ul><p>Example output:</p> 
<pre>Found TX L2CAP channel with CID 64
      PSM 128 (0x0080)
      Mode: LE Credit
      MTU: 672
      MPS: 490
      TX packets: 29120/29114
      TX Latency: 1-79 msec (~29 msec)
      TX size: 494-494 octets (~494 octets)
      TX speed: ~571 Kb/s
</pre>
<p><b>Channel details shown in analyze mode:</b></p> <ul> <li><b>Fixed channels</b> (CID &lt;= 7) display their protocol name (e.g., <b>ATT</b>, <b>L2CAP Signaling (LE)</b>).</li> <li><b>PSM</b> is shown in both decimal and hexadecimal.</li> <li><b>Mode</b> is decoded from Configure Request options (BR/EDR) or LE signaling (<b>Basic</b>, <b>ERTM</b>, <b>LE Credit</b>, <b>Enhanced Credit</b>, etc.).</li> <li><b>MTU</b> and <b>MPS</b> are extracted from signaling exchanges.</li>
</ul><p><b>Throughput caveats:</b></p> <dl> 
<dt>1.</dt> 
<dd>The speed value uses inter-packet latency sums as the denominator, not wall-clock elapsed time. If the sender pauses (e.g., waiting for credits), the idle period is not counted, which inflates the reported speed relative to overall throughput.</dd> 
<dt>2.</dt> 
<dd>TX latency is measured from command submission to completion event. RX latency is the inter-arrival time between consecutive packets. These measure different things, so TX and RX speeds for the same channel are not directly comparable.</dd> 
<dt>3.</dt> 
<dd>For windowed throughput (min/avg/max), btsnoop-analyzer uses 1-second sampling windows over wall-clock time, which provides a more realistic view of application-level bandwidth variation.</dd>
</dl><p><b>Automated throughput extraction</b> from btmon analyze output:</p> 
<pre>btmon -a trace.btsnoop 2&gt;/dev/null | grep -E &quot;speed:|Mode:|MTU:|MPS:|PSM&quot;
</pre>
<h2>LE AUDIO PROTOCOL FLOW</h2>
<p>LE Audio uses a multi-layer protocol stack visible in btmon traces. The setup sequence involves ATT operations on specific GATT characteristics (PACS, ASCS) followed by HCI-level CIS/BIG management. btmon fully decodes all layers.</p> <h3>PACS: Published Audio Capabilities</h3>
<p>Before audio streaming begins, devices exchange codec capabilities via the Published Audio Capabilities Service (PACS). The client reads PACS characteristics to learn what the remote device supports.</p>
<p><b>Sink PAC read</b> (remote device's receive capabilities):</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 7    #550 [hci0] 0.824003
      ATT: Read Request (0x0a) len 2
        Handle: 0x0075
&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 30   #552 [hci0] 0.886556
      ATT: Read Response (0x0b) len 25
        Handle: 0x0075
          Number of PAC(s): 1
          Codec: LC3 (0x06)
          Codec Specific Capabilities: #0
            Sampling Frequency: 8000 Hz 16000 Hz 24000 Hz 32000 Hz 48000 Hz
            Frame Duration: 7.5 ms 10 ms
            Audio Channel Counts: 1
            Frame Length: 26 - 240
</pre>
<p>The PAC record shows codec capabilities using LTV (Length-Type-Value) encoding. Key fields:</p> <ul> <li><b>Codec</b> -- <b>LC3 (0x06)</b> is the mandatory LE Audio codec</li> <li><b>Sampling Frequency</b> -- Supported sample rates (bitmask)</li> <li><b>Frame Duration</b> -- Supported frame durations (7.5 ms and/or 10 ms)</li> <li><b>Audio Channel Counts</b> -- Supported channel counts</li> <li><b>Frame Length</b> -- Min and max octets per codec frame</li>
</ul><p><b>Audio Locations</b> (channel assignment):</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9    #554 [hci0] 0.948003
      ATT: Read Response (0x0b) len 4
        Handle: 0x0077
          Location: Front Left
</pre>
<p><b>Available Audio Contexts</b> (current use cases):</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9    #558 [hci0] 1.012556
      ATT: Read Response (0x0b) len 4
        Handle: 0x007b
          Sink Context: Media Conversational
          Source Context: Unspecified
</pre>
<h3>ASCS: Audio Stream Control</h3>
<p>The Audio Stream Control Service (ASCS) manages the ASE (Audio Stream Endpoint) state machine. Each ASE transitions through a defined set of states as streaming is set up and torn down.</p>
<p><b>ASE State Machine</b>:</p> 
<pre>Idle ──► Codec Configured ──► QoS Configured ──► Enabling ──► Streaming
                                                                  │
Idle ◄── Releasing ◄──────── Disabling ◄─────────────────────────┘
</pre>
<p><b>ASE Status notification</b> (state change):</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 20   #580 [hci0] 1.456003
      ATT: Handle Value Notification (0x1b) len 15
        Handle: 0x0088
          ASE ID: 0x01
          State: Codec Configured (0x01)
            Framing: Unframed PDUs supported (0x00)
            PHY: 0x02
              LE 2M PHY (0x02)
            RTN: 2
            Max Transport Latency: 10
            Presentation Delay Min: 20000 us
            Presentation Delay Max: 40000 us
            Preferred Presentation Delay Min: 20000 us
            Preferred Presentation Delay Max: 40000 us
            Codec: LC3 (0x06)
              Sampling Frequency: 48000 Hz
              Frame Duration: 10 ms
              Audio Channel Allocation: Front Left
              Frame Length: 120
</pre>
<p><b>ASE Control Point operations</b> drive state transitions. The client writes to the ASE Control Point characteristic to issue commands:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 25   #582 [hci0] 1.518003
      ATT: Write Request (0x12) len 20
        Handle: 0x008b
          ASE Control Point: Config Codec (0x01)
            ASE ID: 0x01
            Target Latency: Low Latency (0x01)
            PHY: LE 2M PHY
            Codec: LC3 (0x06)
              Sampling Frequency: 48000 Hz
              Frame Duration: 10 ms
              Audio Channel Allocation: Front Left
              Frame Length: 120
</pre>
<p>ASE Control Point commands:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opcode</td> <td style="border-right-style: solid;">Command</td> <td>Purpose</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Config Codec</td> <td>Select codec and parameters (Idle → Codec Configured)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Config QoS</td> <td>Set CIG/CIS IDs and QoS params (Codec Configured → QoS Configured)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Enable</td> <td>Start ASE with metadata (QoS Configured → Enabling)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Receiver Start Ready</td> <td>Signal receiver readiness (Enabling → Streaming, server-side)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Disable</td> <td>Stop streaming (Streaming → Disabling)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td style="border-right-style: solid;">Receiver Stop Ready</td> <td>Signal receiver stopped</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td style="border-right-style: solid;">Update Metadata</td> <td>Change metadata during streaming</td> </tr> <tr> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Release</td> <td>Tear down ASE (any → Releasing → Idle)</td> </tr>
</table> <h3>Bidirectional Streams (Source + Sink)</h3>
<p>A device may expose multiple ASEs with different directions. In the conversational (telephony) use case, the remote device typically has at least one <b>Sink</b> ASE (receives audio, e.g., speaker) and one <b>Source</b> ASE (sends audio, e.g., microphone). Both ASEs share the same CIG and often the same CIS, using the bidirectional capability of Connected Isochronous Streams.</p>
<p><b>Direction indicators in btmon traces:</b></p> <ul> <li>The <b>Receiver Start Ready</b> command is only sent for <b>Source</b> ASEs (ASEs that send audio toward the local device). The server issues this command to indicate it is ready to transmit.</li> <li>The <b>Receiver Stop Ready</b> command likewise applies to Source ASEs.</li> <li><b>Sink</b> ASEs transition directly from Enabling to Streaming without <b>Receiver Start Ready</b>.</li>
</ul><p><b>Typical bidirectional setup sequence</b> (two ASEs on one CIS):</p> 
<pre>Config Codec  ASE ID=1 (Sink)    → Codec Configured
Config Codec  ASE ID=3 (Source)  → Codec Configured
Config QoS    ASE ID=1           → QoS Configured (CIG=X, CIS=Y)
Config QoS    ASE ID=3           → QoS Configured (CIG=X, CIS=Y)
Enable        ASE ID=1           → Enabling → Streaming (immediate)
Enable        ASE ID=3           → Enabling
CIS Established (Success)
Setup ISO Data Path  Input  (Host→Controller, for Sink)
Setup ISO Data Path  Output (Controller→Host, for Source)
Receiver Start Ready ASE ID=3   → Streaming
</pre>
<p>Both ASEs may reach Streaming at different times. The Sink ASE can start receiving audio as soon as CIS is established, while the Source ASE waits for the <b>Receiver Start Ready</b> handshake.</p>
<p><b>Note:</b></p> <p><b>This is normal behavior.</b> Seeing one Source ASE and one Sink ASE on the same connection is the standard bidirectional (conversational) configuration. It is <b>not</b> an error or misconfiguration. Both directions sharing a single CIS is efficient and expected.</p><p><b>Multiple ASEs per direction</b> are also valid. For example, a stereo headset may expose two Sink ASEs (left and right channels) and one Source ASE (mono microphone), each with its own GATT handle for ASE state notifications.</p> <h3>CIS Setup and Teardown</h3>
<p>After ASE QoS Configuration, the host creates Connected Isochronous Streams (CIS) at the HCI level.</p>
<p><b>CIG Parameters</b> (configure the CIS group):</p> 
<pre>&lt; HCI Command: LE Set CIG Parameters (0x08|0x0062) plen 26  #590 [hci0] 1.624003
      CIG ID: 0x00
      Central to Peripheral SDU Interval: 10000 us
      Peripheral to Central SDU Interval: 10000 us
      SCA: 0x00
      Packing: Sequential (0x00)
      Framing: Unframed (0x00)
      Central to Peripheral Max Latency: 10 ms
      Peripheral to Central Max Latency: 10 ms
      Number of CIS: 1
      CIS ID: 0x00
      Central to Peripheral Max SDU: 120
      Peripheral to Central Max SDU: 0
      Central to Peripheral PHY: LE 2M PHY
      Peripheral to Central PHY: LE 2M PHY
      Central to Peripheral RTN: 2
      Peripheral to Central RTN: 2
&gt; HCI Event: Command Complete (0x0e) plen 8              #592 [hci0] 1.624556
      LE Set CIG Parameters (0x08|0x0062) ncmd 1
        Status: Success (0x00)
        CIG ID: 0x00
        Number of Handles: 1
        Connection Handle: 2064
</pre>
<p><b>CIS Creation</b>:</p> 
<pre>&lt; HCI Command: LE Create CIS (0x08|0x0064) plen 9       #594 [hci0] 1.688003
      Number of CIS: 1
      CIS Handle: 2064
      ACL Handle: 2048
&gt; HCI Event: LE Meta Event (0x3e) plen 29                #596 [hci0] 1.756556
      LE CIS Established (0x19)
        Status: Success (0x00)
        Connection Handle: 2064
        CIG Sync Delay: 5000 us
        CIS Sync Delay: 5000 us
        Central to Peripheral Latency: 10000 us
        Peripheral to Central Latency: 10000 us
        Central to Peripheral PHY: LE 2M PHY
        Peripheral to Central PHY: LE 2M PHY
        NSE: 3
        Central to Peripheral BN: 1
        Peripheral to Central BN: 0
        Central to Peripheral FT: 2
        Peripheral to Central FT: 2
        Max PDU C to P: 120
        Max PDU P to C: 0
        ISO Interval: 10.00 msec (0x0008)
</pre>
<p>Note that the CIS Handle (2064) is different from the ACL Handle (2048). CIS data packets use the CIS handle.</p>
<p><b>ISO Data Path Setup</b>:</p> 
<pre>&lt; HCI Command: LE Setup ISO Data Path (0x08|0x006e) plen 13  #598 [hci0] 1.820003
      Handle: 2064
      Data Path Direction: Input (Host to Controller) (0x00)
      Data Path ID: HCI (0x00)
      Coding Format: LC3 (0x06)
      Company ID: 0x0000
      Vendor Codec ID: 0x0000
      Controller Delay: 0 us
</pre>
<p>After this, ISO data packets flow on the CIS handle:</p> 
<pre>&lt; ISO Data TS: Handle 2064 flags 0x02 dlen 124  #600 [hci0] 1.884003
</pre>
<h3>Broadcast Audio (BIG)</h3>
<p>Broadcast Isochronous Streams use BIG (Broadcast Isochronous Group) instead of CIS. The setup involves periodic advertising with BASE (Broadcast Audio Source Endpoint) announcements.</p>
<p><b>BASE announcement</b> (in periodic advertising data):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 80                #200 [hci0] 0.500003
      LE Periodic Advertising Report (0x0f)
        ...
        Service Data: Basic Audio Announcement (0x1851)
          Presentation Delay: 40000 us
          Number of Subgroups: 1
            Number of BIS: 2
            Codec: LC3 (0x06)
              Sampling Frequency: 48000 Hz
              Frame Duration: 10 ms
              Frame Length: 120
            BIS #1
              Audio Channel Allocation: Front Left
            BIS #2
              Audio Channel Allocation: Front Right
</pre>
<p><b>BIG creation</b> (source side):</p> 
<pre>&lt; HCI Command: LE Create BIG (0x08|0x0068) plen 31      #210 [hci0] 0.600003
      BIG Handle: 0x00
      Advertising Handle: 0x01
      Number of BIS: 2
      SDU Interval: 10000 us
      Max SDU: 120
      Max Latency: 10 ms
      RTN: 2
      PHY: LE 2M PHY
      Packing: Sequential (0x00)
      Framing: Unframed (0x00)
      Encryption: Unencrypted (0x00)
</pre>
<p><b>BIG sync</b> (receiver side):</p> 
<pre>&lt; HCI Command: LE BIG Create Sync (0x08|0x006b) plen 15  #220 [hci0] 0.700003
      BIG Handle: 0x00
      Sync Handle: 0x0001
      Encryption: Unencrypted (0x00)
      Number of BIS: 2
      BIS: 0x01
      BIS: 0x02
</pre>
<h3>BIG Sync Receiver Flow</h3>
<p>A receiver must complete a specific sequence of steps before it can receive broadcast audio. The critical prerequisite chain is:</p> <dl> 
<dt>1.</dt> 
<dd><b>Synchronize to periodic advertising</b> -- the receiver must first discover and sync to the broadcaster's periodic advertising train.</dd> 
<dt>2.</dt> 
<dd><b>Receive PA Reports with BASE</b> -- the periodic advertising data contains the BASE (Broadcast Audio Source Endpoint) structure describing the broadcast's codec configuration.</dd> 
<dt>3.</dt> 
<dd><b>Receive BIG Info Advertising Report</b> -- this event tells the receiver that a BIG exists on the periodic advertising train and provides its parameters (number of BIS, encryption, SDU interval, etc.). <b>This is the critical gate</b>: without receiving BIG Info, the receiver cannot issue <b>LE BIG Create Sync</b>.</dd> 
<dt>4.</dt> 
<dd><b>Issue LE BIG Create Sync</b> -- using the sync handle from step 1 and parameters from step 3.</dd> 
<dt>5.</dt> 
<dd><b>Receive BIG Sync Established</b> -- the controller confirms sync with BIS connection handles.</dd> 
<dt>6.</dt> 
<dd><b>Setup ISO Data Path</b> -- configure the data path for each BIS.</dd> 
<dt>7.</dt> 
<dd><b>ISO Data flows</b> -- broadcast audio packets arrive.</dd>
</dl><p>If any step fails or is missing, the subsequent steps cannot proceed. The most common failure pattern is that <b>BIG Info is never received</b> (e.g., the periodic advertising data does not contain a BIG, or PA sync was lost before BIG Info arrived), which means <b>LE BIG Create</b> <b>Sync</b> is never sent.</p> <h3>Without PAST (Direct PA Sync)</h3>
<p>When the receiver scans for and syncs to periodic advertising directly (without assistance from a Broadcast Assistant):</p>
<p><b>Step 1 -- Create PA sync</b>:</p> 
<pre>&lt; HCI Command: LE Periodic Advertising Create Sync (0x08|0x0044) plen 14  #100 [hci0] 0.100003
      Options: 0x0000
      SID: 0x01
      Adv Address Type: Public (0x00)
      Adv Address: XX:XX:XX:XX:XX:XX
      Skip: 0x0000
      Sync Timeout: 2000 msec (0x00c8)
      Sync CTE Type: 0x0000
</pre>
<p><b>Step 2 -- PA Sync Established</b> (sync handle assigned):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 16                 #105 [hci0] 0.150003
      LE Periodic Advertising Sync Established (0x0e)
        Status: Success (0x00)
        Sync Handle: 0x0001
        Advertising SID: 0x01
        Advertiser Address Type: Public (0x00)
        Advertiser Address: XX:XX:XX:XX:XX:XX
        Advertiser PHY: LE 2M PHY (0x02)
        Periodic Advertising Interval: 10.000 msec (0x0008)
        Advertiser Clock Accuracy: 0x05
</pre>
<p><b>Step 3 -- PA Reports</b> (contain BASE data):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 80                 #110 [hci0] 0.200003
      LE Periodic Advertising Report (0x0f)
        Sync Handle: 0x0001
        ...
        Service Data: Basic Audio Announcement (0x1851)
</pre>
<p><b>Step 4 -- BIG Info Advertising Report</b> (critical gate):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 24                 #120 [hci0] 0.300003
      LE BIG Info Advertising Report (0x22)
        Sync Handle: 0x0001
        Number BIS: 2
        NSE: 4
        ISO Interval: 10.000 msec (0x0008)
        BN: 2
        PTO: 1
        IRC: 2
        Maximum PDU: 120
        SDU Interval: 10000 us
        Maximum SDU: 120
        PHY: LE 2M PHY (0x02)
        Framing: Unframed (0x00)
        Encryption: 0x00
</pre>
<p>This event is generated by the controller each time it receives a periodic advertising packet that contains BIG Info. It provides all parameters the receiver needs to decide whether to sync to the BIG. Key fields:</p> <ul> <li><b>Number BIS</b> -- how many BIS streams are available.</li> <li><b>SDU Interval</b> and <b>Maximum SDU</b> -- audio frame timing and size.</li> <li><b>Encryption</b> -- whether a Broadcast Code is required (0x01) or not (0x00). If encrypted, the receiver must supply the correct Broadcast Code in <b>LE BIG Create Sync</b>.</li> <li><b>Sync Handle</b> -- must match a currently active PA sync.</li>
</ul><p><b>Step 5 -- BIG Create Sync</b> (using sync handle + BIG Info):</p> 
<pre>&lt; HCI Command: LE BIG Create Sync (0x08|0x006b) plen 15  #130 [hci0] 0.400003
      BIG Handle: 0x00
      BIG Sync Handle: 0x0001
      Encryption: Unencrypted (0x00)
      Broadcast Code: 00000000000000000000000000000000
      Maximum Number Subevents: 0x00
      Timeout: 2000 ms (0x00c8)
      Number of BIS: 2
      BIS: 0x01
      BIS: 0x02
</pre>
<p><b>Step 6 -- BIG Sync Established</b>:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 20                 #135 [hci0] 0.450003
      LE BIG Sync Established (0x1d)
        Status: Success (0x00)
        BIG Handle: 0x00
        Transport Latency: 10000 us
        NSE: 4
        BN: 2
        PTO: 1
        IRC: 2
        Maximum PDU: 120
        ISO Interval: 10.000 msec (0x0008)
        Connection Handle: 0x0010
        Connection Handle: 0x0011
</pre>
<p>On success, the controller assigns BIS connection handles (0x0010, 0x0011 above). A non-zero Status indicates failure -- common errors:</p> <ul> <li><b>0x3e</b> (Connection Failed to be Established) -- BIG parameters do not match or the BIG is no longer present.</li> <li><b>0x3f</b> (Limit Reached) -- controller resources exhausted.</li>
</ul><p><b>Step 7 -- Setup ISO Data Path</b> (for each BIS):</p> 
<pre>&lt; HCI Command: LE Setup ISO Data Path (0x08|0x006e) plen 13  #140 [hci0] 0.500003
      Connection Handle: 0x0010
      Data Path Direction: Output (Controller to Host) (0x01)
      Data Path ID: HCI (0x00)
&lt; HCI Command: LE Setup ISO Data Path (0x08|0x006e) plen 13  #145 [hci0] 0.550003
      Connection Handle: 0x0011
      Data Path Direction: Output (Controller to Host) (0x01)
      Data Path ID: HCI (0x00)
</pre>
<p><b>Step 8 -- ISO Data flows</b> on BIS handles:</p> 
<pre>&gt; ISO Data: Handle 0x0010 flags 0x02 dlen 124             #150 [hci0] 0.600003
&gt; ISO Data: Handle 0x0011 flags 0x02 dlen 124             #151 [hci0] 0.600003
</pre>
<h3>With PAST (Periodic Advertising Sync Transfer)</h3>
<p>When a Broadcast Assistant (e.g., a phone) helps a Scan Delegator (e.g., a hearing aid) sync to a broadcast, it can transfer the PA sync via PAST over an existing ACL connection. This avoids the delegator having to scan for and sync to the PA train itself.</p>
<p>The BASS (Broadcast Audio Scan Service) protocol coordinates this:</p> <dl> 
<dt>1.</dt> 
<dd>The assistant writes an <b>Add Source</b> operation to the delegator's BASS control point with <b>PA Sync</b> set to <b>0x01</b> (Synchronize via PAST).</dd> 
<dt>2.</dt> 
<dd>The delegator prepares to receive the transfer by setting PAST parameters.</dd> 
<dt>3.</dt> 
<dd>The assistant transfers its PA sync to the delegator.</dd> 
<dt>4.</dt> 
<dd>The delegator receives the PAST event with a sync handle.</dd> 
<dt>5.</dt> 
<dd>From here, the flow continues as in the non-PAST case (PA Reports → BIG Info → BIG Create Sync → etc.).</dd>
</dl><p><b>BASS Add Source</b> (assistant writes to delegator, seen in ATT):</p> 
<pre>&lt; ACL Data TX: Handle 64 flags 0x00 dlen 27               #300 [hci0] 1.000003
      ATT: Write Command (0x52) len 22
        Handle: 0x0025
          Data: 04...
          Opcode: Add Source (0x04)
            Advertiser Address Type: Public (0x00)
            Advertiser Address: XX:XX:XX:XX:XX:XX
            Advertising SID: 0x01
            PA Sync: Synchronize to PA - PAST (0x01)
            PA Interval: 0x0008
            Number of Subgroups: 1
              BIS Sync: 0x00000003
              Metadata Length: 0
</pre>
<p>PA Sync values in the Add Source operation:</p> <ul> <li><b>0x00</b> -- Do not synchronize to PA</li> <li><b>0x01</b> -- Synchronize to PA, PAST available</li> <li><b>0x02</b> -- Synchronize to PA, PAST not available (delegator must scan and sync directly)</li>
</ul><p><b>PAST Parameters</b> (delegator prepares to receive transfer):</p> 
<pre>&lt; HCI Command: LE Periodic Advertising Sync Transfer Parameters (0x08|0x005c) plen 8  #310 [hci0] 1.100003
      Connection handle: 64
      Mode: Enabled with report events enabled (0x02)
      Skip: 0x00
      Sync timeout: 2000 msec (0x00c8)
      Sync CTE Type: 0x0000
</pre>
<p><b>PAST Transfer</b> (assistant sends its PA sync):</p> 
<pre>&lt; HCI Command: LE Periodic Advertising Sync Transfer (0x08|0x005a) plen 6  #320 [hci0] 1.200003
      Connection handle: 64
      Service data: 0x0001
      Sync handle: 1
</pre>
<p><b>PAST Received</b> (delegator gets the sync handle):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 19                 #325 [hci0] 1.250003
      LE Periodic Advertising Sync Transfer Received (0x18)
        Status: Success (0x00)
        Handle: 64
        Connection handle: 64
        Service data: 0x0001
        Sync handle: 1
        SID: 0x01
        Address type: Public (0x00)
        Address: XX:XX:XX:XX:XX:XX
        PHY: LE 2M PHY (0x02)
        Periodic advertising Interval: 10.000
        Clock Accuracy: 0x05
</pre>
<p>On success, the delegator now has a PA sync (<b>Sync handle: 1</b>) and will begin receiving PA Reports and BIG Info events, continuing from step 3 of the non-PAST flow above.</p>
<p><b>Note:</b></p> <p><b>Race condition</b>: The PAST Parameters command must be sent <b>before</b> the assistant sends the PAST Transfer. In BlueZ, the PA sync state in BASS is set after probing completes to avoid the remote sending PAST before the kernel has enabled PAST Parameters on the HCI level.</p><h3>BIG Sync Teardown</h3>
<p><b>Receiver-initiated teardown</b> -- the receiver terminates its BIG sync:</p> 
<pre>&lt; HCI Command: LE BIG Terminate Sync (0x08|0x006c) plen 1  #500 [hci0] 5.000003
      BIG Handle: 0x00
&gt; HCI Event: Command Complete (0x0e) plen 5               #501 [hci0] 5.001003
      LE BIG Terminate Sync (0x08|0x006c) ncmd 1
        Status: Success (0x00)
        BIG Handle: 0x00
</pre>
<p><b>Broadcaster-initiated teardown</b> -- the broadcaster terminates its BIG, and the receiver gets a BIG Sync Lost event:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 2                  #510 [hci0] 6.000003
      LE BIG Sync Lost (0x1e)
        BIG Handle: 0x00
        Reason: Connection Terminated By Local Host (0x16)
</pre>
<p>The <b>Reason</b> field indicates why sync was lost:</p> <ul> <li><b>0x08</b> (Connection Timeout) -- BIG packets not received within the sync timeout.</li> <li><b>0x13</b> (Remote User Terminated Connection) -- broadcaster stopped the BIG intentionally.</li> <li><b>0x16</b> (Connection Terminated By Local Host) -- local controller terminated.</li> <li><b>0x3e</b> (Connection Failed to be Established) -- could not establish sync initially.</li>
</ul><p><b>Source-side BIG termination</b> (broadcaster tears down):</p> 
<pre>&lt; HCI Command: LE Terminate BIG (0x08|0x006a) plen 2      #520 [hci0] 7.000003
      BIG Handle: 0x00
      Reason: Connection Terminated By Local Host (0x16)
&gt; HCI Event: LE Meta Event (0x3e) plen 2                  #521 [hci0] 7.001003
      LE BIG Terminate (0x1c)
        BIG Handle: 0x00
        Reason: Connection Terminated By Local Host (0x16)
</pre>
<h3>BIG Sync Failure Diagnosis</h3>
<p>When analyzing a trace where BIG sync fails, check the following in order:</p> <dl> 
<dt>1.</dt> 
<dd><b>Is PA sync established?</b> -- Look for <b>LE Periodic Advertising</b> <b>Sync Established</b> with <b>Status: Success</b>. If missing, the receiver never synced to the PA train.</dd> 
<dt>2.</dt> 
<dd><b>Are PA Reports arriving?</b> -- Look for <b>LE Periodic Advertising</b> <b>Report</b> events. If absent after PA sync, the PA train may have been lost.</dd> 
<dt>3.</dt> 
<dd><b>Is BIG Info received?</b> -- Look for <b>LE BIG Info Advertising</b> <b>Report</b>. <b>If this event never appears, the BIG does not exist</b> <b>on this PA train</b>, or the broadcaster has not yet started it. Without BIG Info, <b>LE BIG Create Sync</b> cannot be sent.</dd> 
<dt>4.</dt> 
<dd><b>Is BIG Create Sync sent?</b> -- If BIG Info was received but <b>LE BIG Create Sync</b> was never sent, the host-side logic failed to act on the BIG Info (e.g., mismatched codec, encryption mismatch, application-level issue).</dd> 
<dt>5.</dt> 
<dd><b>Does BIG Sync Established succeed?</b> -- Check the <b>Status</b> field. A non-zero status means the controller could not sync to the BIG.</dd> 
<dt>6.</dt> 
<dd><b>Is ISO Data Path set up?</b> -- Look for <b>LE Setup ISO Data Path</b> for each BIS handle from BIG Sync Established.</dd> 
<dt>7.</dt> 
<dd><b>Is ISO Data flowing?</b> -- Look for <b>ISO Data</b> packets on the BIS handles.</dd>
</dl><h3>Automating LE Audio Analysis</h3>
<p><b>Identify LE Audio activity</b>:</p> 
<pre>grep -n &quot;ASE Control Point\|ASE ID\|State:.*Codec Configured\|State:.*QoS Configured\|State:.*Enabling\|State:.*Streaming\|State:.*Releasing&quot; output.txt
</pre>
<p><b>Track ASE state transitions</b> for a specific ASE:</p> 
<pre>grep -n &quot;ASE ID:&quot; output.txt
</pre>
<p>Then examine the <b>State:</b> line following each ASE ID match.</p>
<p><b>Check codec configuration</b>:</p> 
<pre>grep -n &quot;Codec: LC3\|Sampling Frequency:\|Frame Duration:\|Frame Length:\|Audio Channel&quot; output.txt
</pre>
<p><b>Verify CIS establishment</b>:</p> 
<pre>grep -n &quot;Set CIG Parameters\|Create CIS\|CIS Established\|Setup ISO Data Path&quot; output.txt
</pre>
<p><b>Detect CIS failures</b> -- check the Status field after <b>CIS Established</b>:</p> 
<pre>grep -n &quot;CIS Established&quot; output.txt
</pre>
<p>Then examine the following line for <b>Status:</b>.</p>
<p><b>Detect broadcast audio</b>:</p> 
<pre>grep -n &quot;Basic Audio Announcement\|Create BIG\|BIG Complete\|BIG Create Sync\|BIG Sync\|BIG Info\|BIG Terminate\|BIG Sync Lost&quot; output.txt
</pre>
<p><b>Trace BIG Sync receiver flow</b> -- verify each prerequisite step:</p> 
<pre>grep -n &quot;Periodic Advertising Create Sync\|Periodic Advertising Sync Established\|BIG Info Advertising Report\|BIG Create Sync\|BIG Sync Established\|BIG Sync Lost\|BIG Terminate&quot; output.txt
</pre>
<p><b>Detect PAST-based sync</b> -- check for Periodic Advertising Sync Transfer:</p> 
<pre>grep -n &quot;Sync Transfer Parameters\|Sync Transfer (0x08\|PAST Received\|PA Sync:.*PAST\|Add Source&quot; output.txt
</pre>
<p><b>Check BIG Info arrival</b> -- the critical gate for BIG sync. If this is absent, the receiver has no BIG to sync to:</p> 
<pre>grep -n &quot;BIG Info Advertising Report&quot; output.txt
</pre>
<p><b>Full LE Audio diagnosis pattern</b>:</p>
<p><i>Unicast (CIS) flow:</i></p> <dl> 
<dt>1.</dt> 
<dd>Find PACS reads -- verify codec compatibility between devices</dd> 
<dt>2.</dt> 
<dd>Find ASE Control Point writes -- trace the Config Codec → Config QoS → Enable sequence</dd> 
<dt>3.</dt> 
<dd>Find ASE state notifications -- verify each transition succeeds</dd> 
<dt>4.</dt> 
<dd>Find CIG Parameters and CIS creation -- verify HCI-level setup</dd> 
<dt>5.</dt> 
<dd>Find <b>CIS Established</b> -- check Status for success</dd> 
<dt>6.</dt> 
<dd>Find <b>Setup ISO Data Path</b> -- verify data path configuration</dd> 
<dt>7.</dt> 
<dd>Find ISO Data packets -- confirm audio is flowing</dd> 
<dt>8.</dt> 
<dd>On failure, check ASE Control Point notification responses for error codes (Response Code and Response Reason fields)</dd>
</dl><p><i>Broadcast (BIG) receiver flow:</i></p> <dl> 
<dt>1.</dt> 
<dd>Find <b>Periodic Advertising Create Sync</b> or <b>PAST Received</b> -- how did PA sync start?</dd> 
<dt>2.</dt> 
<dd>Find <b>Periodic Advertising Sync Established</b> or <b>PAST Received</b> with <b>Status: Success</b> -- is PA synced?</dd> 
<dt>3.</dt> 
<dd>Find <b>Periodic Advertising Report</b> with <b>Basic Audio Announcement</b> -- is BASE data arriving?</dd> 
<dt>4.</dt> 
<dd>Find <b>BIG Info Advertising Report</b> -- <b>critical</b>: does the BIG exist? If missing, the BIG cannot be synced.</dd> 
<dt>5.</dt> 
<dd>Find <b>BIG Create Sync</b> -- did the host request BIG sync?</dd> 
<dt>6.</dt> 
<dd>Find <b>BIG Sync Established</b> -- check <b>Status</b> for success.</dd> 
<dt>7.</dt> 
<dd>Find <b>Setup ISO Data Path</b> for each BIS handle.</dd> 
<dt>8.</dt> 
<dd>Find <b>ISO Data</b> on BIS handles -- confirm audio is flowing.</dd> 
<dt>9.</dt> 
<dd>On failure, check for <b>BIG Sync Lost</b> and examine <b>Reason</b>.</dd>
</dl><h2>CHANNEL SOUNDING PROTOCOL FLOW</h2>
<p>Channel Sounding (CS) enables precise distance measurement between two Bluetooth LE devices. It uses dedicated HCI commands and events to configure and execute measurement procedures that exchange tones and timing packets on multiple channels. btmon fully decodes all CS operations including step-level result data.</p>
<p>CS uses two roles: the <b>Initiator</b> sends CS packets first in each step, and the <b>Reflector</b> responds. Both devices must support CS (feature bits 46--48 in the LE feature set).</p> <h3>Capability Exchange</h3>
<p>Before any CS activity, both devices must learn each other's CS capabilities. The local controller's capabilities are read once, and the remote device's capabilities are fetched over the air.</p>
<p><b>Read local CS capabilities</b>:</p> 
<pre>&lt; HCI Command: LE CS Read Local Supported Capabilities (0x08|0x0089) plen 0  #100 [hci0]
&gt; HCI Event: Command Complete (0x0e) plen 42                 #101 [hci0]
      LE CS Read Local Supported Capabilities (0x08|0x0089) ncmd 1
        Status: Success (0x00)
        Num Config Supported: 4
        Max Consecutive Procedures Supported: 255
        Num Antennas Supported: 2
        Max Antenna Paths Supported: 4
        Roles Supported: 0x03
          Initiator
          Reflector
        Modes Supported: 0x03
        RTT Capability: 0x03
        RTT AA Only N: 10
        RTT Sounding N: 10
        RTT Random Payload N: 10
        CS Sync PHYs Supported: 0x02
          LE 2M
        T_IP1 Times Supported: 0x0005
          10 us
          30 us
        T_IP2 Times Supported: 0x0005
          10 us
          30 us
        T_FCS Times Supported: 0x0009
          15 us
          50 us
        T_PM Times Supported: 0x0003
          10 us
          20 us
</pre>
<p>Key capability fields:</p> <ul> <li><b>Roles Supported</b> -- Bitmask: bit 0 = Initiator, bit 1 = Reflector. A device must support at least one role.</li> <li><b>Modes Supported</b> -- Bitmask of CS measurement modes the controller can perform (Mode 1 = RTT, Mode 2 = PBR tone, Mode 3 = both).</li> <li><b>CS Sync PHYs</b> -- Physical layers available for CS sync exchange. <b>LE 2M</b> is the most common.</li> <li><b>Num Antennas / Max Antenna Paths</b> -- Determines multi-antenna Phase-Based Ranging capability.</li> <li><b>T_IP / T_FCS / T_PM times</b> -- Timing parameters the controller supports for inter-step and tone durations.</li>
</ul><p><b>Read remote CS capabilities</b> (over the air via LL):</p> 
<pre>&lt; HCI Command: LE CS Read Remote Supported Capabilities (0x08|0x008a) plen 2  #110 [hci0]
      Handle: 2048
&gt; HCI Event: Command Status (0x0f) plen 4                   #111 [hci0]
      LE CS Read Remote Supported Capabilities (0x08|0x008a) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 42                   #115 [hci0]
      LE CS Read Remote Supported Capabilities Complete (0x2c)
        Status: Success (0x00)
        Handle: 2048
        Num Config Supported: 4
        Max Consecutive Procedures Supported: 128
        Num Antennas Supported: 1
        Max Antenna Paths Supported: 1
        Roles Supported: 0x03
          Initiator
          Reflector
        Modes Supported: 0x03
        ...
</pre>
<p>This is an asynchronous command -- the controller sends Command Status immediately, then the completion event arrives after the LL exchange. If this fails with a non-zero status, the remote device may not support CS or the connection may have dropped.</p>
<p>Cached capabilities can be written directly instead of reading over the air, using <b>LE CS Write Cached Remote Supported Capabilities</b>.</p> <h3>Security Enable</h3>
<p>CS security must be enabled on the connection before creating configurations. This performs a CS security start procedure over the LL to exchange nonces:</p> 
<pre>&lt; HCI Command: LE CS Security Enable (0x08|0x008c) plen 2   #120 [hci0]
      Handle: 2048
&gt; HCI Event: Command Status (0x0f) plen 4                   #121 [hci0]
      LE CS Security Enable (0x08|0x008c) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 3                    #125 [hci0]
      LE CS Security Enable Complete (0x2e)
        Status: Success (0x00)
        Handle: 2048
</pre>
<p>Security Enable must complete successfully before configuration or procedure commands. If this fails, the link may lack encryption or the remote does not support CS security.</p> <h3>Default Settings</h3>
<p>Default settings configure which roles the local device is willing to accept and the antenna/power preferences for this connection:</p> 
<pre>&lt; HCI Command: LE CS Set Default Settings (0x08|0x008d) plen 5  #130 [hci0]
      Handle: 2048
      Role Enable: 0x03
        Initiator
        Reflector
      CS Sync Antenna Selection: 0x01
      Max TX Power: 20
&gt; HCI Event: Command Complete (0x0e) plen 5                 #131 [hci0]
      LE CS Set Default Settings (0x08|0x008d) ncmd 1
        Status: Success (0x00)
        Handle: 2048
</pre>
<ul> <li><b>Role Enable</b> -- Bitmask of roles the device is willing to perform. Both sides typically enable both roles for flexibility.</li> <li><b>CS Sync Antenna Selection</b> -- Preferred antenna for CS sync exchange.</li> <li><b>Max TX Power</b> -- Upper bound on transmit power for CS procedures (dBm, signed).</li>
</ul><h3>FAE Table Exchange</h3>
<p>The Frequency Actuation Error (FAE) table contains per-channel calibration data that improves distance accuracy. Like capabilities, it can be read from the remote or written from a cache.</p>
<p><b>Read remote FAE table</b>:</p> 
<pre>&lt; HCI Command: LE CS Read Remote FAE Table (0x08|0x008e) plen 2  #135 [hci0]
      Handle: 2048
&gt; HCI Event: Command Status (0x0f) plen 4                   #136 [hci0]
      LE CS Read Remote FAE Table (0x08|0x008e) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 75                   #140 [hci0]
      LE CS Read Remote FAE Table Complete (0x2d)
        Status: Success (0x00)
        Handle: 2048
</pre>
<p>The FAE table is 72 bytes (one byte per channel). Values are signed offsets in 0.5 ppm units. A value of <b>0x7f</b> means the channel is unused or not measured.</p> <h3>Configuration</h3>
<p>A CS configuration defines the measurement parameters: mode, role, channel map, and step counts. Up to 4 configurations can exist simultaneously per connection (<b>config_id</b> 0--3).</p>
<p><b>Create a CS configuration</b>:</p> 
<pre>&lt; HCI Command: LE CS Create Config (0x08|0x0090) plen 20    #150 [hci0]
      Handle: 2048
      Config ID: 0
      Create Context: 0x00
      Main Mode Type: 0x01
      Sub Mode Type: 0xff
      Min Main Mode Steps: 2
      Max Main Mode Steps: 5
      Main Mode Repetition: 0
      Mode 0 Steps: 3
      Role: Initiator (0x00)
      RTT Type: 0x01
      CS Sync PHY: LE 2M (0x01)
      Channel Map: ffffffffff7f0000000000000000
      Channel Map Repetition: 1
      Channel Selection Type: 0x00
      Ch3c Shape: 0x00
      Ch3c Jump: 0x00
&gt; HCI Event: Command Status (0x0f) plen 4                   #151 [hci0]
      LE CS Create Config (0x08|0x0090) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 30                   #155 [hci0]
      LE CS Config Complete (0x2f)
        Status: Success (0x00)
        Handle: 2048
        Config ID: 0
        Action: 0x00
        Main Mode Type: 0x01
        Sub Mode Type: 0xff
        Min Main Mode Steps: 2
        Max Main Mode Steps: 5
        Main Mode Repetition: 0
        Mode 0 Steps: 3
        Role: Initiator (0x00)
        RTT Type: 0x01
        CS Sync PHY: LE 2M (0x01)
        Channel Map: ffffffffff7f0000000000000000
        Channel Map Repetition: 1
        Channel Selection Type: 0x00
        Ch3c Shape: 0x00
        Ch3c Jump: 0x00
        T_IP1 Time: 30 us
        T_IP2 Time: 30 us
        T_FCS Time: 50 us
        T_PM Time: 10 us
</pre>
<p>Key configuration fields:</p> <ul> <li><b>Main Mode Type</b> -- The primary CS measurement mode: <b>0x01</b> = Mode 1 (RTT only), <b>0x02</b> = Mode 2 (PBR/tone only), <b>0x03</b> = Mode 3 (RTT + PBR combined).</li> <li><b>Sub Mode Type</b> -- Secondary mode interleaved with main mode. <b>0xff</b> = no sub mode.</li> <li><b>Mode 0 Steps</b> -- Number of frequency calibration (sync) steps per subevent. Mode 0 is always present for frequency offset compensation.</li> <li><b>Main/Min/Max Mode Steps</b> -- Controls how many measurement steps are performed per subevent.</li> <li><b>Role</b> -- <b>0x00</b> = Initiator, <b>0x01</b> = Reflector. This is the local device's role in this configuration.</li> <li><b>RTT Type</b> -- Round-trip time measurement variant (AA only, sounding sequence, random sequence).</li> <li><b>Channel Map</b> -- 10-byte bitmask of channels available for CS. Must have at least 15 channels enabled.</li> <li><b>T_IP1/T_IP2/T_FCS/T_PM</b> -- Timing parameters selected by the controller from the intersection of both devices' capabilities. Reported in the Config Complete event.</li>
</ul><p>The Config Complete event confirms the negotiated parameters. The controller may adjust timing values based on both devices' capabilities.</p>
<p><b>Remove a CS configuration</b>:</p> 
<pre>&lt; HCI Command: LE CS Remove Config (0x08|0x0091) plen 3     #160 [hci0]
      Handle: 2048
      Config ID: 0
&gt; HCI Event: Command Status (0x0f) plen 4                   #161 [hci0]
      LE CS Remove Config (0x08|0x0091) ncmd 1
        Status: Success (0x00)
</pre>
<h3>Procedure Parameters</h3>
<p>Before enabling a procedure, its scheduling and antenna parameters are configured:</p> 
<pre>&lt; HCI Command: LE CS Set Procedure Parameters (0x08|0x0093) plen 16  #170 [hci0]
      Handle: 2048
      Config ID: 0
      Max Procedure Len: 200
      Min Procedure Interval: 10
      Max Procedure Interval: 20
      Max Procedure Count: 0
      Min Subevent Len: 5000 us
      Max Subevent Len: 10000 us
      Tone Antenna Config Selection: 0x01
      PHY: LE 2M (0x02)
      TX Power Delta: 0
      Preferred Peer Antenna: 0x01
      SNR Control Initiator: 0x00
      SNR Control Reflector: 0x00
&gt; HCI Event: Command Complete (0x0e) plen 5                 #171 [hci0]
      LE CS Set Procedure Parameters (0x08|0x0093) ncmd 1
        Status: Success (0x00)
        Handle: 2048
</pre>
<ul> <li><b>Max Procedure Len</b> -- Maximum duration of a single CS procedure in units of 0.625 ms.</li> <li><b>Procedure Interval</b> -- Spacing between repeated procedures (in connection events).</li> <li><b>Max Procedure Count</b> -- <b>0</b> means indefinite repetition until explicitly disabled.</li> <li><b>Subevent Len</b> -- Duration bounds for each subevent within a procedure (in microseconds, 24-bit).</li> <li><b>Tone Antenna Config Selection</b> -- Which antenna pattern to use for tone exchange.</li> <li><b>SNR Control</b> -- Signal-to-noise ratio requirements for Initiator and Reflector.</li>
</ul><h3>Procedure Enable / Disable</h3>
<p>Once configuration and parameters are set, the CS procedure is started and stopped with enable/disable commands.</p>
<p><b>Enable a CS procedure</b>:</p> 
<pre>&lt; HCI Command: LE CS Procedure Enable (0x08|0x0094) plen 4  #180 [hci0]
      Handle: 2048
      Config ID: 0
      Enable: 0x01
&gt; HCI Event: Command Status (0x0f) plen 4                   #181 [hci0]
      LE CS Procedure Enable (0x08|0x0094) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 20                   #185 [hci0]
      LE CS Procedure Enable Complete (0x30)
        Status: Success (0x00)
        Handle: 2048
        Config ID: 0
        State: 0x01
        Tone Antenna Config Selection: 0x01
        Selected TX Power: 12
        Subevent Len: 5000 us
        Subevents Per Event: 2
        Subevent Interval: 3750
        Event Interval: 10
        Procedure Interval: 10
        Procedure Count: 100
        Max Procedure Len: 200
</pre>
<p>The Procedure Enable Complete event confirms the actual scheduling parameters chosen by the controller. Important fields:</p> <ul> <li><b>State</b> -- <b>0x01</b> = procedure enabled, <b>0x00</b> = disabled.</li> <li><b>Subevents Per Event</b> -- How many subevents fit in each connection event.</li> <li><b>Procedure Count</b> -- Actual number of procedures that will be executed (may differ from the requested maximum).</li>
</ul><p><b>Disable a CS procedure</b>:</p> 
<pre>&lt; HCI Command: LE CS Procedure Enable (0x08|0x0094) plen 4  #300 [hci0]
      Handle: 2048
      Config ID: 0
      Enable: 0x00
&gt; HCI Event: Command Status (0x0f) plen 4                   #301 [hci0]
      LE CS Procedure Enable (0x08|0x0094) ncmd 1
        Status: Success (0x00)
&gt; HCI Event: LE Meta Event (0x3e) plen 20                   #305 [hci0]
      LE CS Procedure Enable Complete (0x30)
        Status: Success (0x00)
        Handle: 2048
        Config ID: 0
        State: 0x00
        ...
</pre>
<h3>Channel Classification</h3>
<p>The host can restrict which channels CS uses by marking noisy channels as unused:</p> 
<pre>&lt; HCI Command: LE CS Set Channel Classification (0x08|0x0092) plen 10  #145 [hci0]
      Channel Map: ffffffffff7f0000000000
&gt; HCI Event: Command Complete (0x0e) plen 1                 #146 [hci0]
      LE CS Set Channel Classification (0x08|0x0092) ncmd 1
        Status: Success (0x00)
</pre>
<p>The channel map is a 10-byte (80-bit) bitmask. Bit N = 1 means channel N is available for CS. At least 15 channels must remain enabled or the procedure will abort.</p> <h3>Subevent Results</h3>
<p>While a CS procedure is running, the controller reports measurement results via subevent result events. Each subevent contains multiple steps, and each step contains mode-specific measurement data.</p>
<p><b>Subevent Result</b>:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 50                   #200 [hci0]
      LE CS Subevent Result (0x31)
        Handle: 2048
        Config ID: 0
        Start ACL Conn Event Counter: 1200
        Procedure Counter: 0
        Frequency Compensation: 0x0000
        Reference Power Level: -20
        Procedure Done Status: Partial results (0x01)
        Subevent Done Status: All results complete (0x00)
        Abort Reason: 0x00
        Num Antenna Paths: 1
        Num Steps Reported: 8
        Step Data:
          Mode: 0  Channel: 10  Length: 5
            Packet Quality: 0x00
            Packet RSSI: -45
            Packet Antenna: 0
            Measured Freq Offset: 150
          Mode: 1  Channel: 20  Length: 6
            Packet Quality: 0x00
            Packet NADM: Attack is extremely unlikely (0x00)
            Packet RSSI: -42
            ToA/ToD: 1234
            Packet Antenna: 0
          Mode: 2  Channel: 30  Length: 5
            Antenna Permutation Index: 0
              PCT[0]: I=1024, Q=-512
              Tone Quality: High (0x00)
          ...
</pre>
<p>Result events can be split across multiple events when data is large:</p>
<p><b>Subevent Result Continue</b> (continuation fragment):</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 40                   #202 [hci0]
      LE CS Subevent Result Continue (0x32)
        Handle: 2048
        Config ID: 0
        Procedure Done Status: Partial results (0x01)
        Subevent Done Status: All results complete (0x00)
        Abort Reason: 0x00
        Num Antenna Paths: 1
        Num Steps Reported: 4
        Step Data:
          ...
</pre>
<h3>CS Step Modes</h3>
<p>Each CS subevent consists of steps executed on different channels. Each step operates in one of four modes:</p>
<p><b>Mode 0 -- Frequency Calibration (CS Sync)</b></p>
<p>Mode 0 steps are always present at the start of each subevent. They exchange a known CS sync sequence to calibrate frequency offsets between the two devices.</p>
<p>Fields reported:</p> <ul> <li><b>Packet Quality</b> -- <b>0x00</b> = CS Access Address matched, <b>0x01</b> = bit errors detected, <b>0x02</b> = not found.</li> <li><b>Packet RSSI</b> -- Received signal strength (signed, dBm).</li> <li><b>Packet Antenna</b> -- Antenna index used.</li> <li><b>Measured Freq Offset</b> -- Frequency offset in 0.01 ppm units (15-bit value). Only present when data length is 5.</li>
</ul><p><b>Mode 1 -- Round-Trip Time (RTT)</b></p>
<p>Mode 1 measures the time-of-arrival and time-of-departure to compute round-trip delay for distance estimation.</p>
<p>Fields reported:</p> <ul> <li><b>Packet Quality</b> -- Same as Mode 0.</li> <li><b>Packet NADM</b> -- Normalized Attack Detector Metric, indicates likelihood that the RTT measurement has been tampered with:</li>
</ul> <ul> <li><b>0x00</b> = attack extremely unlikely</li> <li><b>0x01</b> = attack very unlikely</li> <li><b>0x02</b> = attack unlikely</li> <li><b>0x03</b> = attack possible</li> <li><b>0x04</b> = attack likely</li> <li><b>0x05</b> = attack very likely</li> <li><b>0x06</b> = attack extremely likely</li> <li><b>0xff</b> = unknown</li>
</ul>
<ul> <li><b>ToA/ToD</b> -- Time-of-Arrival minus Time-of-Departure difference (signed 16-bit). <b>0x8000</b> = measurement not available.</li> <li><b>PCT1/PCT2</b> -- Phase Correction Terms (I/Q, 12 bits each). Present only with certain RTT types.</li>
</ul><p><b>Mode 2 -- Phase-Based Ranging (PBR / Tone Exchange)</b></p>
<p>Mode 2 exchanges tones for high-precision phase measurement. Multiple antenna paths can be measured simultaneously.</p>
<p>Fields reported:</p> <ul> <li><b>Antenna Permutation Index</b> -- Identifies the antenna switching pattern used.</li> <li><b>PCT</b> (per antenna path) -- Phase Correction Term with I component (bits 0--11) and Q component (bits 12--23).</li> <li><b>Tone Quality Indicator</b> -- Low nibble:</li>
</ul> <ul> <li><b>0x00</b> = high quality</li> <li><b>0x01</b> = medium quality</li> <li><b>0x02</b> = low quality</li> <li><b>0x03</b> = not available</li>
</ul>
<p>High nibble (tone extension slot):</p> <ul> <li><b>0x00</b> = not a tone extension slot</li> <li><b>0x01</b> = tone extension slot, tone not expected</li> <li><b>0x02</b> = tone extension slot, tone expected</li>
</ul>
<p><b>Mode 3 -- Combined RTT + Tone</b></p>
<p>Mode 3 combines Mode 1 and Mode 2 in a single step. The initial fields match Mode 1 (quality, NADM, RSSI, ToA/ToD, antenna), followed by Mode 2 tone data.</p> <h3>Result Status Fields</h3>
<p>Each subevent result event contains status fields that indicate whether the procedure and subevent completed normally.</p>
<p><b>Procedure Done Status</b>:</p> <ul> <li><b>0x00</b> -- All results complete for this CS procedure</li> <li><b>0x01</b> -- Partial results, more events will follow</li> <li><b>0x0f</b> -- All subsequent procedures aborted</li>
</ul><p><b>Subevent Done Status</b>:</p> <ul> <li><b>0x00</b> -- All results complete for this subevent</li> <li><b>0x01</b> -- Partial results, continuation event will follow</li> <li><b>0x0f</b> -- Current subevent aborted</li>
</ul><p><b>Abort Reason</b> (packed byte):</p>
<p>Low nibble (procedure abort reason):</p> <ul> <li><b>0x00</b> -- No abort</li> <li><b>0x01</b> -- Aborted by local Host or remote request</li> <li><b>0x02</b> -- Channel map has fewer than 15 channels</li> <li><b>0x03</b> -- Channel map update instant has passed</li> <li><b>0x0f</b> -- Unspecified reason</li>
</ul><p>High nibble (subevent abort reason):</p> <ul> <li><b>0x00</b> -- No abort</li> <li><b>0x01</b> -- Aborted by local Host or remote request</li> <li><b>0x02</b> -- No CS_SYNC (Mode 0) received</li> <li><b>0x03</b> -- Scheduling conflict or limited resources</li> <li><b>0x0f</b> -- Unspecified reason</li>
</ul><h3>CS State Machine</h3>
<p>A CS configuration transitions through these states on each device. The state is not reported explicitly in a single field -- it is inferred from the sequence of HCI commands and events:</p> 
<pre>┌──────────┐
│   IDLE   │
└────┬─────┘
     │ LE CS Read Local/Remote Supported Capabilities
     │ LE CS Security Enable Complete
     │ LE CS Set Default Settings
     ▼
┌──────────────────┐
│ CAPABILITIES     │  Both devices' CS parameters are known.
│ EXCHANGED        │  Security is established.
└────┬─────────────┘
     │ LE CS Create Config
     │ ──► LE CS Config Complete (status=0x00)
     ▼
┌──────────────────┐
│ CONFIGURED       │  Config ID N exists with negotiated params.
│ (config_id=N)    │  Can create up to 4 configs simultaneously.
└────┬─────────────┘
     │ LE CS Set Procedure Parameters
     ▼
┌──────────────────┐
│ PARAMETERS SET   │  Scheduling and antenna params are locked.
│ (config_id=N)    │
└────┬─────────────┘
     │ LE CS Procedure Enable (enable=1)
     │ ──► LE CS Procedure Enable Complete (state=1)
     ▼
┌──────────────────┐
│ PROCEDURE        │  Controller is actively measuring.
│ RUNNING          │  Subevent Result events stream in.
│ (config_id=N)    │
└────┬─────────────┘
     │ LE CS Procedure Enable (enable=0)
     │ ──► LE CS Procedure Enable Complete (state=0)
     ▼
┌──────────────────┐
│ CONFIGURED       │  Config still exists, can re-enable.
│ (config_id=N)    │
└────┬─────────────┘
     │ LE CS Remove Config
     ▼
┌──────────┐
│   IDLE   │
└──────────┘
</pre>
<p>Multiple configurations can coexist. Removing one config does not affect others.</p> <h3>Typical CS Setup Sequence</h3>
<p>A complete HCI-only CS distance measurement session follows this flow. The left column shows the Host ──► Controller commands, and the right column shows the resulting state:</p> 
<pre> Host ──► Controller                            State
═══════════════════════════════════════════════════════════════
 LE CS Read Local Supported Capabilities        IDLE
   ◄── Command Complete (capabilities)
                                                │
 LE CS Read Remote Supported Capabilities       │
   ◄── Command Status                           │
   ◄── LE CS Read Remote Supp. Cap. Complete    │
                                                │
 LE CS Security Enable                          │
   ◄── Command Status                           │
   ◄── LE CS Security Enable Complete           │
                                                │
 LE CS Set Default Settings                     │
   ◄── Command Complete                         ▼
                                                CAPABILITIES EXCHANGED
 LE CS Read Remote FAE Table        (optional)  │
   ◄── LE CS Read Remote FAE Complete           │
                                                │
 LE CS Set Channel Classification   (optional)  │
   ◄── Command Complete                         │
                                                │
 LE CS Create Config (config_id=0)              │
   ◄── Command Status                           │
   ◄── LE CS Config Complete                    ▼
                                                CONFIGURED (id=0)
 LE CS Set Procedure Parameters (config_id=0)   │
   ◄── Command Complete                         ▼
                                                PARAMETERS SET (id=0)
 LE CS Procedure Enable (id=0, enable=1)        │
   ◄── Command Status                           │
   ◄── LE CS Procedure Enable Complete (state=1)▼
                                                PROCEDURE RUNNING (id=0)
   ◄── LE CS Subevent Result        ┐           │
   ◄── LE CS Subevent Result Cont.  │(repeated) │
   ◄── LE CS Subevent Result        ┘           │
                                                │
 LE CS Procedure Enable (id=0, enable=0)        │
   ◄── Command Status                           │
   ◄── LE CS Procedure Enable Complete (state=0)▼
                                                CONFIGURED (id=0)
 LE CS Remove Config (id=0)         (optional)  │
   ◄── Command Status                           ▼
                                                IDLE
</pre>
<p>Steps above the first <b>LE CS Create Config</b> are one-time setup per connection. The config/params/enable/disable cycle can be repeated.</p> <h3>CS Test Mode</h3>
<p>CS Test mode allows the controller to run CS procedures without a remote device, for manufacturing and validation purposes:</p> 
<pre>&lt; HCI Command: LE CS Test (0x08|0x0095) plen 34             #400 [hci0]
      Main Mode Type: 0x01
      Sub Mode Type: 0xff
      Main Mode Repetition: 0
      Mode 0 Steps: 3
      Role: Initiator (0x00)
      RTT Type: 0x01
      CS Sync PHY: LE 2M (0x01)
      CS Sync Antenna Selection: 0x01
      Subevent Len: 5000 us
      Subevent Interval: 0
      Max Num Subevents: 1
      Transmit Power Level: 10
      T_IP1 Time: 30 us
      T_IP2 Time: 30 us
      T_FCS Time: 50 us
      T_PM Time: 10 us
      T_SW Time: 0 us
      Tone Antenna Config Selection: 0x01
      SNR Control Initiator: 0x00
      SNR Control Reflector: 0x00
      DRBG Nonce: 0x0000
      Channel Map Repetition: 1
      Override Config: 0x0000
&gt; HCI Event: Command Complete (0x0e) plen 5                 #401 [hci0]
      LE CS Test (0x08|0x0095) ncmd 1
        Status: Success (0x00)
</pre>
<p>Results arrive as normal <b>LE CS Subevent Result</b> events. The test is terminated with:</p> 
<pre>&lt; HCI Command: LE CS Test End (0x08|0x0096) plen 0          #450 [hci0]
&gt; HCI Event: LE Meta Event (0x3e) plen 1                    #451 [hci0]
      LE CS Test End Complete (0x33)
        Status: Success (0x00)
</pre>
<h3>Common Issues</h3> <dl> 
<dt><b><b>Security Enable fails</b></b></dt> 
<dd>The connection must be encrypted before CS Security Enable. Check that SMP pairing and LE Encrypt have completed. Also verify both devices advertise CS support in their LE feature set.</dd> 
<dt><b><b>Config Complete with error</b></b></dt> 
<dd>The controller may reject a configuration if the requested parameters are incompatible with the intersection of both devices' capabilities. Check that main mode, PHY, and timing parameters fall within both devices' supported ranges.</dd> 
<dt><b><b>Channel map too small</b></b></dt> 
<dd>CS requires at least 15 channels. If channel classification or interference eliminates too many channels, the procedure aborts with abort reason <b>0x02</b> (low nibble).</dd> 
<dt><b><b>No Mode 0 sync received</b></b></dt> 
<dd>Subevent abort reason <b>0x02</b> (high nibble) means the Initiator's Mode 0 sync packet was not received by the Reflector (or vice versa). This indicates an RF issue, scheduling miss, or device out of range.</dd> 
<dt><b><b>Procedure aborted by host</b></b></dt> 
<dd>Abort reason <b>0x01</b> in either nibble means the local host or remote device requested termination, typically via Procedure Enable with enable=0.</dd> 
<dt><b><b>ToA/ToD not available (0x8000)</b></b></dt> 
<dd>The controller could not compute a valid time measurement for this step. Common with weak signals or when the CS Access Address was not detected (packet quality = 0x02).</dd>
</dl><h2>RANGING SERVICE (RAS) / RANGING PROFILE (RAP)</h2>
<p>The Ranging Service (RAS) is a GATT service that transfers CS measurement data between devices at the application layer. It complements the HCI-level CS procedure by providing a standardized way to exchange, acknowledge, and retrieve ranging results over ATT. The Ranging Profile (RAP) defines how a device discovers and interacts with RAS on a remote device.</p>
<p>btmon decodes all RAS characteristics automatically when it sees ATT operations on the RAS UUIDs.</p>
<p>RAS Service UUID: <b>0x185B</b></p> <h3>RAS Characteristics</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Characteristic</td> <td style="border-right-style: solid;">UUID</td> <td style="border-right-style: solid;">Properties</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RAS Features</td> <td style="border-right-style: solid;">0x2C14</td> <td style="border-right-style: solid;">Read</td> <td>Bitmask of supported RAS capabilities</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RAS Real-time Ranging Data</td> <td style="border-right-style: solid;">0x2C15</td> <td style="border-right-style: solid;">Notify, Indicate</td> <td>Streaming ranging results as they are produced</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RAS On-demand Ranging Data</td> <td style="border-right-style: solid;">0x2C16</td> <td style="border-right-style: solid;">Notify, Indicate</td> <td>Ranging results retrieved on request</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RAS Control Point</td> <td style="border-right-style: solid;">0x2C17</td> <td style="border-right-style: solid;">Write Without Response, Indicate</td> <td>Command interface for data retrieval and filtering</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RAS Ranging Data Ready</td> <td style="border-right-style: solid;">0x2C18</td> <td style="border-right-style: solid;">Read, Notify, Indicate</td> <td>Signals that a new ranging dataset is available</td> </tr> <tr> <td style="border-right-style: solid;">RAS Ranging Data Overwritten</td> <td style="border-right-style: solid;">0x2C19</td> <td style="border-right-style: solid;">Read, Notify, Indicate</td> <td>Signals that a stored dataset was overwritten</td> </tr>
</table>
<p>All characteristics except RAS Features use Client Characteristic Configuration (CCC) descriptors to enable notifications/indications. The typical GATT attribute layout uses 18 handles total.</p> <h3>RAS Features</h3>
<p>The RAS Features characteristic is a 4-byte bitmask read by the client to discover the server's capabilities:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 11               #200 [hci0]
      ATT: Read Response (0x0b) len 4
        Handle: 0x0003
          Features: 0x0000000f
            Real-time Ranging Data (0x00000001)
            Retrieve Lost Ranging Data Segments (0x00000002)
            Abort Operation (0x00000004)
            Filter Ranging Data (0x00000008)
</pre>
<p>Feature bits:</p> <ul> <li><b>Bit 0</b> -- Real-time Ranging Data: the server can stream results via the Real-time Ranging Data characteristic as CS procedures run.</li> <li><b>Bit 1</b> -- Retrieve Lost Ranging Data Segments: the client can request retransmission of missing data segments.</li> <li><b>Bit 2</b> -- Abort Operation: the client can cancel an in-progress data transfer.</li> <li><b>Bit 3</b> -- Filter Ranging Data: the client can configure which fields are included in ranging data notifications.</li>
</ul><h3>RAS Ranging Data Ready</h3>
<p>When a CS procedure completes and results are stored, the server notifies the client that data is available for retrieval:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9                #250 [hci0]
      ATT: Handle Value Notification (0x1b) len 2
        Handle: 0x000e
          Counter: 42
</pre>
<p>The counter value identifies the specific ranging dataset. The client uses this counter in subsequent Control Point commands to request or acknowledge the data.</p> <h3>RAS Ranging Data Overwritten</h3>
<p>If the server's buffer is full and older results are discarded, this characteristic notifies the client:</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 9                #260 [hci0]
      ATT: Handle Value Notification (0x1b) len 2
        Handle: 0x0011
          Overwritten Count: 38
</pre>
<p>This tells the client that ranging data with counter value 38 (and possibly earlier) has been overwritten and can no longer be retrieved.</p> <h3>RAS Control Point</h3>
<p>The RAS Control Point is the command interface for managing ranging data transfers. The client writes commands, and the server responds via indications on the same characteristic.</p>
<p><b>Opcodes:</b></p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Opcode</td> <td style="border-right-style: solid;">Command</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td style="border-right-style: solid;">Get Ranging Data</td> <td>Request on-demand transfer of a specific dataset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">ACK Ranging Data</td> <td>Acknowledge receipt of a dataset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Retrieve Lost Ranging Data Segments</td> <td>Re-request specific missing segments</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Abort Operation</td> <td>Cancel an in-progress data transfer</td> </tr> <tr> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Set Filter</td> <td>Configure which data fields are included</td> </tr>
</table>
<p><b>Get Ranging Data</b> -- requests transfer of a stored dataset:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 10               #270 [hci0]
      ATT: Write Command (0x52) len 3
        Handle: 0x000b
          Opcode: Get Ranging Data (0x00)
          Ranging Counter: 0x002a
</pre>
<p>After this command, the server sends the data as a sequence of notifications on the On-demand Ranging Data characteristic (0x2C16).</p>
<p><b>ACK Ranging Data</b> -- confirms the client received a complete dataset, allowing the server to free the buffer:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 10               #290 [hci0]
      ATT: Write Command (0x52) len 3
        Handle: 0x000b
          Opcode: ACK Ranging Data (0x01)
          Ranging Counter: 0x002a
</pre>
<p><b>Retrieve Lost Ranging Data Segments</b> -- requests retransmission of specific segments that were missed or corrupted:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 12               #295 [hci0]
      ATT: Write Command (0x52) len 5
        Handle: 0x000b
          Opcode: Retrieve Lost Ranging Data Segments (0x02)
          Ranging Counter: 0x002a
          First Segment Index: 3
          Last Segment Index: 5
</pre>
<p>A Last Segment Index of <b>0xFF</b> means &quot;all remaining segments from the first index onward.&quot;</p>
<p><b>Abort Operation</b> -- cancels any in-progress data transfer:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 8                #298 [hci0]
      ATT: Write Command (0x52) len 1
        Handle: 0x000b
          Opcode: Abort Operation (0x03)
</pre>
<p><b>Set Filter</b> -- configures which fields to include in ranging data notifications:</p> 
<pre>&lt; ACL Data TX: Handle 2048 flags 0x00 dlen 10               #265 [hci0]
      ATT: Write Command (0x52) len 3
        Handle: 0x000b
          Opcode: Set Filter (0x04)
          Filter Configuration: 0x0001
            Mode: 1
            Filter Bit Mask: 0x0000
</pre>
<p>The filter configuration is a 16-bit value: bits [1:0] select the filter mode, and bits [15:2] provide a field bitmask.</p> <h3>Ranging Data Format</h3>
<p>Both Real-time (0x2C15) and On-demand (0x2C16) Ranging Data characteristics use the same segmented data format. Large datasets are split across multiple ATT notifications.</p>
<p><b>Segmentation Header</b> (1 byte, present in every notification):</p> 
<pre>&gt; ACL Data RX: Handle 2048 flags 0x02 dlen 30               #275 [hci0]
      ATT: Handle Value Notification (0x1b) len 25
        Handle: 0x0005
          Segmentation Header: 0x01
            First Segment: True
            Last Segment: False
            Segment Index: 0
          Ranging Data Body:
            Ranging Counter: 0x02a
            Configuration ID: 0
            Selected TX Power: 12 dBm
            Antenna Paths Mask: 0x03
              Antenna Path 1 (0x01)
              Antenna Path 2 (0x02)
            Subevent #0:
              Start ACL Connection Event: 1200
              Frequency Compensation: 150 (0.01 ppm)
              Ranging Done Status: Partial results (0x1)
              Subevent Done Status: All results complete (0x0)
              Ranging Abort Reason: No abort (0x0)
              Subevent Abort Reason: No abort (0x0)
              Reference Power Level: -20 dBm
              Number of Steps Reported: 8
          Remaining Ranging Data Segment: ...
</pre>
<p>Segmentation header fields:</p> <ul> <li><b>First Segment</b> (bit 0) -- <b>True</b> for the first notification of a dataset. Only the first segment contains the Ranging Header.</li> <li><b>Last Segment</b> (bit 1) -- <b>True</b> for the final notification. When both bits are set, the entire dataset fits in one notification.</li> <li><b>Segment Index</b> (bits [7:2]) -- Sequential index for reassembly.</li>
</ul><p><b>Ranging Header</b> (4 bytes, only in first segment):</p> <ul> <li><b>Ranging Counter</b> (bits [11:0]) -- Matches the counter from the Data Ready notification; identifies the CS procedure instance.</li> <li><b>Configuration ID</b> (bits [15:12]) -- The CS configuration ID (0--3) used for this measurement.</li> <li><b>Selected TX Power</b> (1 byte, signed) -- Actual transmit power used, in dBm.</li> <li><b>Antenna Paths Mask</b> (1 byte) -- Bitmask indicating which antenna paths have data: bit 0 = path 1, bit 1 = path 2, etc.</li>
</ul><p><b>Subevent Header</b> (per subevent within the ranging data):</p> <ul> <li><b>Start ACL Connection Event</b> -- The ACL connection event counter at which this CS subevent started.</li> <li><b>Frequency Compensation</b> -- Measured frequency offset in 0.01 ppm units (signed 16-bit).</li> <li><b>Ranging Done Status</b> -- Same codes as HCI subevent results: <b>0x0</b> = complete, <b>0x1</b> = partial, <b>0xF</b> = aborted.</li> <li><b>Subevent Done Status</b> -- <b>0x0</b> = complete, <b>0xF</b> = aborted.</li> <li><b>Ranging/Subevent Abort Reason</b> -- Same abort reason codes as HCI: <b>0x0</b> = no abort, <b>0x1</b> = host/remote request, <b>0x2</b> = channel map / no sync, <b>0x3</b> = scheduling, <b>0xF</b> = unspecified.</li> <li><b>Reference Power Level</b> -- RSSI reference in dBm (signed).</li> <li><b>Number of Steps Reported</b> -- Count of CS step results that follow.</li>
</ul><p>The step data following the subevent header uses the same mode-specific format as HCI CS Subevent Result events (Mode 0--3), described in the CS Step Modes section above.</p>
<p>Continuation segments contain only the Segmentation Header followed by raw ranging data bytes that are reassembled with the previous segments.</p> <h3>RAS Data Transfer State Machine</h3>
<p>The RAS data transfer for a single ranging dataset transitions through these states:</p> 
<pre>┌───────────────┐
│  IDLE         │  No active data transfer.
└─────┬─────────┘
      │ Server: CS procedure completes (HCI level)
      │ Server: notifies Ranging Data Ready (counter=N)
      ▼
┌───────────────┐
│  DATA READY   │  Dataset N is buffered on server.
│  (counter=N)  │  Client has been notified.
└─────┬─────────┘
      │ Client writes: Get Ranging Data (counter=N)
      │ ── OR ── (real-time mode: automatic push)
      ▼
┌───────────────┐
│  TRANSFERRING  │  Server sends segmented notifications.
│  (counter=N)   │  Segment Index increments: 0, 1, 2, ...
└─────┬──────┬──┘
      │      │ Segment lost? Client writes:
      │      │   Retrieve Lost Segments (counter=N, first, last)
      │      │ Server re-sends missing segments.
      │      │ (loops back to TRANSFERRING)
      │      │
      │      │ Client writes: Abort Operation
      │      └──────────────────────┐
      │ Last Segment received       │
      ▼                             ▼
┌───────────────┐           ┌───────────────┐
│  COMPLETE     │           │  ABORTED      │
│  (counter=N)  │           └───────┬───────┘
└─────┬─────────┘                   │
      │ Client writes:              │
      │   ACK Ranging Data          │
      │   (counter=N)               │
      ▼                             ▼
┌───────────────┐
│  IDLE         │  Server may free buffer for counter=N.
└───────────────┘
</pre>
<p>If the server's buffer fills before the client retrieves data, a Ranging Data Overwritten notification is sent and the dataset transitions directly from DATA READY to overwritten (lost).</p> <h3>Typical RAS Data Flow</h3>
<p>A complete RAS session for on-demand data retrieval:</p> 
<pre>1. Client discovers RAS (UUID 0x185B) via GATT primary service discovery
2. Client reads RAS Features (0x2C14) to learn capabilities
3. Client enables CCC notifications on:
     - RAS Ranging Data Ready (0x2C18)
     - RAS Ranging Data Overwritten (0x2C19)
     - RAS On-demand Ranging Data (0x2C16) or
       RAS Real-time Ranging Data (0x2C15)
4. CS procedure runs (HCI level)
5. Server notifies Ranging Data Ready with counter=N
6. Client writes Control Point: Get Ranging Data (counter=N)
7. Server sends On-demand Ranging Data notifications (segmented)
8. Client writes Control Point: ACK Ranging Data (counter=N)
</pre>
<p>For real-time streaming, step 6 is skipped -- the server pushes data on the Real-time Ranging Data characteristic (0x2C15) as each CS subevent completes, using the same segmented format.</p>
<p>If segments are lost (e.g., due to ATT MTU limitations or missed notifications), the client uses Retrieve Lost Ranging Data Segments to request retransmission of specific segment indices.</p> <h3>Combined HCI + GATT Flow</h3>
<p>The following chart shows the full interleaved timeline of HCI CS operations and GATT RAS operations as they appear in a btmon trace. The left column is HCI traffic (<b>&lt; HCI</b> / <b>&gt; HCI</b>), the center shows GATT ATT traffic (<b>&lt; ACL</b> / <b>&gt; ACL</b>), and the right column shows the combined state:</p> 
<pre> HCI (CS)                        GATT (RAS)                  State
══════════════════════════════════════════════════════════════════════════
--- One-time connection setup ---
 &lt; LE CS Read Local Supp. Cap.                                IDLE
 &gt; Command Complete                                           │
 &lt; LE CS Read Remote Supp. Cap.                               │
 &gt; Command Status                                             │
 &gt; LE CS Read Remote Supp.                                    │
   Cap. Complete                                              │
 &lt; LE CS Security Enable                                      │
 &gt; Command Status                                             │
 &gt; LE CS Security Enable                                      │
   Complete                                                   │
 &lt; LE CS Set Default Settings                                 │
 &gt; Command Complete                                           ▼
                                                              CAPS EXCHANGED
                                 &lt; ATT: Find By Type Value    │
                                   (RAS UUID 0x185B)          │
                                 &gt; ATT: Find By Type Value    │
                                   Response                   │
                                 &lt; ATT: Read Request           │
                                   (RAS Features 0x2C14)      │
                                 &gt; ATT: Read Response          │
                                   Features: 0x0000000f       │
                                 &lt; ATT: Write Request          │
                                   (CCC: Ready 0x2C18)        │
                                 &gt; ATT: Write Response         │
                                 &lt; ATT: Write Request          │
                                   (CCC: On-demand 0x2C16)    │
                                 &gt; ATT: Write Response         ▼
                                                              RAS READY
--- Per-measurement cycle (repeatable) ---
 &lt; LE CS Create Config (id=0)                                 │
 &gt; Command Status                                             │
 &gt; LE CS Config Complete                                      ▼
                                                              CONFIGURED (id=0)
 &lt; LE CS Set Proc. Params (id=0)                              │
 &gt; Command Complete                                           ▼
                                                              PARAMS SET (id=0)
 &lt; LE CS Proc. Enable                                         │
   (id=0, enable=1)                                           │
 &gt; Command Status                                             │
 &gt; LE CS Proc. Enable                                         │
   Complete (state=1)                                         ▼
                                                              PROCEDURE RUNNING
 &gt; LE CS Subevent Result  ─┐                                  │
 &gt; LE CS Subevent Result   │ (measurement data                │
   Continue                │  streams from                    │
 &gt; LE CS Subevent Result   │  controller)                     │
 &gt; LE CS Subevent Result  ─┘                                  │
                                                              │
 &gt; LE CS Subevent Result                                      │
   (Procedure Done=0x00)                                      ▼
                                                              PROCEDURE COMPLETE
                                 &gt; ATT: Notification           │
                                   (Data Ready 0x2C18)        │
                                   Counter: N                  ▼
                                                              DATA READY (N)
                                 &lt; ATT: Write Command          │
                                   (Control Point 0x2C17)     │
                                   Get Ranging Data            │
                                   Counter: N                  ▼
                                                              TRANSFERRING (N)
                                 &gt; ATT: Notification           │
                                   (On-demand 0x2C16)          │
                                   Seg[0]: First=T Last=F     │
                                   Ranging Header + data       │
                                 &gt; ATT: Notification           │
                                   (On-demand 0x2C16)          │
                                   Seg[1]: First=F Last=F     │
                                 &gt; ATT: Notification           │
                                   (On-demand 0x2C16)          │
                                   Seg[2]: First=F Last=T     ▼
                                                              TRANSFER COMPLETE (N)
                                 &lt; ATT: Write Command          │
                                   (Control Point 0x2C17)     │
                                   ACK Ranging Data            │
                                   Counter: N                  ▼
                                                              IDLE (buffer freed)
--- Cleanup (optional) ---
 &lt; LE CS Remove Config (id=0)
 &gt; Command Status                                             IDLE
</pre>
<h3>Real-time Streaming Flow</h3>
<p>When the server supports real-time ranging data (Features bit 0), results are pushed immediately as CS subevents complete, without waiting for a Get Ranging Data request:</p> 
<pre> HCI (CS)                        GATT (RAS)                  State
══════════════════════════════════════════════════════════════════════════
 &lt; LE CS Proc. Enable                                         PARAMS SET
   (id=0, enable=1)
 &gt; LE CS Proc. Enable Complete                                ▼
                                                              PROCEDURE RUNNING
 &gt; LE CS Subevent Result ──┐
                           │     &gt; ATT: Notification
                           │       (Real-time 0x2C15)
                           │       Seg[0]: First=T Last=T
                           │       Ranging Header +
                           │       subevent data
 &gt; LE CS Subevent Result ──┤
                           │     &gt; ATT: Notification
                           │       (Real-time 0x2C15)
                           │       Seg[0]: First=T Last=F
                           │     &gt; ATT: Notification
                           │       (Real-time 0x2C15)
                           │       Seg[1]: First=F Last=T
 &gt; LE CS Subevent Result ──┘
                                 &gt; ATT: Notification
                                   (Real-time 0x2C15)
                                   ...
 &gt; LE CS Subevent Result                                      │
   (Procedure Done=0x00)                                      ▼
                                                              PROCEDURE COMPLETE
                                 &lt; ATT: Write Command
                                   ACK Ranging Data
                                   Counter: N                  ▼
                                                              IDLE
</pre>
<p>In real-time mode, each HCI Subevent Result triggers one or more GATT notifications immediately. The Ranging Counter in the data header increments with each procedure. If a notification segment is lost, the client can use Retrieve Lost Segments after the procedure completes (if Features bit 1 is set).</p> <h3>Lost Segment Recovery Flow</h3>
<p>When segments are missed during transfer, the client requests retransmission:</p> 
<pre> GATT (RAS)                                      State
══════════════════════════════════════════════════════════════
 &gt; ATT: Notification (On-demand 0x2C16)           TRANSFERRING
   Seg[0]: First=T Last=F  ── received
 &gt; ATT: Notification (On-demand 0x2C16)
   Seg[1]: First=F Last=F  ── received
                                                  │
   Seg[2] ── LOST (not received)                  │
                                                  │
 &gt; ATT: Notification (On-demand 0x2C16)           │
   Seg[3]: First=F Last=T  ── received            │
                                                  │
 (Client detects gap: Seg[2] missing)             ▼
                                                  INCOMPLETE
 &lt; ATT: Write Command (Control Point 0x2C17)
   Retrieve Lost Ranging Data Segments
   Counter: N
   First Segment Index: 2
   Last Segment Index: 2                          ▼
                                                  RECOVERING
 &gt; ATT: Notification (On-demand 0x2C16)
   Seg[2]: First=F Last=F  ── re-sent             ▼
                                                  TRANSFER COMPLETE
 &lt; ATT: Write Command (Control Point 0x2C17)
   ACK Ranging Data
   Counter: N                                     ▼
                                                  IDLE
</pre>
<h3>RAS Common Issues</h3> <dl> 
<dt><b><b>Features read returns 0x00000000</b></b></dt> 
<dd>The server does not support any optional RAS features. Only basic on-demand data retrieval via Control Point is available.</dd> 
<dt><b><b>Ranging Data Ready not received</b></b></dt> 
<dd>Check that CCC notifications are enabled on handle 0x2C18. Also verify the CS procedure actually completed -- if the procedure was aborted, no Data Ready notification is sent.</dd> 
<dt><b><b>Segmentation reassembly errors</b></b></dt> 
<dd>Verify that Segment Index values are sequential and that the First Segment flag is set on the initial notification. A missing segment triggers the Retrieve Lost Segments mechanism if the server supports it (Features bit 1).</dd> 
<dt><b><b>Data Overwritten before retrieval</b></b></dt> 
<dd>The server has limited buffer space. If the client does not retrieve and ACK data promptly, older datasets are overwritten. The Data Overwritten notification indicates the counter value of the lost data.</dd> 
<dt><b><b>Control Point write rejected</b></b></dt> 
<dd>The connection must be encrypted. RAS Control Point requires write permission with encryption (<b>WRITE_ENCRYPT</b>). Verify that SMP pairing has completed.</dd>
</dl><h2>CLASSIC AUDIO PROTOCOL FLOW</h2>
<p>Classic Bluetooth audio uses two main profiles: A2DP for high-quality stereo streaming and HFP for voice calls. Both run over BR/EDR ACL connections and use different transport mechanisms for audio data -- A2DP uses L2CAP-based AVDTP media channels while HFP uses SCO/eSCO synchronous connections.</p> <h3>A2DP: Advanced Audio Distribution</h3>
<p>A2DP uses AVDTP (Audio/Video Distribution Transport Protocol) over L2CAP to negotiate codec parameters and stream high-quality audio. btmon fully decodes AVDTP signaling, codec capabilities, and AVRCP remote control messages.</p> <h3>AVDTP Signaling Channel</h3>
<p>A2DP begins with an L2CAP connection on PSM 25 (0x0019). The first L2CAP connection on this PSM carries AVDTP signaling; a second connection on the same PSM carries media transport data:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 12
      L2CAP: Connection Request (0x02) ident 1 len 4
        PSM: 25 (0x0019)
        Source CID: 64
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 16
      L2CAP: Connection Response (0x03) ident 1 len 8
        Destination CID: 64
        Source CID: 64
        Result: Connection successful (0x0000)
        Status: No further information available (0x0000)
</pre>
<p>After L2CAP configuration completes, AVDTP signaling begins on this channel.</p> <h3>Stream Endpoint Discovery</h3>
<p>The initiator discovers available Stream Endpoints (SEPs) on the remote device:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 6
      Channel: 64 len 2 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Discover (0x01) Command (0x00) type 0x00 label 0 nosp 0
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 10
      Channel: 64 len 6 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Discover (0x01) Response Accept (0x02) type 0x00 label 0 nosp 0
          ACP SEID: 1
            Media Type: Audio (0x00)
            SEP Type: SNK (0x01)
            In use: No
</pre>
<p>Each SEP has a SEID (Stream Endpoint Identifier), media type, and role (Source or Sink). <b>In use: Yes</b> means the endpoint is already streaming.</p> <h3>Codec Capability Discovery</h3>
<p>After discovering SEIDs, the initiator queries each endpoint's capabilities:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 7
      Channel: 64 len 3 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Get All Capabilities (0x0c) Command (0x00) type 0x00 label 1 nosp 0
          ACP SEID: 1
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 30
      Channel: 64 len 26 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Get All Capabilities (0x0c) Response Accept (0x02) type 0x00 label 1 nosp 0
          Service Category: Media Transport (0x01)
          Service Category: Media Codec (0x07)
            Media Type: Audio (0x00)
            Media Codec: SBC (0x00)
              Frequency: 0xf0
                16000
                32000
                44100
                48000
              Channel Mode: 0x0f
                Mono
                Dual Channel
                Stereo
                Joint Stereo
              Block Length: 0xf0
                4
                8
                12
                16
              Subbands: 0x0c
                4
                8
              Allocation Method: 0x03
                SNR
                Loudness
              Minimum Bitpool: 2
              Maximum Bitpool: 53
          Service Category: Content Protection (0x04)
            Content Protection Type: SCMS-T (0x0002)
          Service Category: Delay Reporting (0x08)
</pre>
<p>Capability responses list all supported values as bitmasks. Key service categories:</p> <ul> <li><b>Media Transport</b> (0x01) -- Always present, indicates the endpoint supports a media transport channel</li> <li><b>Media Codec</b> (0x07) -- Codec type and supported parameters</li> <li><b>Content Protection</b> (0x04) -- Copy protection (SCMS-T or DTCP)</li> <li><b>Delay Reporting</b> (0x08) -- Endpoint supports delay reporting</li>
</ul><h3>Supported Codecs</h3>
<p>btmon decodes several A2DP codecs. Each has a different parameter format.</p>
<p><b>SBC</b> (mandatory A2DP codec):</p> 
<pre>Media Codec: SBC (0x00)
  Frequency: 44100 (0x20)
  Channel Mode: Joint Stereo (0x01)
  Block Length: 16 (0x10)
  Subbands: 8 (0x04)
  Allocation Method: Loudness (0x01)
  Minimum Bitpool: 2
  Maximum Bitpool: 53
</pre>
<p><b>AAC</b> (MPEG-2,4):</p> 
<pre>Media Codec: MPEG-2,4 AAC (0x02)
  Object Type: MPEG-4 AAC LC (0x40)
  Frequency: 44100 (0x0100)
  Channels: 2 (0x04)
  Bitrate: 256000bps
  VBR: No
</pre>
<p><b>aptX</b> (Qualcomm, vendor-specific):</p> 
<pre>Media Codec: Non-A2DP (0xff)
  Vendor ID: Qualcomm Technologies International, Ltd. (APT) (0x0000004f)
  Vendor Specific Codec ID: aptX (0x0001)
    Frequency: 44100 (0x20)
    Channel Mode: Stereo (0x02)
</pre>
<p><b>aptX HD</b> (Qualcomm, vendor-specific):</p> 
<pre>Media Codec: Non-A2DP (0xff)
  Vendor ID: Qualcomm Technologies, Inc. (0x000000d7)
  Vendor Specific Codec ID: aptX HD (0x0024)
    Frequency: 44100 (0x20)
    Channel Mode: Stereo (0x02)
</pre>
<p><b>LDAC</b> (Sony, vendor-specific):</p> 
<pre>Media Codec: Non-A2DP (0xff)
  Vendor ID: Sony Corporation (0x0000012d)
  Vendor Specific Codec ID: LDAC (0x00aa)
</pre>
<p>Vendor codecs appear as <b>Non-A2DP (0xff)</b> with decoded Vendor ID and Codec ID. Capability responses list all supported values as bitmasks; configuration responses show the single selected value.</p> <h3>Stream Configuration</h3>
<p>After selecting a codec and parameters, the initiator sends Set Configuration:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 20
      Channel: 64 len 16 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Set Configuration (0x03) Command (0x00) type 0x00 label 2 nosp 0
          ACP SEID: 1
          INT SEID: 1
          Service Category: Media Transport (0x01)
          Service Category: Media Codec (0x07)
            Media Type: Audio (0x00)
            Media Codec: SBC (0x00)
              Frequency: 44100 (0x20)
              Channel Mode: Joint Stereo (0x01)
              Block Length: 16 (0x10)
              Subbands: 8 (0x04)
              Allocation Method: Loudness (0x01)
              Minimum Bitpool: 2
              Maximum Bitpool: 53
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 6
      Channel: 64 len 2 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Set Configuration (0x03) Response Accept (0x02) type 0x00 label 2 nosp 0
</pre>
<p>Configuration responses show single selected values instead of bitmask lists. <b>ACP SEID</b> is the remote endpoint, <b>INT SEID</b> is the local endpoint.</p>
<p>If configuration is rejected:</p> 
<pre>&gt; ACL Data RX: Handle 1 flags 0x02 dlen 8
      Channel: 64 len 4 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Set Configuration (0x03) Response Reject (0x03) type 0x00 label 2 nosp 0
          Service Category: Media Codec (0x07)
          Error code: Unsupported Configuration (0x29)
</pre>
<p>Common AVDTP error codes:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Name</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Bad Header Format</td> <td>Malformed AVDTP header</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x11</td> <td style="border-right-style: solid;">Bad ACP SEID</td> <td>Unknown endpoint ID</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x12</td> <td style="border-right-style: solid;">SEP In Use</td> <td>Endpoint already streaming</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x13</td> <td style="border-right-style: solid;">SEP Not In Use</td> <td>Endpoint not configured</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x29</td> <td style="border-right-style: solid;">Unsupported Configuration</td> <td>Requested parameters not supported</td> </tr> <tr> <td style="border-right-style: solid;">0x31</td> <td style="border-right-style: solid;">Bad State</td> <td>Command not valid in current state</td> </tr>
</table> <h3>Open and Start</h3>
<p>After configuration, the stream is opened and then started:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 7
      Channel: 64 len 3 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Open (0x06) Command (0x00) type 0x00 label 3 nosp 0
          ACP SEID: 1
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 6
      Channel: 64 len 2 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Open (0x06) Response Accept (0x02) type 0x00 label 3 nosp 0
</pre>
<p>After Open succeeds, a <b>second L2CAP connection</b> on PSM 25 is established for the media transport channel. Then Start begins streaming:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 7
      Channel: 64 len 3 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Start (0x07) Command (0x00) type 0x00 label 4 nosp 0
          ACP SEID: 1
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 6
      Channel: 64 len 2 [PSM 25 mode Basic (0x00)] {chan 0}
        AVDTP: Start (0x07) Response Accept (0x02) type 0x00 label 4 nosp 0
</pre>
<h3>Media Data</h3>
<p>After Start, encoded audio flows on the media transport channel (second L2CAP connection on PSM 25). btmon does <b>not</b> decode media packet contents by default -- media data is suppressed. Only the L2CAP channel header is visible when the <b>--show-a2dp-stream</b> filter is enabled, with the payload shown as a raw hex dump.</p>
<p>The AVDTP state machine visible in the trace:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">State</td> <td style="border-right-style: solid;">Triggered By</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Idle</td> <td style="border-right-style: solid;">Initial / Abort response</td> <td>No stream configured</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Configured</td> <td style="border-right-style: solid;">Set Configuration accept</td> <td>Codec and parameters selected</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Open</td> <td style="border-right-style: solid;">Open accept / Suspend accept</td> <td>Transport channel ready, not streaming</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Streaming</td> <td style="border-right-style: solid;">Start accept</td> <td>Audio data flowing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Closing</td> <td style="border-right-style: solid;">Close command sent</td> <td>Tearing down stream</td> </tr> <tr> <td style="border-right-style: solid;">Aborting</td> <td style="border-right-style: solid;">Abort command sent</td> <td>Forced teardown</td> </tr>
</table> <h3>Suspend, Close, and Abort</h3>
<p><b>Suspend</b> pauses streaming without tearing down the transport:</p> 
<pre>AVDTP: Suspend (0x09) Command (0x00) type 0x00 label 5 nosp 0
  ACP SEID: 1
AVDTP: Suspend (0x09) Response Accept (0x02) type 0x00 label 5 nosp 0
</pre>
<p><b>Close</b> tears down the stream (returns to Idle):</p> 
<pre>AVDTP: Close (0x08) Command (0x00) type 0x00 label 6 nosp 0
  ACP SEID: 1
AVDTP: Close (0x08) Response Accept (0x02) type 0x00 label 6 nosp 0
</pre>
<p><b>Abort</b> forces immediate teardown:</p> 
<pre>AVDTP: Abort (0x0a) Command (0x00) type 0x00 label 7 nosp 0
  ACP SEID: 1
AVDTP: Abort (0x0a) Response Accept (0x02) type 0x00 label 7 nosp 0
</pre>
<h3>Delay Reporting</h3>
<p>When the sink supports delay reporting, it sends a Delay Report to inform the source of its rendering delay:</p> 
<pre>AVDTP: Delay Report (0x0d) Command (0x00) type 0x00 label 8 nosp 0
  ACP SEID: 1
  Delay: 15.0ms
AVDTP: Delay Report (0x0d) Response Accept (0x02) type 0x00 label 8 nosp 0
</pre>
<h3>AVRCP Remote Control</h3>
<p>AVRCP (Audio/Video Remote Control Profile) uses L2CAP PSM 23 (control) and PSM 27 (browsing). btmon decodes AVCTP framing and AVRCP PDUs.</p>
<p><b>Volume control</b>:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 17
      Channel: 66 len 13 [PSM 23 mode Basic (0x00)] {chan 2}
        AVCTP Control: Response: type 0x00 label 0 PID 0x110e
          AV/C: Accepted: address 0x48 opcode 0x00
            Subunit: Panel
            Opcode: Vendor Dependent
            Company ID: 0x001958
              AVRCP: SetAbsoluteVolume pt Single len 0x0001
                Volume: 50.39% (64/127)
</pre>
<p><b>Playback status</b>:</p> 
<pre>AVRCP: GetPlayStatus pt Single len 0x0009
  SongLength: 0x00038270 (230000 milliseconds)
  SongPosition: 0x00000000 (0 milliseconds)
  PlayStatus: 0x01 (PLAYING)
</pre>
<p><b>Track metadata</b> (GetElementAttributes response):</p> 
<pre>AVRCP: GetElementAttributes pt Single len 0x0050
  AttributeCount: 0x02
  Attribute: 0x00000001 (Title)
  CharsetID: 0x006a (UTF-8)
  AttributeValueLength: 0x000c
  AttributeValue: My Song Name
  Attribute: 0x00000002 (Artist)
  CharsetID: 0x006a (UTF-8)
  AttributeValueLength: 0x000b
  AttributeValue: The Artist
</pre>
<p><b>Passthrough commands</b> (play, pause, skip):</p> 
<pre>AVCTP Control: Command: type 0x00 label 1 PID 0x110e
  AV/C: Control: address 0x48 opcode 0x7c
    Subunit: Panel
    Opcode: Passthrough
    Operation: 0x44 (PLAY Pressed)
    Length: 0x00
</pre>
<p><b>Event notifications</b> (volume change, track change):</p> 
<pre>AVRCP: RegisterNotification pt Single len 0x0005
  EventID: 0x0d (EVENT_VOLUME_CHANGED)
  Volume: 50.39% (64/127)
</pre>
<h3>Automating A2DP Analysis</h3>
<p><b>Identify A2DP activity</b>:</p> 
<pre>grep -n &quot;AVDTP:\|Media Codec:&quot; output.txt
</pre>
<p><b>Track AVDTP state transitions</b>:</p> 
<pre>grep -n &quot;AVDTP:.*Command\|AVDTP:.*Response&quot; output.txt
</pre>
<p><b>Check codec negotiation</b> (what was selected):</p> 
<pre>grep -n &quot;Set Configuration\|Media Codec:&quot; output.txt
</pre>
<p><b>Verify stream is flowing</b> -- look for Start accept followed by media data:</p> 
<pre>grep -n &quot;AVDTP: Start\|PSM 25.*chan 1&quot; output.txt
</pre>
<p><b>Detect codec mismatch</b> -- look for Set Configuration reject:</p> 
<pre>grep -n &quot;Response Reject\|Error code:&quot; output.txt
</pre>
<p><b>Track AVRCP volume and playback</b>:</p> 
<pre>grep -n &quot;SetAbsoluteVolume\|Volume:\|GetPlayStatus\|PlayStatus:&quot; output.txt
</pre>
<p><b>Full A2DP diagnosis pattern</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find L2CAP Connection Request for PSM 25 -- confirms AVDTP channel setup</dd> 
<dt>2.</dt> 
<dd>Find Discover response -- shows available endpoints and whether any are already in use</dd> 
<dt>3.</dt> 
<dd>Find Get All Capabilities response -- verify codec support overlap</dd> 
<dt>4.</dt> 
<dd>Find Set Configuration -- verify agreed codec and parameters</dd> 
<dt>5.</dt> 
<dd>Find Open and Start -- confirm stream setup succeeded</dd> 
<dt>6.</dt> 
<dd>Find second L2CAP connection on PSM 25 -- media transport channel</dd> 
<dt>7.</dt> 
<dd>On failure, check for Response Reject with error code</dd> 
<dt>8.</dt> 
<dd>If audio cuts out, look for Suspend or Close, or check for ACL disconnection</dd>
</dl><h3>HFP: Hands-Free Profile</h3>
<p>HFP carries voice audio over SCO/eSCO connections with call control over RFCOMM. btmon decodes RFCOMM framing and SCO/eSCO connection setup. AT commands (the HFP control protocol) appear as raw hex dumps within RFCOMM data frames -- btmon does not parse AT command syntax.</p> <h3>SDP Discovery</h3>
<p>HFP uses SDP to discover the remote device's Hands-Free or Audio Gateway service record and its RFCOMM channel number:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 25
      Channel: 64 len 21 [PSM 1 mode Basic (0x00)] {chan 0}
        SDP: Service Search Attribute Request (0x06) tid 1 len 16
          Search pattern: [len 5]
            Sequence (6) with 3 byte(s) [8 extra bits] len 5
              UUID (3) with 2 byte(s) [0 extra bits] len 3
                Handsfree Audio Gateway (0x111f)
          Max record count: 65535
          Attribute list: [len 5]
            Sequence (6) with 3 byte(s) [8 extra bits] len 5
              Unsigned Integer (1) with 4 byte(s) [0 extra bits] len 5
                0x0000ffff
          Continuation state: 0
</pre>
<p>The response contains the service record with the RFCOMM channel:</p> 
<pre>&gt; ACL Data RX: Handle 1 flags 0x02 dlen 89
      Channel: 64 len 85 [PSM 1 mode Basic (0x00)] {chan 0}
        SDP: Service Search Attribute Response (0x07) tid 1 len 80
          Attribute bytes: 77
            Attribute list: [len 75] {position 0}
              Attribute: Service Class ID List (0x0001) [len 2]
                Handsfree Audio Gateway (0x111f)
              Attribute: Protocol Descriptor List (0x0004) [len 2]
                L2CAP (0x0100)
                RFCOMM (0x0003)
                  Channel: 1
              Attribute: Bluetooth Profile Descriptor List (0x0009) [len 2]
                Handsfree (0x111e)
                  Version: 0x0108
          Continuation state: 0
</pre>
<p>Key fields to extract:</p> <ul> <li><b>Service Class</b> -- <b>Handsfree (0x111e)</b> for HF role, <b>Handsfree Audio Gateway (0x111f)</b> for AG role</li> <li><b>RFCOMM Channel</b> -- The channel number under <b>RFCOMM (0x0003)</b> in the Protocol Descriptor List (e.g., channel 1)</li> <li><b>Profile Version</b> -- Under the Bluetooth Profile Descriptor List (e.g., <b>0x0108</b> = HFP 1.8, <b>0x0109</b> = HFP 1.9)</li>
</ul><h3>RFCOMM Connection Setup</h3>
<p>RFCOMM runs over L2CAP PSM 3. The connection proceeds in stages: multiplexer session on DLCI 0, parameter negotiation, then the data channel on the target DLCI.</p>
<p><b>L2CAP connection for RFCOMM</b>:</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 12
      L2CAP: Connection Request (0x02) ident 2 len 4
        PSM: 3 (0x0003)
        Source CID: 65
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 16
      L2CAP: Connection Response (0x03) ident 2 len 8
        Destination CID: 65
        Source CID: 65
        Result: Connection successful (0x0000)
        Status: No further information available (0x0000)
</pre>
<p><b>SABM/UA on DLCI 0</b> (multiplexer session):</p> 
<pre>&lt; ACL Data TX: Handle 1 flags 0x00 dlen 12
      Channel: 65 len 4 [PSM 3 mode Basic (0x00)] {chan 1}
        RFCOMM: Set Async Balance Mode (SABM) (0x2f)
         Address: 0x03 cr 1 dlci 0x00
         Control: 0x3f poll/final 1
         Length: 0
         FCS: 0x1c
&gt; ACL Data RX: Handle 1 flags 0x02 dlen 12
      Channel: 65 len 4 [PSM 3 mode Basic (0x00)] {chan 1}
        RFCOMM: Unnumbered Ack (UA) (0x63)
         Address: 0x03 cr 1 dlci 0x00
         Control: 0x73 poll/final 1
         Length: 0
         FCS: 0xd7
</pre>
<p><b>Parameter Negotiation</b> (MCC on DLCI 0):</p> 
<pre>Channel: 65 len 14 [PSM 3 mode Basic (0x00)] {chan 1}
  RFCOMM: Unnumbered Info with Header Check (UIH) (0xef)
   Address: 0x03 cr 1 dlci 0x00
   Control: 0xef poll/final 0
   Length: 10
   FCS: 0x70
   MCC Message type: DLC Parameter Negotiation CMD (0x20)
     Length: 8
     dlci 2 frame_type 0 credit_flow 15 pri 7
     ack_timer 0 frame_size 127 max_retrans 0 credits 7
</pre>
<p>The DLCI in the PN command identifies the target channel. For RFCOMM channel N, DLCI = N * 2 (or N * 2 + 1 depending on the initiator role).</p>
<p><b>SABM/UA on target DLCI</b> (data channel):</p> 
<pre>Channel: 65 len 4 [PSM 3 mode Basic (0x00)] {chan 1}
  RFCOMM: Set Async Balance Mode (SABM) (0x2f)
   Address: 0x0b cr 1 dlci 0x02
   Control: 0x3f poll/final 1
   Length: 0
   FCS: 0x59
Channel: 65 len 4 [PSM 3 mode Basic (0x00)] {chan 1}
  RFCOMM: Unnumbered Ack (UA) (0x63)
   Address: 0x0b cr 1 dlci 0x02
   Control: 0x73 poll/final 1
   Length: 0
   FCS: 0x92
</pre>
<p><b>Modem Status Command</b> (signals readiness):</p> 
<pre>Channel: 65 len 8 [PSM 3 mode Basic (0x00)] {chan 1}
  RFCOMM: Unnumbered Info with Header Check (UIH) (0xef)
   Address: 0x03 cr 1 dlci 0x00
   Control: 0xef poll/final 0
   Length: 4
   FCS: 0x70
   MCC Message type: Modem Status Command CMD (0x38)
     Length: 2
     dlci 2
     fc 0 rtc 1 rtr 1 ic 0 dv 1
</pre>
<h3>AT Command Exchange (SLC Setup)</h3>
<p>HFP uses AT commands over RFCOMM for call control and feature negotiation. btmon shows these as RFCOMM UIH frames with the AT command text visible in the hex dump.</p>
<p><b>AT command in RFCOMM UIH frame</b>:</p> 
<pre>Channel: 65 len 21 [PSM 3 mode Basic (0x00)] {chan 1}
  RFCOMM: Unnumbered Info with Header Check (UIH) (0xef)
   Address: 0x09 cr 0 dlci 0x02
   Control: 0xff poll/final 1
   Length: 14
   FCS: 0x86
   Credits: 1
    41 54 2b 42 52 53 46 3d 32 30 35 35 0d         AT+BRSF=2055.
</pre>
<p>The AT command text is readable in the ASCII column of the hex dump (right side). The Service Level Connection (SLC) setup sequence exchanges device features and capabilities:</p> <dl> 
<dt>1.</dt> 
<dd><b>AT+BRSF=&lt;features&gt;</b> / <b>+BRSF:&lt;features&gt;</b> -- Supported features bitmask exchange</dd> 
<dt>2.</dt> 
<dd><b>AT+BAC=1,2</b> -- Available codecs (if codec negotiation supported). Codec IDs: 1 = CVSD, 2 = mSBC, 3 = LC3-SWB</dd> 
<dt>3.</dt> 
<dd><b>AT+CIND=?</b> / <b>+CIND:(...)</b> -- Indicator mapping query</dd> 
<dt>4.</dt> 
<dd><b>AT+CIND?</b> / <b>+CIND:values</b> -- Current indicator values</dd> 
<dt>5.</dt> 
<dd><b>AT+CMER=3,0,0,1</b> -- Enable indicator status reporting</dd> 
<dt>6.</dt> 
<dd><b>AT+CHLD=?</b> / <b>+CHLD:(0,1,2,3,4)</b> -- Three-way calling support</dd>
</dl><p>Key HFP feature bits (from <b>AT+BRSF</b>):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bit</td> <td style="border-right-style: solid;">HF Feature</td> <td>AG Feature</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">EC/NR</td> <td>Three-way calling</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">Three-way calling</td> <td>EC/NR</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">CLI presentation</td> <td>Voice recognition</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;">Voice recognition</td> <td>In-band ring tone</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td style="border-right-style: solid;">Remote volume</td> <td>Voice tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td style="border-right-style: solid;">Enhanced call status</td> <td>Reject call</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td style="border-right-style: solid;">Enhanced call control</td> <td>Enhanced call status</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">7</td> <td style="border-right-style: solid;">Codec negotiation</td> <td>Enhanced call control</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">8</td> <td style="border-right-style: solid;">HF indicators</td> <td>Extended error codes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">9</td> <td style="border-right-style: solid;">eSCO S4 (T2)</td> <td>Codec negotiation</td> </tr> <tr> <td style="border-right-style: solid;">11</td> <td style="border-right-style: solid;"></td> <td>eSCO S4 (T2)</td> </tr>
</table> <h3>Codec Connection Setup</h3>
<p>When both sides support codec negotiation (feature bit 7 on HF, bit 9 on AG), the AG selects a codec before establishing the audio link. This appears as AT commands in RFCOMM UIH frames:</p> 
<pre>AG -&gt; HF:  +BCS:2      (select mSBC)
HF -&gt; AG:  AT+BCS=2    (confirm mSBC)
AG -&gt; HF:  OK
</pre>
<p>HFP codec IDs (used in <b>AT+BAC</b> and <b>AT+BCS</b>):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ID</td> <td style="border-right-style: solid;">Codec</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">CVSD</td> <td>Narrow band (8 kHz), mandatory</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">mSBC</td> <td>Wide band speech (16 kHz)</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;">LC3-SWB</td> <td>Super wide band (32 kHz), HFP 1.9+</td> </tr>
</table>
<p>These HFP-level codec IDs differ from HCI codec IDs.</p> <h3>Voice Setting</h3>
<p>Before SCO/eSCO setup, the host configures the voice setting. For CVSD, the air coding format is CVSD; for mSBC or LC3-SWB, it must be set to Transparent Data:</p> 
<pre>&lt; HCI Command: Write Voice Setting (0x0c|0x0026) plen 2
      Setting: 0x0063
        Input Coding: Linear
        Input Data Format: 2's complement
        Input Sample Size: 16-bit
        # of bits padding at MSB: 0
        Air Coding Format: Transparent Data
</pre>
<p>For CVSD:</p> 
<pre>&lt; HCI Command: Write Voice Setting (0x0c|0x0026) plen 2
      Setting: 0x0060
        Input Coding: Linear
        Input Data Format: 2's complement
        Input Sample Size: 16-bit
        # of bits padding at MSB: 0
        Air Coding Format: CVSD
</pre>
<h3>SCO/eSCO Connection Setup</h3>
<p>After codec negotiation, the host establishes a synchronous connection for voice audio.</p>
<p><b>Setup Synchronous Connection</b> (basic):</p> 
<pre>&lt; HCI Command: Setup Synchronous Connection (0x01|0x0028) plen 17
      Handle: 1
      Transmit bandwidth: 8000
      Receive bandwidth: 8000
      Max latency: 13
      Setting: 0x0063
        Input Coding: Linear
        Input Data Format: 2's complement
        Input Sample Size: 16-bit
        # of bits padding at MSB: 0
        Air Coding Format: Transparent Data
      Retransmission effort: Optimize for link quality (0x02)
      Packet type: 0x0008
        EV3 may be used
</pre>
<p><b>Enhanced Setup Synchronous Connection</b> (codec-aware):</p> 
<pre>&lt; HCI Command: Enhanced Setup Synchronous Connection (0x01|0x003d) plen 59
      Handle: 1
      Transmit bandwidth: 8000
      Receive bandwidth: 8000
      Transmit Coding Format:
        Codec: mSBC (0x05)
      Receive Coding Format:
        Codec: mSBC (0x05)
      Transmit Codec Frame Size: 60
      Receive Codec Frame Size: 60
      Input Coding Format:
        Codec: mSBC (0x05)
      Output Coding Format:
        Codec: mSBC (0x05)
      Input Coded Data Size: 16
      Output Coded Data Size: 16
      Input PCM Data Format: 2's complement
      Output PCM Data Format: 2's complement
      Input PCM Sample Payload MSB Position: 0
      Output PCM Sample Payload MSB Position: 0
      Input Data Path: HCI
      Output Data Path: HCI
      Input Transport Unit Size: 60
      Output Transport Unit Size: 60
      Max latency: 13
      Packet type: 0x0008
        EV3 may be used
      Retransmission effort: Optimize for link quality (0x02)
</pre>
<p>HCI codec IDs displayed by btmon:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ID</td> <td style="border-right-style: solid;">btmon Name</td> <td>Used For</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">CVSD</td> <td>Narrow band voice</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Transparent</td> <td>Transparent data mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Linear PCM</td> <td>Uncompressed PCM input/output</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">mSBC</td> <td>Wide band speech</td> </tr> <tr> <td style="border-right-style: solid;">0x06</td> <td style="border-right-style: solid;">LC3</td> <td>Super wide band (LC3-SWB)</td> </tr>
</table>
<p><b>Synchronous Connection Complete</b> (result):</p> 
<pre>&gt; HCI Event: Synchronous Connection Complete (0x2c) plen 17
      Status: Success (0x00)
      Handle: 257
      Address: 11:22:33:44:55:66 (OUI 11-22-33)
      Link type: eSCO (0x02)
      Transmission interval: 0x0c
      Retransmission window: 0x06
      RX packet length: 60
      TX packet length: 60
      Air mode: Transparent (0x03)
</pre>
<p>Key fields:</p> <ul> <li><b>Link type</b> -- <b>SCO (0x00)</b> for legacy, <b>eSCO (0x02)</b> for enhanced (used by mSBC and LC3-SWB)</li> <li><b>Air mode</b> -- <b>CVSD (0x02)</b> for narrow band, <b>Transparent (0x03)</b> for mSBC or LC3-SWB</li> <li><b>RX/TX packet length</b> -- 60 bytes typical for mSBC T2 settings</li>
</ul><h3>SCO Data Packets</h3>
<p>After the synchronous connection is established, voice data flows as SCO/eSCO data packets:</p> 
<pre>&gt; BR-ESCO: Handle 257 flags 0x00 dlen 60
&lt; BR-ESCO: Handle 257 flags 0x00 dlen 60
</pre>
<p>btmon labels packets based on the connection type established in Synchronous Connection Complete:</p> <ul> <li><b>BR-SCO</b> -- Legacy SCO connection</li> <li><b>BR-ESCO</b> -- Enhanced SCO connection (mSBC, LC3-SWB, or eSCO CVSD)</li>
</ul><p>SCO data payload is <b>not displayed by default</b>. It requires the <b>--show-sco-data</b> filter to see the hex dump of voice data.</p> <h3>Codec-Specific Connection Summary</h3>
<p><b>CVSD (narrow band)</b>:</p> <ul> <li>HFP codec ID: 1</li> <li>HCI codec: CVSD (0x02)</li> <li>Voice setting: 0x0060 (Air Coding Format: CVSD)</li> <li>Air mode: CVSD (0x02)</li> <li>Link type: SCO or eSCO</li> <li>Typical packet size: 48 bytes (HV3) or 60 bytes (EV3)</li>
</ul><p><b>mSBC (wide band speech)</b>:</p> <ul> <li>HFP codec ID: 2</li> <li>HCI codec: mSBC (0x05)</li> <li>Voice setting: 0x0063 (Air Coding Format: Transparent Data)</li> <li>Air mode: Transparent (0x03)</li> <li>Link type: eSCO</li> <li>Typical packet size: 60 bytes (EV3, T2 settings)</li>
</ul><p><b>LC3-SWB (super wide band)</b>:</p> <ul> <li>HFP codec ID: 3</li> <li>HCI codec: LC3 (0x06)</li> <li>Voice setting: 0x0063 (Air Coding Format: Transparent Data)</li> <li>Air mode: Transparent (0x03)</li> <li>Link type: eSCO</li> <li>Note: btmon displays <b>LC3</b>, not <b>LC3-SWB</b></li>
</ul><h3>Automating HFP Analysis</h3>
<p><b>Identify HFP activity</b> -- look for RFCOMM on PSM 3:</p> 
<pre>grep -n &quot;PSM: 3\|RFCOMM:&quot; output.txt
</pre>
<p><b>Read AT commands</b> -- search hex dump ASCII for AT command patterns:</p> 
<pre>grep -n &quot;AT+B\|AT+C\|+BRSF\|+CIND\|+CHLD\|+BCS&quot; output.txt
</pre>
<p><b>Check codec negotiation</b> -- look for BCS (Bluetooth Codec Selection):</p> 
<pre>grep -n &quot;+BCS\|AT+BAC\|AT+BCS&quot; output.txt
</pre>
<p><b>Verify SCO/eSCO setup</b>:</p> 
<pre>grep -n &quot;Setup Synchronous\|Enhanced Setup Synchronous\|Synchronous Connection Complete\|Write Voice Setting&quot; output.txt
</pre>
<p><b>Check voice codec</b> -- confirm air mode and coding format:</p> 
<pre>grep -n &quot;Air mode:\|Air Coding Format:\|Codec:&quot; output.txt
</pre>
<p><b>Detect SCO failures</b> -- check Synchronous Connection Complete status:</p> 
<pre>grep -n &quot;Synchronous Connection Complete&quot; output.txt
</pre>
<p>Then examine the next line for <b>Status:</b>. Common failures:</p> <ul> <li><b>Connection Rejected due to Limited Resources (0x0d)</b> -- controller cannot allocate bandwidth</li> <li><b>SCO Offset Rejected (0x2b)</b> -- timing parameters rejected</li> <li><b>SCO Interval Rejected (0x2c)</b> -- interval parameters rejected</li>
</ul><p><b>Track call state</b> -- look for CIEV indicator updates:</p> 
<pre>grep -n &quot;+CIEV\|AT+CHUP\|ATD\|ATA\|AT+CLCC\|RING&quot; output.txt
</pre>
<p><b>Full HFP diagnosis pattern</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find SDP query for UUID 0x111e/0x111f -- confirms HFP discovery</dd> 
<dt>2.</dt> 
<dd>Find L2CAP Connection Request for PSM 3 -- RFCOMM channel setup</dd> 
<dt>3.</dt> 
<dd>Find RFCOMM SABM/UA on DLCI 0 then target DLCI -- multiplexer and data channel</dd> 
<dt>4.</dt> 
<dd>Find AT+BRSF in hex dumps -- feature exchange, check codec negotiation bit</dd> 
<dt>5.</dt> 
<dd>Find AT+BAC in hex dumps -- available codecs reported</dd> 
<dt>6.</dt> 
<dd>Find +BCS/AT+BCS in hex dumps -- codec selected for audio</dd> 
<dt>7.</dt> 
<dd>Find Write Voice Setting -- verify air coding format matches codec</dd> 
<dt>8.</dt> 
<dd>Find Setup Synchronous Connection or Enhanced variant -- SCO setup</dd> 
<dt>9.</dt> 
<dd>Find Synchronous Connection Complete -- check Status, Link type, Air mode</dd> 
<dt>10.</dt> 
<dd>Find BR-SCO or BR-ESCO packets -- voice data flowing</dd>
</dl><h2>ADVERTISING AND SCANNING</h2>
<p>btmon decodes advertising data structures automatically. Advertising and scan response data appears in HCI LE advertising report events and in advertising command parameters.</p> <h3>Advertising Reports</h3>
<p>When the controller reports received advertisements:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 43              #120 [hci0] 0.500003
      LE Extended Advertising Report (0x0d)
        Event type: 0x0013
          Props: 0x0013
            Connectable
            Scannable
            Complete
        Address type: Random (0x01)
        Address: 00:11:22:33:44:55
        Primary PHY: LE 1M
        Secondary PHY: LE 2M
        SID: 0x01
        TX power: 0 dBm
        RSSI: -55 dBm (0xc9)
        Data length: 18
</pre>
<p>The advertising data (AD) structures within the report are decoded as typed fields:</p>
<p><b>Common AD types btmon decodes</b>:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">AD Type</td> <td style="border-right-style: solid;">Name</td> <td>Example in btmon output</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Flags</td> <td><b>Flags: 0x06</b> with decoded bits (LE General Discoverable, BR/EDR Not Supported)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02/0x03</td> <td style="border-right-style: solid;">Incomplete/Complete 16-bit UUIDs</td> <td><b>16-bit Service UUIDs (complete): 2 entries</b> followed by UUID list</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06/0x07</td> <td style="border-right-style: solid;">Incomplete/Complete 128-bit UUIDs</td> <td><b>128-bit Service UUIDs (complete): 1 entry</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08/0x09</td> <td style="border-right-style: solid;">Shortened/Complete Local Name</td> <td><b>Name (complete): MyDevice</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0a</td> <td style="border-right-style: solid;">TX Power Level</td> <td><b>TX power: 4 dBm</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x16</td> <td style="border-right-style: solid;">Service Data (16-bit UUID)</td> <td><b>Service Data (UUID 0x184e): ...</b> with protocol-specific decoding</td> </tr> <tr> <td style="border-right-style: solid;">0xff</td> <td style="border-right-style: solid;">Manufacturer Specific Data</td> <td><b>Company: Apple, Inc. (76)</b> followed by hex data</td> </tr>
</table>
<p><b>Typical advertising report</b>:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 38              #120 [hci0] 0.500003
      LE Extended Advertising Report (0x0d)
        Address: 00:11:22:33:44:55
        RSSI: -62 dBm (0xc2)
        Flags: 0x06
          LE General Discoverable Mode
          BR/EDR Not Supported
        Name (complete): LE-Audio-Left
        16-bit Service UUIDs (complete): 3 entries
          Published Audio Capabilities (0x1850)
          Audio Stream Control (0x184e)
          Common Audio (0x1853)
        Service Data (UUID 0x1852): 01a2b3
        Appearance: Earbud (0x0941)
</pre>
<h3>Extended Advertising</h3>
<p>Modern controllers use extended advertising commands and events. The setup sequence in btmon:</p> 
<pre>&lt; HCI Command: LE Set Extended Adv Parameters (0x08|0x0036) plen 25  #50 [hci0] 0.100003
      Handle: 0x01
      Properties: 0x0000
      Min advertising interval: 160.000 msec (0x0100)
      Max advertising interval: 160.000 msec (0x0100)
      Channel map: 37, 38, 39 (0x07)
      Own address type: Random (0x01)
      Peer address type: Public (0x00)
      PHY: LE 1M, LE 2M
      SID: 0x01
      TX power: 7 dBm
&lt; HCI Command: LE Set Extended Adv Data (0x08|0x0037) plen 35  #52 [hci0] 0.101003
      Handle: 0x01
      Operation: Complete extended advertising data (0x01)
      Fragment preference: No fragmentation (0x01)
</pre>
<h3>Periodic Advertising (LE Audio)</h3>
<p>LE Audio broadcast sources use periodic advertising to transmit BASE announcements containing codec configuration:</p> 
<pre>&gt; HCI Event: LE Meta Event (0x3e) plen 80              #200 [hci0] 0.500003
      LE Periodic Advertising Report (0x0f)
        Sync handle: 0x0001
        TX power: 0 dBm
        RSSI: -45 dBm
        CTE Type: No CTE (0xff)
        Data status: Complete (0x00)
        Data length: 60
        Service Data: Basic Audio Announcement (0x1851)
          Presentation Delay: 40000 us
          Number of Subgroups: 1
            Codec: LC3 (0x06)
              Sampling Frequency: 48000 Hz
              Frame Duration: 10 ms
              Frame Length: 120
</pre>
<h3>Automating Advertising Analysis</h3>
<p><b>Find all advertising reports</b> (devices seen):</p> 
<pre>grep -n &quot;Advertising Report\|Address:.*RSSI:&quot; output.txt
</pre>
<p><b>Extract device names</b>:</p> 
<pre>grep -n &quot;Name (complete):\|Name (short):&quot; output.txt
</pre>
<p><b>Find LE Audio devices</b> (by service UUIDs in advertising):</p> 
<pre>grep -n &quot;Audio Stream Control\|Published Audio Capabilities\|Common Audio\|Basic Audio Announcement\|Broadcast Audio&quot; output.txt
</pre>
<p><b>Track advertising setup</b> (local device configuring advertising):</p> 
<pre>grep -n &quot;Set Extended Adv\|Set Advertising\|Set Scan Response\|Adv Enable&quot; output.txt
</pre>
<p><b>Find periodic advertising</b> (broadcast audio):</p> 
<pre>grep -n &quot;Periodic Advertising\|PA Sync\|PA Report\|Basic Audio Announcement\|Broadcast.*Announcement&quot; output.txt
</pre>
<p><b>Identify devices by appearance</b>:</p> 
<pre>grep -n &quot;Appearance:&quot; output.txt
</pre>
<h2>MGMT PROTOCOL FLOWS</h2>
<p>The Management Interface (MGMT) is the structured command/event protocol between userspace (typically <b>bluetoothd</b>) and the kernel Bluetooth subsystem. In btmon output, MGMT traffic is prefixed with <b>@</b> and provides insight into adapter configuration, device discovery, pairing, and connection management at a higher level than raw HCI. This section covers common MGMT protocol flows as seen through btmon.</p>
<p>For MGMT output format basics (line anatomy, Open/Close, parameters, events), see the &quot;Management Traffic&quot; subsection in READING THE OUTPUT above.</p> <h3>Initialization and Version Handshake</h3>
<p>When <b>bluetoothd</b> starts, it opens a management socket and queries the kernel for protocol version and supported features. This handshake must succeed before any controller operations:</p> 
<pre>@ MGMT Open: bluetoothd (privileged) version 1.23      {0x0001} 12:34:49.881936
@ MGMT Command: Read Management Ver.. (0x0001) plen 0  {0x0001} 12:34:49.882003
@ MGMT Event: Command Complete (0x0001) plen 6         {0x0001} 12:34:49.882010
      Read Management Version Information (0x0001) plen 3
        Status: Success (0x00)
        Version: 1.23
@ MGMT Command: Read Management Sup.. (0x0002) plen 0  {0x0001} 12:34:49.882050
@ MGMT Event: Command Complete (0x0001) plen 58        {0x0001} 12:34:49.882055
      Read Supported Commands (0x0002) plen 55
        Status: Success (0x00)
        Num of commands: 120
        Num of events: 38
</pre>
<p>After the version check, <b>bluetoothd</b> reads the controller list and queries each controller's information:</p> 
<pre>@ MGMT Command: Read Controller Index List (0x0003) plen 0  {0x0001} 12:34:49.882100
@ MGMT Event: Command Complete (0x0001) plen 7              {0x0001} 12:34:49.882105
      Read Controller Index List (0x0003) plen 4
        Status: Success (0x00)
        Num controllers: 1
        Controller: hci0
@ MGMT Command: Read Controller Inf.. (0x0004) plen 0  {0x0001} [hci0] 12:34:49.882200
@ MGMT Event: Command Complete (0x0001) plen 283       {0x0001} [hci0] 12:34:49.882210
      Read Controller Information (0x0004) plen 280
        Status: Success (0x00)
        Address: 00:11:22:33:44:55
        Bluetooth version: 5.4
        Manufacturer: Intel (2)
        Supported settings: 0x003effff
        Current settings: 0x00000080
</pre>
<p>Key things to check in the initialization flow:</p> <ul> <li><b>MGMT Open</b> -- Confirms <b>bluetoothd</b> connected. If missing, the daemon did not start or crashed before reaching MGMT setup.</li> <li><b>Version mismatch</b> -- If <b>bluetoothd</b> expects a newer MGMT version than the kernel provides, some features may be unavailable.</li> <li><b>Num controllers: 0</b> -- No Bluetooth hardware detected. Check <b>dmesg</b> for driver issues.</li> <li><b>Current settings</b> -- The bitmask shows what is currently enabled on the controller (Powered, LE, BR/EDR, SSP, etc.).</li>
</ul><h3>Adapter Configuration</h3>
<p>After reading controller info, <b>bluetoothd</b> configures the adapter with a series of MGMT commands before powering it on. The exact sequence depends on <b>main.conf</b> settings and adapter capabilities.</p>
<p><b>Loading stored keys</b>:</p> 
<pre>@ MGMT Command: Load Link Keys (0x0012) plen 3  {0x0001} [hci0] 12:34:50.001200
      Debug keys: Disabled (0x00)
      Key count: 0
@ MGMT Event: Command Complete (0x0001) plen 4   {0x0001} [hci0] 12:34:50.001220
      Load Link Keys (0x0012) plen 1
        Status: Success (0x00)
@ MGMT Command: Load Long Term Keys (0x0013) plen 2  {0x0001} [hci0] 12:34:50.001300
      Key count: 0
@ MGMT Event: Command Complete (0x0001) plen 4        {0x0001} [hci0] 12:34:50.001315
      Load Long Term Keys (0x0013) plen 1
        Status: Success (0x00)
@ MGMT Command: Load Identity Resolving Keys (0x0030) plen 2  {0x0001} [hci0] 12:34:50.001400
      Key count: 0
@ MGMT Event: Command Complete (0x0001) plen 4                {0x0001} [hci0] 12:34:50.001415
      Load Identity Resolving Keys (0x0030) plen 1
        Status: Success (0x00)
</pre>
<p>When bonded devices exist, the Key count will be non-zero and btmon will list each key entry. A large number of keys can indicate many paired devices; this is normal.</p>
<p><b>Setting adapter properties</b>:</p> 
<pre>@ MGMT Command: Set Secure Connections (0x002d) plen 1  {0x0001} [hci0] 12:34:50.002100
      Secure connections: Enabled (0x01)
@ MGMT Event: Command Complete (0x0001) plen 7          {0x0001} [hci0] 12:34:50.002120
      Set Secure Connections (0x002d) plen 4
        Status: Success (0x00)
        Current settings: 0x004e0a81
@ MGMT Command: Set Bondable (0x0009) plen 1            {0x0001} [hci0] 12:34:50.002200
      Bondable: Enabled (0x01)
@ MGMT Event: Command Complete (0x0001) plen 7          {0x0001} [hci0] 12:34:50.002220
      Set Bondable (0x0009) plen 4
        Status: Success (0x00)
        Current settings: 0x004e0a91
</pre>
<p><b>Powering on</b>:</p> 
<pre>@ MGMT Command: Set Powered (0x0005) plen 1     {0x0001} [hci0] 12:35:04.033564
      Powered: Enabled (0x01)
@ MGMT Event: Command Complete (0x0001) plen 7   {0x0001} [hci0] 12:35:04.114789
      Set Powered (0x0005) plen 4
        Status: Success (0x00)
        Current settings: 0x004e0ac1
</pre>
<p>Between the <b>Set Powered</b> command and its response, btmon will show the HCI commands the kernel sends to initialize the radio (see HCI INITIALIZATION SEQUENCE).</p> <h3>Discovery</h3>
<p>Device discovery is initiated through MGMT rather than raw HCI commands. <b>bluetoothd</b> (or <b>btmgmt</b>) sends a Start Discovery command specifying which transport types to scan.</p>
<p><b>Starting discovery</b>:</p> 
<pre>@ MGMT Command: Start Discovery (0x0023) plen 1  {0x0001} [hci0] 12:36:00.100200
      Address type: 0x07
        BR/EDR
        LE Public
        LE Random
@ MGMT Event: Command Complete (0x0001) plen 5   {0x0001} [hci0] 12:36:00.100500
      Start Discovery (0x0023) plen 2
        Status: Success (0x00)
        Address type: 0x07
</pre>
<p>After this, btmon shows the HCI-level scan commands the kernel issues (<b>LE Set Scan Parameters</b>, <b>LE Set Scan Enable</b>, and/or <b>Inquiry</b> for BR/EDR). Discovered devices appear as MGMT events:</p> 
<pre>@ MGMT Event: Device Found (0x0012) plen 38      {0x0001} [hci0] 12:36:00.250003
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      RSSI: -62
      Flags: 0x0000
      EIR Data:
        Name (complete): My Device
        TX power: 0
</pre>
<p><b>Service discovery</b> uses a filtered variant:</p> 
<pre>@ MGMT Command: Start Service Discovery (0x003a) plen 19  {0x0001} [hci0] 12:36:10.100200
      Address type: 0x06
        LE Public
        LE Random
      RSSI threshold: -127
      UUIDs: 1
        UUID: Heart Rate (0x180d)
@ MGMT Event: Command Complete (0x0001) plen 5            {0x0001} [hci0] 12:36:10.100500
      Start Service Discovery (0x003a) plen 2
        Status: Success (0x00)
</pre>
<p><b>Stopping discovery</b>:</p> 
<pre>@ MGMT Command: Stop Discovery (0x0024) plen 1   {0x0001} [hci0] 12:36:15.200100
      Address type: 0x07
@ MGMT Event: Command Complete (0x0001) plen 5    {0x0001} [hci0] 12:36:15.200400
      Stop Discovery (0x0024) plen 2
        Status: Success (0x00)
@ MGMT Event: Discovering (0x0013) plen 2         {0x0001} [hci0] 12:36:15.200500
      Address type: 0x07
      Discovery: Disabled (0x00)
</pre>
<p>Discovery problems to look for:</p> <ul> <li><b>Status: Busy (0x0a)</b> on Start Discovery -- Another discovery session is already active.</li> <li><b>Status: Not Powered (0x0f)</b> -- The adapter is not powered on.</li> <li><b>Status: RFKilled (0x12)</b> -- The radio is blocked by rfkill.</li> <li><b>No Device Found events</b> -- The remote device may not be advertising, or address type filtering may be wrong.</li>
</ul><h3>Pairing and Bonding via MGMT</h3>
<p>MGMT provides a high-level pairing interface. The host sends a <b>Pair Device</b> command; the kernel coordinates SMP or SSP as appropriate and reports the result.</p>
<p><b>Initiating pairing</b>:</p> 
<pre>@ MGMT Command: Pair Device (0x0019) plen 8      {0x0001} [hci0] 12:37:00.500200
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Capability: KeyboardDisplay (0x04)
</pre>
<p>After this command, btmon shows the underlying SMP or SSP exchange (see SMP PAIRING FLOW and HCI INITIALIZATION SEQUENCE for details). User interaction events may appear:</p> 
<pre>@ MGMT Event: User Confirmation Request (0x000f) plen 12  {0x0001} [hci0] 12:37:01.200100
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Value: 123456
@ MGMT Command: User Confirmation Reply (0x001e) plen 6   {0x0001} [hci0] 12:37:03.800200
      LE Address: AA:BB:CC:DD:EE:FF (Random)
@ MGMT Event: Command Complete (0x0001) plen 10            {0x0001} [hci0] 12:37:03.800350
      User Confirmation Reply (0x001e) plen 7
        Status: Success (0x00)
</pre>
<p>Or for passkey entry:</p> 
<pre>@ MGMT Event: User Passkey Request (0x0010) plen 6        {0x0001} [hci0] 12:37:01.200100
      LE Address: AA:BB:CC:DD:EE:FF (Random)
@ MGMT Command: User Passkey Reply (0x0020) plen 10       {0x0001} [hci0] 12:37:05.100200
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Passkey: 123456
</pre>
<p><b>Pairing success</b>:</p> 
<pre>@ MGMT Event: New Long Term Key (0x000a) plen 37   {0x0001} [hci0] 12:37:06.100200
      Store hint: Yes (0x01)
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Key type: Authenticated P-256 (0x03)
      Central: 0x00
      Encryption size: 16
@ MGMT Event: New Identity Resolving Key (0x0018) plen 30  {0x0001} [hci0] 12:37:06.100300
      Store hint: Yes (0x01)
      Random address: AA:BB:CC:DD:EE:FF
      LE Address: 11:22:33:44:55:66 (Public)
      Key: 00112233445566778899aabbccddeeff
@ MGMT Event: Command Complete (0x0001) plen 10   {0x0001} [hci0] 12:37:06.100500
      Pair Device (0x0019) plen 7
        Status: Success (0x00)
        LE Address: AA:BB:CC:DD:EE:FF (Random)
</pre>
<p>Key events to check after pairing:</p> <ul> <li><b>New Long Term Key</b> with <b>Store hint: Yes</b> -- The kernel is telling userspace to persist this key for future reconnections.</li> <li><b>New Identity Resolving Key</b> -- Reveals the device's real address behind an RPA. This is essential for address resolution on reconnect.</li> <li><b>Key type</b> -- <b>Authenticated P-256</b> indicates Secure Connections with MITM protection. <b>Unauthenticated P-256</b> means Just Works SC. <b>Authenticated</b> (no P-256) means Legacy with MITM.</li>
</ul><p><b>Pairing failure</b>:</p> 
<pre>@ MGMT Event: Command Complete (0x0001) plen 10   {0x0001} [hci0] 12:37:06.100500
      Pair Device (0x0019) plen 7
        Status: Authentication Failed (0x05)
        LE Address: AA:BB:CC:DD:EE:FF (Random)
</pre>
<p>MGMT pairing error codes:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Status</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Failed</td> <td>Generic failure; check SMP or HCI errors preceding this</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Connect Failed</td> <td>Could not establish connection before pairing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Authentication Failed</td> <td>SMP or SSP authentication did not succeed; check SMP Pairing Failed reason or HCI Authentication Failure event</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Timeout</td> <td>Pairing timed out; remote device may have gone out of range</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0b</td> <td style="border-right-style: solid;">Rejected</td> <td>Remote device rejected the pairing request</td> </tr> <tr> <td style="border-right-style: solid;">0x0d</td> <td style="border-right-style: solid;">Invalid Parameters</td> <td>Bad address type or capability value in the Pair Device command</td> </tr>
</table> <h3>Device Connection and Disconnection</h3>
<p>MGMT reports connection lifecycle events that complement the HCI-level events shown elsewhere in the trace.</p>
<p><b>Device connected</b>:</p> 
<pre>@ MGMT Event: Device Connected (0x000b) plen 13   {0x0001} [hci0] 12:36:18.974319
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Flags: 0x0000
      EIR Data Length: 0
</pre>
<p>This event follows the HCI <b>LE (Enhanced) Connection Complete</b> event. It tells userspace that a new connection is ready.</p>
<p><b>Device disconnected</b>:</p> 
<pre>@ MGMT Event: Device Disconnected (0x000c) plen 8  {0x0001} [hci0] 12:38:20.500200
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Reason: Connection timeout (0x01)
</pre>
<p>Disconnect reasons reported by MGMT:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Reason</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td style="border-right-style: solid;">Unspecified</td> <td>No reason provided; typically a local disconnect</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Connection timeout</td> <td>Link supervision timeout expired; device may be out of range</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Connection terminated by local host</td> <td>Local side initiated the disconnection</td> </tr> <tr> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Connection terminated by remote host</td> <td>Remote device initiated the disconnection</td> </tr>
</table>
<p><b>Unpair Device</b> removes stored keys and optionally disconnects:</p> 
<pre>@ MGMT Command: Unpair Device (0x001a) plen 7     {0x0001} [hci0] 12:39:00.100200
      LE Address: AA:BB:CC:DD:EE:FF (Random)
      Disconnect: Enabled (0x01)
@ MGMT Event: Command Complete (0x0001) plen 10    {0x0001} [hci0] 12:39:00.100500
      Unpair Device (0x001a) plen 7
        Status: Success (0x00)
</pre>
<h3>Advertising via MGMT</h3>
<p>Modern BlueZ configures advertising through MGMT commands rather than sending HCI LE advertising commands directly. This provides a multi-client advertising infrastructure.</p>
<p><b>Adding an advertisement</b>:</p> 
<pre>@ MGMT Command: Add Advertising (0x003e) plen 22   {0x0001} [hci0] 12:40:00.100200
      Instance: 1
      Flags: 0x0006
        The connectable flag will be managed
        The limited discoverable flag will be managed
      Duration: 0
      Timeout: 0
      Advertising data length: 6
      Scan response length: 0
@ MGMT Event: Command Complete (0x0001) plen 5      {0x0001} [hci0] 12:40:00.100500
      Add Advertising (0x003e) plen 2
        Status: Success (0x00)
        Instance: 1
</pre>
<p><b>Removing an advertisement</b>:</p> 
<pre>@ MGMT Command: Remove Advertising (0x003f) plen 1  {0x0001} [hci0] 12:41:00.100200
      Instance: 1
@ MGMT Event: Command Complete (0x0001) plen 5       {0x0001} [hci0] 12:41:00.100500
      Remove Advertising (0x003f) plen 2
        Status: Success (0x00)
        Instance: 1
</pre>
<p>For the HCI-level advertising commands that result from these MGMT operations, see ADVERTISING AND SCANNING.</p> <h3>Error Diagnosis</h3>
<p>MGMT Command Status and Command Complete events carry error codes that are distinct from HCI error codes. When diagnosing failures, check both layers.</p>
<p><b>MGMT error in Command Complete</b>:</p> 
<pre>@ MGMT Event: Command Complete (0x0001) plen 4    {0x0001} [hci0] 12:42:00.100200
      Set Powered (0x0005) plen 1
        Status: RFKilled (0x12)
</pre>
<p><b>MGMT Command Status</b> (asynchronous command accepted or rejected):</p> 
<pre>@ MGMT Event: Command Status (0x0002) plen 3     {0x0001} [hci0] 12:42:01.100200
      Start Discovery (0x0023) plen 0
        Status: Busy (0x0a)
</pre>
<p>MGMT error codes:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Code</td> <td style="border-right-style: solid;">Status</td> <td>Diagnostic Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x00</td> <td style="border-right-style: solid;">Success</td> <td>Command completed successfully</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x01</td> <td style="border-right-style: solid;">Unknown Command</td> <td>Kernel does not recognize the command; MGMT version may be too old</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x02</td> <td style="border-right-style: solid;">Not Connected</td> <td>Operation requires an active connection that does not exist</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x03</td> <td style="border-right-style: solid;">Failed</td> <td>Generic failure; check HCI events for root cause</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x04</td> <td style="border-right-style: solid;">Connect Failed</td> <td>Connection attempt failed at HCI level</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x05</td> <td style="border-right-style: solid;">Authentication Failed</td> <td>Pairing or authentication procedure failed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x06</td> <td style="border-right-style: solid;">Not Paired</td> <td>Operation requires an existing bond; device not paired</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x07</td> <td style="border-right-style: solid;">No Resources</td> <td>Kernel ran out of resources (memory, handles, etc.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x08</td> <td style="border-right-style: solid;">Timeout</td> <td>Operation timed out</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x09</td> <td style="border-right-style: solid;">Already Connected</td> <td>Connection already exists to target device</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0a</td> <td style="border-right-style: solid;">Busy</td> <td>Another operation is in progress (e.g., discovery running)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0b</td> <td style="border-right-style: solid;">Rejected</td> <td>Operation rejected by remote device or policy</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0c</td> <td style="border-right-style: solid;">Not Supported</td> <td>Feature not supported by this controller or kernel version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0d</td> <td style="border-right-style: solid;">Invalid Parameters</td> <td>Bad parameters in the command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0e</td> <td style="border-right-style: solid;">Disconnected</td> <td>Connection was lost during the operation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0f</td> <td style="border-right-style: solid;">Not Powered</td> <td>Controller is not powered on; call Set Powered first</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x10</td> <td style="border-right-style: solid;">Cancelled</td> <td>Operation was cancelled by the user or another command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x11</td> <td style="border-right-style: solid;">Invalid Index</td> <td>Controller index does not exist</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x12</td> <td style="border-right-style: solid;">RFKilled</td> <td>Radio is disabled by rfkill; unblock with <b>rfkill unblock bluetooth</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x13</td> <td style="border-right-style: solid;">Already Paired</td> <td>Device is already paired; unpair first if re-pairing is needed</td> </tr> <tr> <td style="border-right-style: solid;">0x14</td> <td style="border-right-style: solid;">Permission Denied</td> <td>Process lacks required privileges (CAP_NET_ADMIN)</td> </tr>
</table>
<p><b>Correlating MGMT and HCI errors</b>: When MGMT reports <b>Failed</b> (0x03) or <b>Authentication Failed</b> (0x05), look at the HCI events immediately preceding the MGMT response. The HCI-level error (e.g., <b>Authentication Failure (0x05)</b>, <b>Connection Timeout</b> <b>(0x08)</b>) provides the specific hardware-level cause.</p> <h3>Automating MGMT Analysis</h3>
<p><b>List all MGMT commands and events</b>:</p> 
<pre>grep -n &quot;@ MGMT&quot; output.txt
</pre>
<p><b>Find MGMT errors (non-zero status)</b>:</p> 
<pre>grep -n &quot;@ MGMT&quot; output.txt | grep -v &quot;Status: Success&quot;
</pre>
<p><b>Track adapter power state changes</b>:</p> 
<pre>grep -n &quot;Set Powered\|RFKilled\|Not Powered&quot; output.txt
</pre>
<p><b>Find all discovery activity</b>:</p> 
<pre>grep -n &quot;Start Discovery\|Stop Discovery\|Device Found\|Discovering&quot; output.txt
</pre>
<p><b>Find pairing activity via MGMT</b>:</p> 
<pre>grep -n &quot;Pair Device\|User Confirmation\|User Passkey\|New Long Term Key\|New Identity Resolving Key\|Authentication Failed&quot; output.txt
</pre>
<p><b>Find connection lifecycle events</b>:</p> 
<pre>grep -n &quot;Device Connected\|Device Disconnected\|Unpair Device&quot; output.txt
</pre>
<p><b>Identify which MGMT clients are active</b>:</p> 
<pre>grep -n &quot;@ MGMT Open\|@ MGMT Close&quot; output.txt
</pre>
<p><b>Full MGMT diagnosis pattern</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find <b>MGMT Open</b> -- confirm <b>bluetoothd</b> connected and note socket ID</dd> 
<dt>2.</dt> 
<dd>Check <b>Read Controller Information</b> -- verify address, version, and current settings</dd> 
<dt>3.</dt> 
<dd>Find <b>Set Powered</b> -- confirm the adapter was powered on successfully</dd> 
<dt>4.</dt> 
<dd>Search for non-Success status codes -- these indicate failures</dd> 
<dt>5.</dt> 
<dd>For pairing issues, find <b>Pair Device</b> and trace forward to its <b>Command Complete</b> response</dd> 
<dt>6.</dt> 
<dd>For connection issues, find <b>Device Connected</b>/<b>Device</b> <b>Disconnected</b> and check the disconnect reason</dd>
</dl><h2>EXAMPLES</h2> <h3>Capture the traces from hci0 to hcidump.log file</h3> 
<pre>$ btmon -i hci0 -w hcidump.log
</pre>
<h3>Open the trace file</h3> 
<pre>$ btmon -r hcidump.log
</pre>
<h3>Open the trace file with wall-clock timestamps</h3> 
<pre>$ btmon -t -r hcidump.log
</pre>
<h3>Open the trace file with full date and time</h3> 
<pre>$ btmon -T -r hcidump.log
</pre>
<h2>AUTOMATED TRACE ANALYSIS</h2>
<p>This section provides guidance for analyzing btmon traces programmatically or with AI assistance. Each topic references the detailed protocol section earlier in this document.</p> <h3>Recommended Workflow</h3> <dl> 
<dt>1.</dt> 
<dd><b>Get an overview</b>: Start with <b>btmon -a &lt;file&gt;</b> to see packet counts, connection handles, device addresses, and traffic volumes.</dd> 
<dt>2.</dt> 
<dd><b>Decode with timestamps</b>: Use <b>btmon -t -r &lt;file&gt; &gt; output.txt</b> to produce a text file with wall-clock timestamps for analysis.</dd> 
<dt>3.</dt> 
<dd><b>Identify connections</b>: Search for connection establishment events to build a handle-to-address mapping:</dd>
</dl> 
<pre>grep -n &quot;Connection Complete\|Enhanced Connection Complete\|CIS Established&quot; output.txt
</pre>
<dl> 
<dt>4.</dt> 
<dd><b>Track disconnections</b>: Search for disconnect events and their reasons:</dd>
</dl> 
<pre>grep -n &quot;Disconnect Complete&quot; output.txt
</pre>
<p>Then examine the lines following each match for the <b>Reason:</b> field. See HCI ERROR AND DISCONNECT REASON CODES for interpretation.</p>
<dl> 
<dt>5.</dt> 
<dd><b>Check pairing/security</b>: Search for SMP activity (see SMP PAIRING FLOW):</dd>
</dl> 
<pre>grep -n &quot;Pairing Request\|Pairing Response\|Pairing Failed\|Encryption Change&quot; output.txt
</pre>
<dl> 
<dt>6.</dt> 
<dd><b>Identify LE Audio</b>: Search for ASCS and CIS activity (see LE AUDIO PROTOCOL FLOW):</dd>
</dl> 
<pre>grep -n &quot;ASE Control Point\|CIG Parameters\|Create Connected Isochronous\|CIS Established\|Setup ISO Data Path&quot; output.txt
</pre>
<dl> 
<dt>7.</dt> 
<dd><b>Check for errors</b>: Search across all protocol layers (see PROTOCOL ERROR CODES):</dd>
</dl> 
<pre># HCI-level errors
grep -n &quot;Status:&quot; output.txt | grep -v &quot;Success&quot;
# ATT-level errors
grep -n &quot;Error Response&quot; output.txt
# SMP failures
grep -n &quot;Pairing Failed&quot; output.txt
# L2CAP rejections
grep -n &quot;Connection refused&quot; output.txt
</pre>
<dl> 
<dt>8.</dt> 
<dd><b>Extract GATT discovery</b>: Filter the GATT service/characteristic discovery traffic (see RECONSTRUCTING A GATT DATABASE FROM SNOOP TRACES):</dd>
</dl> 
<pre># Find all service discovery responses
grep -n &quot;Read By Group Type Response\|Attribute group list\|Handle range.*UUID&quot; output.txt
# Find all characteristic discovery responses
grep -n &quot;Read By Type Response\|Properties:\|Value Handle:\|Value UUID:&quot; output.txt
# Find all descriptor discovery responses
grep -n &quot;Find Information Response\|Format:\|Handle:.*UUID:&quot; output.txt
# Find targeted service searches
grep -n &quot;Find By Type Value&quot; output.txt
</pre>
<dl> 
<dt>9.</dt> 
<dd><b>Check L2CAP channels</b>: Identify protocol usage and channel issues (see L2CAP CHANNEL TRACKING):</dd>
</dl> 
<pre>grep -n &quot;PSM:\|Connection Request\|Connection Response\|Parameter Update&quot; output.txt
</pre>
<dl> 
<dt>10.</dt> 
<dd><b>Check advertising</b>: See what devices are visible and what they advertise (see ADVERTISING AND SCANNING):</dd>
</dl> 
<pre>grep -n &quot;Advertising Report\|Name (complete):\|Appearance:&quot; output.txt
</pre>
<h3>Key Patterns for Connection Lifecycle</h3>
<p>A complete connection lifecycle for an LE ACL connection follows this pattern in the trace:</p> <dl> 
<dt>1.</dt> 
<dd><b>LE Enhanced Connection Complete</b> -- connection established, note the Handle and Peer address</dd> 
<dt>2.</dt> 
<dd><b>LE Connection Update Complete</b> -- connection parameters changed (may occur zero or more times)</dd> 
<dt>3.</dt> 
<dd><b>Encryption Change</b> -- link encrypted (may show encryption algorithm). See SMP PAIRING FLOW for the SMP exchange that precedes this.</dd> 
<dt>4.</dt> 
<dd>ACL Data with ATT/SMP/L2CAP -- service discovery and data exchange. See RECONSTRUCTING A GATT DATABASE FROM SNOOP TRACES for GATT, L2CAP CHANNEL TRACKING for channel setup, and PROTOCOL ERROR CODES for error interpretation.</dd> 
<dt>5.</dt> 
<dd><b>Disconnect Complete</b> -- connection ended, check Reason field. See HCI ERROR AND DISCONNECT REASON CODES for reason codes.</dd>
</dl><p>For LE Audio connections, additional steps appear between 3 and 5 (see LE AUDIO PROTOCOL FLOW for full details):</p> <ul> <li>ATT operations on PACS/ASCS characteristics (codec negotiation)</li> <li><b>LE Set CIG Parameters</b> command and response</li> <li><b>LE Create CIS</b> command</li> <li><b>LE CIS Established</b> event (note the CIS handle)</li> <li><b>LE Setup ISO Data Path</b> command</li> <li>ISO Data TX/RX (audio streaming)</li> <li><b>Disconnect Complete</b> on CIS handle (stream ended)</li> <li><b>LE Remove CIG</b> (group removed)</li>
</ul><h3>Common Debugging Scenarios</h3>
<p><b>Pairing failure diagnosis</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find <b>Pairing Request</b> -- note IO capabilities and auth requirements</dd> 
<dt>2.</dt> 
<dd>Find <b>Pairing Response</b> -- compare to determine association model</dd> 
<dt>3.</dt> 
<dd>If <b>Pairing Failed</b> appears, the reason code identifies the failure (see SMP PAIRING FLOW)</dd> 
<dt>4.</dt> 
<dd>If <b>Encryption Change</b> shows <b>Status: Success</b>, pairing succeeded</dd> 
<dt>5.</dt> 
<dd>If no SMP traffic on reconnect but <b>Encryption Change</b> fails, the bond was lost on one side</dd>
</dl><p><b>Audio streaming failure diagnosis</b> (see LE AUDIO PROTOCOL FLOW):</p> <dl> 
<dt>1.</dt> 
<dd>Check PACS reads -- do both devices support compatible codecs?</dd> 
<dt>2.</dt> 
<dd>Check ASE Control Point Config Codec -- was it accepted?</dd> 
<dt>3.</dt> 
<dd>Check ASE state notifications -- did the ASE reach Streaming?</dd> 
<dt>4.</dt> 
<dd>Check <b>CIS Established</b> -- was Status Success?</dd> 
<dt>5.</dt> 
<dd>Check <b>Setup ISO Data Path</b> -- was it configured?</dd> 
<dt>6.</dt> 
<dd>Check for ISO Data packets -- is audio actually flowing?</dd>
</dl><p><b>GATT operation rejected</b> (see PROTOCOL ERROR CODES):</p> <dl> 
<dt>1.</dt> 
<dd>Find <b>Error Response</b> -- note the error code</dd> 
<dt>2.</dt> 
<dd><b>Insufficient Encryption</b> (0x0f) → expect <b>LE Start Encryption</b> to follow</dd> 
<dt>3.</dt> 
<dd><b>Authentication Insufficient</b> (0x05) → expect SMP pairing to follow</dd> 
<dt>4.</dt> 
<dd>After security is established, the ATT operation should be retried</dd>
</dl><p><b>Connection parameter negotiation failure</b>:</p> <dl> 
<dt>1.</dt> 
<dd>Find <b>Connection Parameter Update Request</b> (L2CAP level)</dd> 
<dt>2.</dt> 
<dd>Check the Response -- <b>rejected</b> means the central denied it</dd> 
<dt>3.</dt> 
<dd>Alternatively, find <b>LE Connection Update Complete</b> (HCI level)</dd> 
<dt>4.</dt> 
<dd>Check Status -- non-zero means the controller rejected the update</dd>
</dl><h3>Vendor-Specific Events</h3>
<p>Vendor-specific HCI events (event code 0xFF) contain controller-manufacturer diagnostic data. btmon decodes some vendor events for known manufacturers (Intel, Broadcom, etc.) but many sub-events show as <b>Unknown</b> with raw hex data. These are expected and generally not actionable without vendor documentation.</p>
<p>Intel controllers emit extended telemetry events (subevent 0x8780) that include connection quality metrics, error counters, and firmware state. Partial decoding is available in <b>monitor/intel.c</b>.</p> <h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>SEE ALSO</h2>
<p>btsnoop(7)</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;, Tedd Ho-Jeong An &lt;tedd.an@intel.com&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
