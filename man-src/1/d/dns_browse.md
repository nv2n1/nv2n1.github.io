---
title: "dns_browse(1)"
name: "dns_browse"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dns_browse/"
description: "dns_browse – GUI front-end to dns_tree"
---

<p>dns_browse – GUI front-end to dns_tree</p> <h2>SYNOPSIS</h2>
<pre><code>dns_browse [-w] [-t TYPE] DNS_domain</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dns_browse</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>dns_browse</b> is a program that works as a GUI front-end to <b>dns_tree</b>. It allows point-and-click DNS browsing and makes it easy to expand/compress hierarchies in one or more DNS zones.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-t </b><i>TYPE</i><i></i></dt> 
<dd>Show only records of <i>TYPE</i>. This argument can be repeated to indicate multiple types. Use the &quot;all&quot; type to print all the known types.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-w</b></dt> 
<dd>Match only web hosts. Only those hosts which have 'www' in their name will be shown.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dig (1), dns_tree (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Javier Fernandez-Sanguino jfs@debian.org for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
