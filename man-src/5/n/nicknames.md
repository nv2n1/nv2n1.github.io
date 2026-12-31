---
title: "nicknames(5)"
name: "nicknames"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nicknames/"
description: "/var/yp/nicknames – nickname translation table for NIS maps"
---

<p>/var/yp/nicknames – nickname translation table for NIS maps</p> <h2>DESCRIPTION</h2>
<p><b>nicknames</b> contains a list of aliases and the corresponding NIS maps. There is one entry per line. The default <b>nicknames</b> table looks like:</p> <dl> 
<dt><b>passwd</b></dt> 
<dd><b>passwd.byname</b></dd> 
<dt><b>group</b></dt> 
<dd><b>group.byname</b></dd> 
<dt><b>networks</b></dt> 
<dd><b>networks.byaddr</b></dd> 
<dt><b>hosts</b></dt> 
<dd><b>hosts.byname</b></dd> 
<dt><b>protocols</b></dt> 
<dd><b>protocols.bynumber</b></dd> 
<dt><b>services</b></dt> 
<dd><b>services.byname</b></dd> 
<dt><b>aliases</b></dt> 
<dd><b>mail.aliases</b></dd> 
<dt><b>ethers</b></dt> 
<dd><b>ethers.byname</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ypcat/">ypcat</a></b>(1), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The <b>yp-tools</b> package was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
