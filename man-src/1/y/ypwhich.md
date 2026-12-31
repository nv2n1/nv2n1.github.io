---

title: "ypwhich(1)"
name: "ypwhich"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ypwhich/"
description: "ypwhich – return name of NIS server or map master"
---

<p>ypwhich – return name of NIS server or map master</p> <h2>SYNOPSIS</h2>
<pre><code>ypwhich [ -d domain ] [ -Vn ] [ hostname ]
ypwhich [ -d domain ] [ -t ] -m [ mname ]
ypwhich -x</code></pre><h2>DESCRIPTION</h2>
<p><b>ypwhich</b> returns the name of the NIS server that supplies the NIS services to a NIS client, or which is the master for a map. If invoked without arguments, it gives the NIS server for the local machine. If <i>hostname</i> is specified, that machine is queried to find out which NIS master it is using.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify a domain other than the default domain.</dd> 
<dt><b>-t</b></dt> 
<dd>This option inhibits map nickname translation.</dd> 
<dt><b>-m</b><i> mname</i></dt> 
<dd>Find the master NIS server for a map. No <i>hostname</i> can be specified with the <b>-m</b> option. <i>mname</i> can be a mapname or nickname for a map. If <i>mname</i> is omitted, <b>ypwhich</b> will produce a list of available maps.</dd> 
<dt><b>-x</b></dt> 
<dd>Display the map nickname translation table.</dd> 
<dt><b>-Vn</b></dt> 
<dd>Version of <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), V3 is default. Use V2 for NIS clients not supporting IPv6.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/yp/nicknames</b></dt> 
<dd>map nickname translation table.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/5-nicknames/">nicknames</a></b>(5), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-yppoll/">yppoll</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>ypwhich</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
