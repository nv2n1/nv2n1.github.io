---
title: "randpktdump(1)"
name: "randpktdump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-randpktdump/"
description: "randpktdump – Provide an interface to generate random captures using randpkt"
---

<p>randpktdump – Provide an interface to generate random captures using randpkt</p> <h2>SYNOPSIS</h2>
<pre><code>randpktdump [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --maxbytes=&lt;bytes&gt; ] [ --count=&lt;num&gt; ] [ --delay=&lt;ms&gt; ] [ --random-type=&lt;true|false&gt; ] [ --all-random=&lt;true|false&gt; ] [ --type=&lt;packet type&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>randpktdump</b> is a extcap tool that provides access to the random packet generator (randpkt). It is mainly used for testing and educational purpose.</p> <h2>OPTIONS</h2>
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
<p>--maxbytes=&lt;bytes&gt;</p>
<p>Set the max number of bytes per packet.</p>
<p>--count=&lt;num&gt;</p>
<p>Number of packets to generate (-1 for infinite).</p>
<p>--delay=&lt;ms&gt;</p>
<p>Wait a number of milliseconds after writing each packet.</p>
<p>--random-type</p>
<p>Choose a random packet type for all packets if set to true.</p>
<p>--all-random</p>
<p>Choose a different random packet type for each packet if set to true.</p>
<p>--type=&lt;packet type&gt;</p>
<p>Use the selected packet type. To list all the available packet type, run randpktdump --help.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>randpktdump --help</pre> <p>To see program version:</p>
 <pre>randpktdump --version</pre> <p>To see interfaces:</p>
 <pre>randpktdump --extcap-interfaces</pre> <p><b>Example output</b></p>
 <pre>interface {value=randpkt}{display=Random packet generator}</pre> <p>To see interface DLTs:</p>
 <pre>randpktdump --extcap-interface=randpkt --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=1}{name=randpkt}{display=Ethernet}</pre> <p>To see interface configuration options:</p>
 <pre>randpktdump --extcap-interface=randpkt --extcap-config</pre> <p><b>Example output</b></p>
 <pre>arg {number=0}{call=--maxbytes}{display=Max bytes in a packet}{type=unsigned}{range=1,5000}{default=5000}{tooltip=The max number of bytes in a packet}
arg {number=1}{call=--count}{display=Number of packets}{type=long}{default=1000}{tooltip=Number of packets to generate (-1 for infinite)}
arg {number=2}{call=--delay}{display=Packet delay (ms)}{type=long}{default=0}{tooltip=Milliseconds to wait after writing each packet}
arg {number=3}{call=--random-type}{display=Random type}{type=boolflag}{default=false}{tooltip=The packets type is randomly chosen}
arg {number=4}{call=--all-random}{display=All random packets}{type=boolflag}{default=false}{tooltip=Packet type for each packet is randomly chosen}
arg {number=5}{call=--type}{display=Type of packet}{type=selector}{tooltip=Type of packet to generate}
value {arg=5}{value=arp}{display=Address Resolution Protocol}
[...]
value {arg=5}{value=usb-linux}{display=Universal Serial Bus with Linux specific header}</pre> <p>To capture:</p>
 <pre>randpktdump --extcap-interface=randpkt --fifo=/tmp/randpkt.pcapng --capture</pre> 
<p><br/>
<b>Note</b></p><p>To stop capturing CTRL+C/kill/terminate the application.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4), <a href="/docs/linux/man/1-randpkt/">randpkt</a>(1)</p> <h2>NOTES</h2>
<p><b>randpktdump</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dario Lombardo &lt;lomato[AT]gmail.com&gt;</p>
