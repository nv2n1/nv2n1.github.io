---
title: "udpdump(1)"
name: "udpdump"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udpdump/"
description: "udpdump – Provide a UDP receiver that gets packets from network devices (like Aruba routers) and exports them in PCAP format."
---

<p>udpdump – Provide a UDP receiver that gets packets from network devices (like Aruba routers) and exports them in PCAP format.</p> <h2>SYNOPSIS</h2>
<pre><code>udpdump [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --port=&lt;port&gt; ] [ --payload=&lt;type&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>udpdump</b> is a extcap tool that provides a UDP receiver that listens for exported datagrams coming from any source (like Aruba routers) and exports them in PCAP format. This provides the user two basic functionalities: the first one is to have a listener that prevents the localhost to send back an ICMP port-unreachable packet. The second one is to strip out the lower layers (layer 2, IP, UDP) that are useless (are used just as export vector). The format of the exported datagrams are EXPORTED_PDU, as specified in <i></i> &lt;https://gitlab.com/wireshark/wireshark/-/raw/master/epan/exported_pdu.h&gt;</p> <h2>OPTIONS</h2>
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
<p>Start capturing from specified interface save saved it in place specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--port=&lt;port&gt;</p>
<p>Set the listener port. Port 5555 is the default.</p>
<p>--payload=&lt;type&gt;</p>
<p>Set the payload of the exported PDU. Default: data.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>udpdump --help</pre> <p>To see program version:</p>
 <pre>udpdump --version</pre> <p>To see interfaces:</p>
 <pre>udpdump --extcap-interfaces</pre> <p><b>Example output</b></p>
 <pre>interface {value=udpdump}{display=UDP Listener remote capture}</pre> <p>To see interface DLTs:</p>
 <pre>udpdump --extcap-interface=udpdump --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=252}{name=udpdump}{display=Exported PDUs}</pre> <p>To see interface configuration options:</p>
 <pre>udpdump --extcap-interface=udpdump --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--port}{display=Listen port}{type=unsigned}{range=1,65535}{default=5555}{tooltip=The port the receiver listens on}</pre> <p>To capture:</p>
 <pre>udpdump --extcap-interface=randpkt --fifo=/tmp/randpkt.pcapng --capture</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate the application.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4)</p> <h2>NOTES</h2>
<p><b>udpdump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dario Lombardo &lt;lomato[AT]gmail.com&gt;</p>
