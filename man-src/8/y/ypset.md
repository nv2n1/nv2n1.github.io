---
title: "ypset(8)"
name: "ypset"
section: "8"
letter: "y"
url: "/docs/linux/man/8-ypset/"
description: "ypset – bind ypbind to a particular NIS server"
---

<p>ypset – bind ypbind to a particular NIS server</p> <h2>SYNOPSIS</h2>
<pre><code>ypset [ -d domain ] [ -h hostname ] server</code></pre><h2>DESCRIPTION</h2>
<p>In order to run <b>ypset</b>, <b>ypbind</b> must be initiated with the <b>-ypset</b> or <b>-ypsetme</b> options. See <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8). <b>ypset</b> tells <b>ypbind</b> to get NIS services for the specified <i>domain</i> from the <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8) process running on <i>server.</i></p>
<p>In cases where several hosts on the local net are supplying NIS services, it is possible for <b>ypbind</b> to rebind to another host even while you attempt to find out if the <b>ypset</b> operation succeeded. For example, you can type:</p>
<dl> 
<dt><b>example% ypset host1</b></dt> 
 
<dt><b>example% ypwhich</b></dt> 
 
<dt><b>host2</b></dt> 

</dl>
<p>which can be confusing. This is a function of the NIS subsystem's attempt to know always a running NIS server, and occurs when host1 does not respond to ypbind because it is not running ypserv (or is overloaded), and host2, running ypserv, gets the binding.</p>
<p><i>Server</i> indicates the NIS server to bind to, and must be specified as a name or an IP address. This will work only if the node has a current valid binding for the domain in question, and <b>ypbind</b> has been set to allow use of <b>ypset</b>. In most cases, <i>server</i> should be specified as an IP address.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify a domain other than the default domain as returned by <b>domainname</b>(8).</dd> 
<dt><b>-h</b><i> hostname</i></dt> 
<dd>Set the NIS binding on host <i>hostname</i> <br/> instead of the local machine.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b>ypcat</b>(8), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-yppoll/">yppoll</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>ypset</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
