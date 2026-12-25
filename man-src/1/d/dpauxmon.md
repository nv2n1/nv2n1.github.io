---
title: "dpauxmon(1)"
name: "dpauxmon"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpauxmon/"
description: "dpauxmon – Provide interfaces to capture DisplayPort AUX channel data."
---

<p>dpauxmon – Provide interfaces to capture DisplayPort AUX channel data.</p> <h2>SYNOPSIS</h2>
<p>dpauxmon [ --help ] [ --version ] [ --extcap-interfaces ] [ --extcap-dlts ] [ --extcap-interface=&lt;interface&gt; ] [ --extcap-config ] [ --extcap-capture-filter=&lt;capture filter&gt; ] [ --capture ] [ --fifo=&lt;path to file or pipe&gt; ] [ --interface_id=&lt;Interface ID to capture&gt; ]</p><p>dpauxmon --extcap-interfaces</p><p>dpauxmon --extcap-interface=&lt;interface&gt; --extcap-dlts</p><p>dpauxmon --extcap-interface=&lt;interface&gt; --extcap-config</p><p>dpauxmon --extcap-interface=&lt;interface&gt; --fifo=&lt;path to file or pipe&gt; --capture --interface_id=interface_id</p><h2>DESCRIPTION</h2>
<p><b>dpauxmon</b> is an extcap tool that can capture DisplayPort AUX channel data from linux kernel drivers using the generic netlink interface.</p>
<p>Supported interfaces:</p>

<p>1.dpauxmon</p> <h2>OPTIONS</h2>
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
<p>Start capturing from specified interface and save it in place specified by --fifo.</p>
<p>--fifo=&lt;path to file or pipe&gt;</p>
<p>Save captured packet to file or send it through pipe.</p>
<p>--interface_idt=&lt;interface id&gt;</p>
<p>The interface for capture.</p> <h2>EXAMPLES</h2>
<p>To see program arguments:</p>
 <pre>dpauxmon --help</pre> <p>To see program version:</p>
 <pre>dpauxmon --version</pre> <p>To see interfaces:</p>
 <pre>dpauxmon --extcap-interfaces</pre> <p>Only one interface (dpauxmon) is supported.</p>
<p><b>Example output</b></p>
 <pre>interface {value=dpauxmon}{display=DisplayPort AUX channel capture}</pre> <p>To see interface DLTs:</p>
 <pre>dpauxmon --extcap-interface=dpauxmon --extcap-dlts</pre> <p><b>Example output</b></p>
 <pre>dlt {number=275}{name=dpauxmon}{display=DisplayPort AUX channel monitor DLT}</pre> <p>To see interface configuration options:</p>
 <pre>dpauxmon --extcap-interface=dpauxmon --extcap-config</pre> <p><b>Example output</b></p>
 <pre>dpauxmon --extcap-interface=dpauxmon --extcap-config
arg {number=0}{call=--interface_id}{display=Interface Id}
    {type=unsigned}{tooltip=The Interface Id}
    {required=true}</pre> <p>To capture:</p>
 <pre>dpauxmon --extcap-interface=dpauxmon --fifo=/tmp/dpauxmon.pcap --capture --interface_id 0</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wireshark/">wireshark</a>(1), <a href="/docs/linux/man/1-tshark/">tshark</a>(1), <a href="/docs/linux/man/1-dumpcap/">dumpcap</a>(1), extcap(4)</p> <h2>NOTES</h2>
<p><b>dpauxmon</b> is part of the <b>Wireshark</b> distribution. The latest version of <b>Wireshark</b> can be found at <i></i> &lt;https://www.wireshark.org&gt;.</p>
<p>HTML versions of the Wireshark project man pages are available at <i></i> &lt;https://www.wireshark.org/docs/man-pages&gt;.</p> <h2>AUTHORS</h2>
<p><b>Original Author</b> <br/> Dirk Eibach &lt;dirk.eibach[AT]gdsys.cc&gt;</p>
