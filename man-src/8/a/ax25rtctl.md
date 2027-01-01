---
title: "ax25rtctl(8)"
name: "ax25rtctl"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ax25rtctl/"
description: "ax25rtctl – AX.25 routing control program"
---

<p>ax25rtctl – AX.25 routing control program</p> <h2>SYNOPSIS</h2>
<pre><code>ax25rtctl [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ax25rtctl</b> is a program to control ax25rtd. There are several options:</p>
<dl> 
<dt><b>-a, --add ax25 &lt;callsign&gt; &lt;dev&gt; &lt;time&gt; [digipeater]</b></dt> 
<dd>Add an entry to the AX.25 routing table. If time is &quot;0&quot; this entry will be marked permanent, hence: the daemon will not overwrite this route.</dd> 
<dt><b>-d, --del ax25 &lt;callsign&gt; &lt;dev&gt;</b></dt> 
<dd>Remove an entry from the AX.25 routing table.</dd> 
<dt><b>-a, --add ip &lt;ip&gt; &lt;dev&gt; &lt;time&gt; &lt;call&gt; &lt;ipmode&gt;</b></dt> 
<dd>Add an entry to the IP routing table. If time is &quot;0&quot; the entry will be marked permanent.</dd> 
<dt><b>-d, --del ip &lt;ip&gt;</b></dt> 
<dd>Remove an entry from the IP routing table.</dd> 
<dt><b>-l, --list ax25</b></dt> 
<dd>Lists the content of the cache for the AX.25 routing table.</dd> 
<dt><b>-l, --list ip</b></dt> 
<dd>Lists the content of the cache for the IP routing table.</dd> 
<dt><b>-e, --expire &lt;minutes&gt;</b></dt> 
<dd>Removes the entries older than &lt;minutes&gt; from the caches and the kernel routing tables.</dd> 
<dt><b>-s, --save</b></dt> 
<dd>Saves the AX.25 and IP cache to /var/ax25/ax25rtd/ax25_route and /var/ax25/ax25rtd/ip_route (or the files specified in /etc/ax25/ax25rtd.conf).</dd> 
<dt><b>-r, --reload</b></dt> 
<dd>Reloads the config file /etc/ax25/ax25rtd.conf. This will *not* affect the caches or the heard list.</dd> 
<dt><b>-q, --shutdown</b></dt> 
<dd>Same as 'killall -TERM ax25rtd' ;-)</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Prints version.</dd>
</dl>
<p>Note that you can specify either the port name (as defined in /etc/ax25/axports) or the interface name (shown by ifconfig). If names conflict (i.e. port scc0 is in fact interface scc3, and vica versa), the interface name has precedence over the port name. Example:</p>
<p> <br/> ax25rtctl --add ax25 dl0tha scc3 0 db0pra</p>
<p>is equivalent to</p>
<p> <br/> ax25rtctl --add ax25 dl0tha 9k6 0 db0pra</p>
<p>All commands return port names in their output, though. With one exception: ax25_route and ip_route use interface names.</p>
 <h2>FILES</h2>
<p>/etc/ax25/ax25rtd.conf</p> <h2>SEE ALSO</h2>
<p><b>ax25rtd.conf</b>(5), <b>ax25rtd</b>(8).</p> <h2>AUTHORS</h2>
<pre>Joerg Reuter &lt;jreuter@poboxes.com&gt;
Klaus Kudielka OE1KIB</pre>
