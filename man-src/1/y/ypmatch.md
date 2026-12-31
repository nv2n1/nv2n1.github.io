---

title: "ypmatch(1)"
name: "ypmatch"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ypmatch/"
description: "ypmatch – print the values of one or more keys from a NIS map"
---

<p>ypmatch – print the values of one or more keys from a NIS map</p> <h2>SYNOPSIS</h2>
<pre><code>ypmatch [ -kt ] [ -d domain ] key ... mapname
ypmatch -x</code></pre><h2>DESCRIPTION</h2>
<p><b>ypmatch</b> prints the values of one or more keys from the NIS database specified by mapname, which may be a map name or a map nickname.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify a domain other than the default domain as returned by <b>domainname</b>(8).</dd> 
<dt><b>-k</b></dt> 
<dd>Display map keys. This option is useful with maps in which the values are null or the key is not part of the value.</dd> 
<dt><b>-t</b></dt> 
<dd>This option inhibits map nickname translation.</dd> 
<dt><b>-x</b></dt> 
<dd>Display the map nickname translation table.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/yp/nicknames</b></dt> 
<dd>map nickname translation table.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/5-nicknames/">nicknames</a></b>(5), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), <b><a href="/docs/linux/man/8-yppoll/">yppoll</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>ypmatch</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
