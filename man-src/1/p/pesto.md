---
title: "pesto(1)"
name: "pesto"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pesto/"
description: "pesto – Configure a running passt(1) or pasta(1) instance."
---

<p><b>pesto</b> - Configure a running <b>passt</b>(1) or <b>pasta</b>(1) instance.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pesto [OPTION]... PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>pesto</b> is a client to view and update the port forwarding configuration of a running <b>passt</b>(1) or <b>pasta</b>(1) instance.</p>
<p><i>PATH</i> gives the path to the UNIX domain socket created by <b>passt</b> or <b>pasta</b>. It should match the <b>-c</b> command line option given to that instance.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Be verbose.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.  </dd> 
<dt><b>-s</b>, <b>--show</b></dt> 
<dd>Show the forwarding configuration before and after changes are applied.  </dd> 
<dt><b>-A</b>, <b>--add</b></dt> 
<dd>Add the port forwarding specifiers following this option to the current forwarding table, rather than replacing it. <p>This option can be given multiple times, as it might follow previous deletions (see <b>--delete</b> below), and implies that all the specifiers following it, before a further <b>--delete</b> option occurs, will be handled as additions.</p> <p>See the section <b>Adding, deleting, clearing rules</b> in the <b>NOTES</b> for more details.</p>  </dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Delete the port forwarding specifiers following this option from the current forwarding table, rather than adding them to it. <p>This option can be given multiple times, as it might follow previous additions (see <b>--add</b> above), and implies that all the specifiers following it, before a further <b>--add</b> option occurs, will be handled as deletions.</p> <p>See the section <b>Adding, deleting, clearing rules</b> in the <b>NOTES</b> for more details.</p>  </dd> 
<dt><b>-C</b>, <b>--clear</b> <b><i>pif</i></b></dt> 
<dd>Clear the forwarding table associated to a given <i>pif</i>, that is, a conceptual type of interface in <b>passt</b>(1) or <b>pasta</b>(1) representing a specific data path and direction. <p>The available <i>pif</i> names can be obtained by querying the current forwarding configuration, which can be done by calling <b>pesto</b>(1) without options.</p> <p>See the section <b>Adding, deleting, clearing rules</b> in the <b>NOTES</b> for more details.</p>  </dd> 
<dt><b>-t</b>, <b>--tcp-ports</b> <b><i>spec</i></b></dt> 
<dd>Configure TCP port forwarding to guest or namespace. <i>spec</i> can be one of:</dd>
</dl> 
<dl> 
<dt><b>none</b></dt> 
<dd>Don't forward any ports  </dd> 
<dt>[<i>address</i>[<b>%</b><i>interface</i>]<b>/</b>]<i>ports</i> ...</dt> 
<dd>Specific ports to forward. Optionally, a specific listening address and interface name (since Linux 5.7) can be specified. <i>ports</i> may be either:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Forward all unbound, non-ephemeral ports, as permitted by current capabilities. No failures are reported for unavailable ports, unless no ports could be forwarded at all.</dd>
</dl> 
<p>or a comma-separated list of entries which may be any of:</p><dl> 
<dt><i>first</i>[<b>-</b><i>last</i>][<b>:</b><i>tofirst</i>[<b>-</b><i>tolast</i>]]</dt> 
<dd>Include range. Forward port numbers between <i>first</i> and <i>last</i> (inclusive) to ports between <i>tofirst</i> and <i>tolast</i>. If <i>tofirst</i> and <i>tolast</i> are omitted, assume the same as <i>first</i> and <i>last</i>. If <i>last</i> is omitted, assume the same as <i>first</i>.  </dd> 
<dt><b>~</b><i>first</i>[<b>-</b><i>last</i>]</dt> 
<dd>Exclude range. Don't forward port numbers between <i>first</i> and <i>last</i>. This takes precedences over include ranges.  </dd> 
<dt><b>auto</b></dt> 
<dd><b>pasta</b> only. Only forward ports in the specified set if the target ports are bound in the namespace. The list of ports is periodically derived (every second) from listening sockets reported by <i>/proc/net/tcp</i> and <i>/proc/net/tcp6</i>, see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</dd>
</dl> <p>Specifying excluded ranges only implies that all other non-ephemeral ports are forwarded. Specifying no ranges at all implies forwarding all non-ephemeral ports permitted by current capabilities. In this case, no failures are reported for unavailable ports, unless no ports could be forwarded at all.</p>
<p>Examples:</p> <dl> 
<dt>-t all</dt> 
<dd>Forward all unbound, non-ephemeral ports as permitted by current capabilities to the corresponding port on the guest or namespace</dd> 
<dt>-t ::1/all</dt> 
<dd>For the local address ::1, forward all unbound, non-ephemeral ports as permitted by current capabilities</dd> 
<dt>-t 22</dt> 
<dd>Forward local port 22 to port 22 on the guest or namespace</dd> 
<dt>-t 22:23</dt> 
<dd>Forward local port 22 to port 23 on the guest or namespace</dd> 
<dt>-t 22,25</dt> 
<dd>Forward local ports 22 and 25 to ports 22 and 25 on the guest or namespace</dd> 
<dt>-t 22-80</dt> 
<dd>Forward local ports between 22 and 80 to corresponding ports on the guest or namespace</dd> 
<dt>-t 22-80:32-90</dt> 
<dd>Forward local ports between 22 and 80 to ports between 32 and 90 on the guest or namespace</dd> 
<dt>-t 192.0.2.1/22</dt> 
<dd>Forward local port 22, bound to 192.0.2.1, to port 22 on the guest or namespace</dd> 
<dt>-t 192.0.2.1%eth0/22</dt> 
<dd>Forward local port 22, bound to 192.0.2.1 and interface eth0, to port 22</dd> 
<dt>-t %eth0/22</dt> 
<dd>Forward local port 22, bound to any address on interface eth0, to port 22</dd> 
<dt>-t 2000-5000,~3000-3010</dt> 
<dd>Forward local ports between 2000 and 5000, except for those between 3000 and 3010</dd> 
<dt>-t 192.0.2.1/20-30,~25</dt> 
<dd>For the local address 192.0.2.1, forward ports between 20 and 24 and between 26 and 30</dd> 
<dt>-t ~20000-20010</dt> 
<dd>Forward all ports to the guest, except for the range from 20000 to 20010</dd> 
<dt>-t auto</dt> 
<dd>Automatically forward any ports which are bound in the namespace</dd> 
<dt>-t ::1/auto</dt> 
<dd>Automatically forward any ports which are bound in the namespace, listening only on local address ::1</dd> 
<dt>-t 8000-8010,auto</dt> 
<dd>Forward ports in the range 8000-8010 if and only if they are bound in the namespace</dd>
</dl> 
<dl> 
<dt><b>-u</b>, <b>--udp-ports</b> <b><i>spec</i></b></dt> 
<dd>Configure UDP port forwarding to guest. <i>spec</i> is as described for TCP above.  </dd> 
<dt><b>-T</b>, <b>--tcp-ns</b> <b><i>spec</i></b></dt> 
<dd>Configure TCP port forwarding from target namespace to init namespace. <i>spec</i> is as described above.  </dd> 
<dt><b>-U</b>, <b>--udp-ns</b> <b><i>spec</i></b></dt> 
<dd>Configure UDP port forwarding from target namespace to init namespace. <i>spec</i> is as described above.  </dd> 
<dt><b>--version</b></dt> 
<dd>Show version and exit.  </dd>
</dl> <h2>NOTES</h2> <h3>Adding, deleting, clearing rules</h3>
<p>The options <b>--add</b>, <b>--delete</b>, and <b>--clear</b> are handled as sequential commands to manipulate the current forwarding tables. If none of them is given, forwarding specifiers for a given table are intended as replacement of the corresponding table. That is:</p>

