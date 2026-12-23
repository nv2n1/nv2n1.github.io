---

title: "genhash(1)"
name: "genhash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genhash/"
description: "genhash – md5 hash generation tool for remote web pages"
---

<p>genhash – md5 hash generation tool for remote web pages</p> <h2>SYNOPSIS</h2>
<pre><code>keepalived --genhash [options] [-s server-address] [-p port]
    [-u url]</code></pre><h2>DESCRIPTION</h2>
<p><b>genhash</b> is a tool used for generating md5sum hashes of remote web pages. <b>genhash</b> can use HTTP or HTTPS to connect to the web page. The output by this utility includes the HTTP header, page data, and the md5sum of the data. This md5sum can then be used within the <b><a href="/docs/linux/man/8-keepalived/">keepalived</a>(8)</b> program, for monitoring HTTP and HTTPS services.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--use-ssl, -S</b></dt> 
<dd>Use SSL to connect to the server.</dd> 
<dt><b>--server &lt;host&gt;, -s</b></dt> 
<dd>Specify the ip address to connect to.</dd> 
<dt><b>--port &lt;port&gt;, -p</b></dt> 
<dd>Specify the port to connect to.</dd> 
<dt><b>--url &lt;url&gt;, -u</b></dt> 
<dd>Specify the path to the file you want to generate the hash of.</dd> 
<dt><b>--use-virtualhost &lt;host&gt;, -V</b></dt> 
<dd>Specify the virtual host to send along with the HTTP headers.</dd> 
<dt><b>--protocol &lt;protocol_version&gt;, -P</b></dt> 
<dd>Specify the HTTP protocol version to use. protocol_version can be 1.0, 1.1 or 1.0c. 1.0c means protocol version 1.0 but with a &quot;Connection: close&quot; line; this is included in version 1.1 by default.</dd> 
<dt><b>--timeout &lt;timeout&gt;, -t</b></dt> 
<dd>Specify the connection timeout in seconds.</dd> 
<dt><b>--fwmark &lt;mark&gt;, -m</b></dt> 
<dd>Set the specified firewall mark on the socket</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Be verbose with the output.</dd> 
<dt><b>--help, -h</b></dt> 
<dd>Display the program help screen and exit.</dd> 
 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-keepalived/">keepalived</a></b>(8), <b>keepalived.conf</b>(5)</p> <h2>AUTHOR</h2>
<p><b>genhash</b> was written by Alexandre Cassen &lt;acassen@linux-vs.org&gt;.</p>
<p>This man page was contributed by Andres Salomon &lt;dilinger@voxel.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>
