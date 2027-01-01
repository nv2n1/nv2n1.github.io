---
title: "plotnetcfg(8)"
name: "plotnetcfg"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plotnetcfg/"
description: "plotnetcfg – plot diagram of network configuration"
---

<p>plotnetcfg – plot diagram of network configuration</p> <h2>SYNOPSIS</h2>
<pre><code>plotnetcfg [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>plotnetcfg</b> is a tool that scans networking configuration on the machine and outputs a diagram of the configuration hierarchy.</p>
<p>By default, the output is in the <b>dot</b> language. The output can be converted by the <b><a href="/docs/linux/man/1-dot/">dot</a></b>(1) tool from <b><a href="/docs/linux/man/7-graphviz/">graphviz</a></b>(7) package to various formats such as PDF, PostScript or SVG.</p>
<p><b>plotnetcfg</b> is able to scan different network name spaces and figure out relations that span name spaces. It supports all kinds of network interfaces and understands specifics of VLANs, bridges, veth pairs and Open vSwitch.</p>
<p>The tool has to be run under root or with both CAP_SYS_ADMIN and CAP_NET_ADMIN capabilities. See <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) for details.</p>
<p><b>plotnetcfg</b> is lightweight with as few library dependencies as possible. Currently, the only dependencies are <b>libc</b> and <b>libjansson</b>. Optionally, it can be statically linked against the latter which allows the <b>plotnetcfg</b> binary to be copied to a target machine and run there (provided it has the same or newer version of <b>glibc</b> as <b>plotnetcfg</b> was compiled against).</p>
<p>See EXAMPLES for typical <b>plotnetcfg</b> usage.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, </b><b>--format</b>=<i>FORMAT</i></dt> 
<dd>Set output format. When not specified, <b>dot</b> is used.</dd> 
<dt><b>-F, </b><b>--list-formats</b></dt> 
<dd>Print available output formats.</dd> 
<dt><b>-D, </b><b>--ovs-db</b>=<i>PATH</i></dt> 
<dd>Path to the socket used to communicate with Open vSwitch database server. Only UNIX sockets are supported. The default is <b>/var/run/openvswitch/db.sock</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print short help and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Display network configuration of the local machine:</p>
<p><b>plotnetcfg | dot -Tpdf | okular -</b></p>
<p>Save network configuration to a file for later analysis:</p>
<p><b>plotnetcfg &gt;</b> <i>file</i></p>
<p>Create PDF with network configuration of a remote machine:</p>
<p><b>scp /usr/sbin/plotnetcfg</b> <b>root@</b><i>target</i><b>:</b>
<br/>
<b>ssh</b> <b>root@</b><i>target</i> <b>./plotnetcfg | dot -Tpdf &gt;</b> <i>file.pdf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1), <b><a href="/docs/linux/man/7-graphviz/">graphviz</a></b>(7), <b><a href="/docs/linux/man/5-plotnetcfg-json/">plotnetcfg-json</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p><b>plotnetcfg</b> was written and is maintained by Jiri Benc &lt;jbenc@redhat.com&gt;.</p>