<pre>	pesto -t 1024 -U 1025</pre>
<p>will <b>replace</b> the current TCP inbound port forwarding table with a single rule, forwarding port 1024, and will similarly replace the UDP outbound forwarding table with a single forwarding rule for port 1025. This usage is a short-hand form for:</p>

<pre>	pesto -C HOST -t 1024 -C SPLICE -U 1025</pre>
<p>The options <b>--add</b> and <b>--delete</b> are used to <b>add new specific</b> <b>rules or delete existing ones</b>, instead of replacing tables. For example:</p>

<pre>	pesto -A -t 2000 -D -t 3000 -U 5000</pre>
<p>will add a forwarding rule for inbound TCP port 2000, and delete inbound TCP port 3000 as well as outbound UDP port 5000 from the existing set of rules.</p>
<p>All these options are interpreted as sequential commands and can be arbitrarily combined. For example:</p>

<pre>	pesto -A -t 2000 -C HOST -A -T 3000 -t 2001 -D -u 5000</pre>
<p>will, in order:</p>

<p>- add inbound TCP port 2000 - clear inbound ports, reverting the addition above - add outbound TCP port 3000 - add inbound TCP port 2001 - delete inbound UDP port 5000</p>
 <h2>AUTHORS</h2>
<p>Stefano Brivio &lt;sbrivio@redhat.com&gt;, David Gibson &lt;david@gibson.dropbear.id.au&gt;.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report issues on the bug tracker at https://bugs.passt.top/, or send a message to the passt-user@passt.top mailing list, see https://lists.passt.top/.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p>
<p><b>pesto</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b>passt</b>(1), <b>pasta</b>(1), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</p>
