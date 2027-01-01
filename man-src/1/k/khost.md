---

title: "khost(1)"
name: "khost"
section: "1"
letter: "k"
url: "/docs/linux/man/1-khost/"
description: "khost – Simple DNS lookup utility"
---

<p>khost – Simple DNS lookup utility</p> <h2>SYNOPSIS</h2>
<pre><code>khost [options] name [server]</code></pre><h2>DESCRIPTION</h2>
<p>This utility sends a DNS query for the <i>name</i> to the <i>server</i> and prints a reply in more user-readable form. For more advanced DNS queries use <i>kdig</i> instead.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>name</i></b></dt> 
<dd>Is a domain name that is to be looked up. If the <i>name</i> is IPv4 or IPv6 address the PTR query type is used.</dd> 
<dt><b><i>server</i></b></dt> 
<dd>Is a name or an address of the nameserver to send a query to. The address can be specified using [address]:port notation. If no server is specified, the servers from <b>/etc/resolv.conf</b> are used.</dd>
</dl><p>If no arguments are provided, <b>khost</b> prints a short help.</p> <h3>Options</h3> <dl> 
<dt><b>-4</b></dt> 
<dd>Use the IPv4 protocol only.</dd> 
<dt><b>-6</b></dt> 
<dd>Use the IPv6 protocol only.</dd> 
<dt><b>-a</b></dt> 
<dd>Send ANY query with verbose mode.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-r</b></dt> 
<dd>Disable recursion.</dd> 
<dt><b>-T</b></dt> 
<dd>Use the TCP protocol.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait forever for the reply.</dd> 
<dt><b>-c</b> <i>class</i></dt> 
<dd>Set the query class (e.g. CH, CLASS4). The default class is IN.</dd> 
<dt><b>-t</b> <i>type</i></dt> 
<dd>Set the query type (e.g. NS, IXFR=12345, TYPE65535). The default is to send 3 queries (A, AAAA and MX).</dd> 
<dt><b>-R</b> <i>retries</i></dt> 
<dd>The number (&gt;=0) of UDP retries to query a nameserver. The default is 1.</dd> 
<dt><b>-W</b> <i>wait</i></dt> 
<dd>The time to wait for a reply in seconds. This timeout applies to each query try. The default is 2 seconds.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>Get the A, AAAA and MX records for example.com:</dd>
</dl> 
<pre>$ khost example.com
</pre>
<dl> 
<dt>2.</dt> 
<dd>Get the reverse record for address 192.0.2.1:</dd>
</dl> 
<pre>$ khost 192.0.2.1
</pre>
<dl> 
<dt>3.</dt> 
<dd>Perform a verbose zone transfer for zone example.com:</dd>
</dl> 
<pre>$ khost -t AXFR -v example.com
</pre>
<h2>FILES</h2>
<p><b>/etc/resolv.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kdig/">kdig</a>(1)</b>, <b><a href="/docs/linux/man/1-knsupdate/">knsupdate</a>(1)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
