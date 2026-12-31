---

title: "nfreplay(1)"
name: "nfreplay"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfreplay/"
description: "nfreplay – replay binary flow files as netflow version v5 or v9 to a remote host"
---

<p><code>nfreplay</code> – replay binary flow files as netflow version v5 or v9 to a remote host</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfreplay</code></td> <td><code>-r</code> <var>flowfile</var> <code>-H</code> <var>remotehost</var> <code>-p</code> <var>port</var> [<code>-S</code> <var>Sourceaddr</var>] [<code>-j</code> <var>mcastgroup</var>] [<code>-4</code>] [<code>-6</code>] [<code>-v</code> <var>version</var>] [<code>-d</code> <var>usec</var>] [<code>-b</code> <var>buffsize</var>] [<code>-z</code> <var>num</var>] [<code>-c</code> <var>num</var>] [<code>-v</code>] [<code>-H</code>] [<var>filter</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfreplay</code> reads binary flow files stored by any nfdump collector and sents the flow records to a remote host or a multicast group.</p>
<p><code>nfreplay</code> sends the data as netflow v5 or v9 to the remote location.</p>
<p><code>nfreplay</code> accepts a filter to limit the flows to be sent. The filter syntax is equivalent to nfdump.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-r</code> <var>flowfile</var></dt> 
<dd>Read input data from <var>flowfile.</var></dd> 
<dt><code>-H</code> <var>remotehost</var></dt> 
<dd>Send all flows to this remote host. Accepts a symbolic name or a IPv4/IPv6 IP address.</dd> 
<dt><code>-j</code> <var>mcastgroup</var></dt> 
<dd>Join this multicast group and send all flows to this group host. Accepts a symbolic name or multicast IPv4/IPv6 IP address.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Send all flows to this port on the remote side. Default is 9995.</dd> 
<dt><code>-S</code> <var>Sourceaddr</var></dt> 
<dd>Use the specified source IP address to send the flows</dd> 
<dt><code>-4</code></dt> 
<dd>Forces <code>nfreplay</code> to send flows to a IPv4 address only. Can be used if the remote host has an IPv4 and IPv6 address record.</dd> 
<dt><code>-6</code></dt> 
<dd>Forces <code>nfreplay</code> to send flows to a IPv6 address only. Can be used if the remote host has an IPv4 and IPv6 address record.</dd> 
<dt><code>-v</code> <var>version</var></dt> 
<dd>Send flows as netflow version <var>version</var>. Version V5 and v9 are supported. In v5 mode, all additional elements to a stadard v5 record are skipped and 64bit counters are truncated to 32bit. The default is v9.</dd> 
<dt><code>-u</code> <var>usec</var></dt> 
<dd>Delay each record by <var>usec</var> mirco seconds, to avoid overrun on the remote host. Default is 10usec.</dd> 
<dt><code>-B</code> <var>buffsize</var></dt> 
<dd>Set send buffer to <var>buffsize</var> size in bytes. Useful to buffer larger data transfers.</dd> 
<dt><code>-z</code> <var>num</var></dt> 
<dd>Flows are sent with their &quot;real distribution&quot; acrross time (with a speed coefficient) <ul> <li><code>-z</code> 1 : 5 minutes of records will be sent in 5 minutes. <code>-</code> z 20 : 5 minutes of record will be sent in 5/20 = 0.25 minutes.</li> </ul> </dd> 
<dt><code>-c</code> <var>num</var></dt> 
<dd>Limit number of records to send to the first <var>num</var> flows.</dd> 
<dt><code>-V</code></dt> 
<dd>Print <code>nfreplay</code> version and exit.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help text on stdout with all options and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>nfreplay</code> returns</p>
<ul> <li>255 Initialization failed.</li> <li>254 Error in filter syntax.</li> <li>250 Internal error.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nfdump/">nfdump</a>(1) <a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1)</p>
