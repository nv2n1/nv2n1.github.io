---
title: "sdjournal(1)"
name: "sdjournal"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdjournal/"
description: "sdjournal – Provide an interface to capture systemd journal entries."
---

<p>sdjournal – Provide an interface to capture systemd journal entries.</p> <h2>SYNOPSIS</h2>
<pre><code>sdjournal [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --start-from=&lt;entry count&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>sdjournal</b> is an extcap tool that allows one to capture systemd journal entries. It can be used to correlate system events with network traffic.</p>
<p>Supported interfaces:</p>

<p>1.sdjournal</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Print program arguments.</p>
<p>--version</p>
<p>Print program version.</p>
<p>--extcap-interfaces</p>
<p>List available interfaces.</p>
<p>--extcap-interface=&lt;interface&gt;</p>
<p>Use specified interfaces.</p>
<p>--extcap-dlts</p>
<p>List DLTs of specified interface.</p>
<p>--extcap-config</p>
<p>List configuration options of specified interface.</p>
<p>--capture</p>
<p>Start capturing from specified interface and write raw packet data to the location specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--start-from=&lt;entry count&gt;</p> <p>Start from the last &lt;entry count&gt; entries, similar to the &quot;-n&quot; or &quot;--lines&quot; argument for the <a href="/docs/linux/man/1-tail/">tail</a>(1) command. Values prefixed with a <b>+</b> sign start from the beginning of the journal, otherwise the count starts from the end. The default value is 10. To include all entries use <b>+0</b>.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>sdjournal --help</pre> <p>To see program version:</p>
 <pre>sdjournal --version</pre> <p>To see interfaces:</p>
 <pre>sdjournal --extcap-interfaces</pre> <p>Only one interface (sdjournal) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=sdjournal}{display=systemd journal capture}</pre> <p>To see interface DLTs:</p>
 <pre>sdjournal --extcap-interface=sdjournal --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=147}{name=sdjournal}{display=USER0}</pre> <p>To see interface configuration options:</p>
 <pre>sdjournal --extcap-interface=sdjournal --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--start-from}{display=Starting position}{type=string}
    {tooltip=The journal starting position. Values with a leading &quot;+&quot; start from the beginning, similar to the &quot;tail&quot; command}</pre> <p>To capture:</p>
 <pre>sdjournal --extcap-interface=sdjournal --fifo=/tmp/sdjournal.pcap --capture</pre> <p>To capture all entries since the system was booted:</p>
 <pre>sdjournal --extcap-interface=sdjournal --fifo=/tmp/sdjournal.pcap --capture --start-from +0</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate the application.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4), tcpdump(1)</p> <h2>NOTES</h2>
<p><b>sdjournal</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Gerald Combs &lt;gerald[AT]wireshark.org&gt;</p>
