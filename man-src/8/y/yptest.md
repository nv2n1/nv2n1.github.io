---
title: "yptest(8)"
name: "yptest"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yptest/"
description: "yptest – test NIS configuration"
---

<p>yptest – test NIS configuration</p> <h2>SYNOPSIS</h2>
<pre><code>yptest [-q] [-d domain] [-h host] [-m map] [-u user]</code></pre><h2>DESCRIPTION</h2>
<p><b>yptest</b> calls various NIS functions to check if the NIS configuration is correct and works as expected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Be quiet, don't print messages</dd> 
<dt><b>-d</b><i> domainname</i></dt> 
<dd>Specify a domain other than the default domain as returned by <b>domainname</b>(8). This option is not supported by all tests.</dd> 
<dt><b>-h</b><i> hostname</i></dt> 
<dd>Query ypserv on <i>hostname</i> instead of the currently used one. This option is not supported by all tests.</dd> 
<dt><b>-m</b><i> map</i></dt> 
<dd>Use the map <i>map</i> for the tests instead of <i>passwd.byname.</i> This option should be used if the default map does not exist.</dd> 
<dt><b>-u</b><i> user</i></dt> 
<dd>Use the account <i>user</i> instead of <i>nobody.</i> This option should be used if the <i>nobody</i> account does not exist in the map used for testing (<i>passwd.byname</i> or the one given with the <b>-m</b> option).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b>ypcat</b>(8), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-yppoll/">yppoll</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>yptest</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
