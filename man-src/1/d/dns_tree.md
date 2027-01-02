---
title: "dns_tree(1)"
name: "dns_tree"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dns_tree/"
description: "dns_tree – command-line frontend to dig"
---

<p>dns_tree – command-line frontend to dig</p> <h2>SYNOPSIS</h2>
<pre><code>dns_tree [-f] [-v] [-d] [-t TYPE] [-m MATCH] DNS_domain</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dns_tree</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>dns_tree</b> is a program that works as a front-end to <b>dig</b>. Given a specific domain <b>dns_tree</b> will make several <b>dig</b> invocations to fetch a zone and it will format the output in in a somewhat sensible hierarchical style (a tree).</p>

<p>Information extracted from the DNS relies on being possible to fetch a zone through a zone transfer. If the DNS servers for the requested domain do not allow file transfers <b>dns_tree</b> will not be able to obtain information from the zone.</p>
<p>All data obtain is cached in ~/.DNS_BROWSE with an approximation of the usual DNS caching rules. Remove all files in that directory to prematurely flush the cache.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-t </b><i>TYPE</i><i></i></dt> 
<dd>Show only records of <i>TYPE</i>. This argument can be repeated to indicate multiple types. Use the &quot;all&quot; type to print all the known types.  </dd> 
<dt><b>-m </b><i>MATCH</i><i></i></dt> 
<dd>Show only records in which the first component matches the PERL regexpt <i>MATCH</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode. All DNS requests are printed in the standard error.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug output. Presents internal information of the program</dd> 
<dt><b>-f</b></dt> 
<dd>Override warnings (force).</dd>
</dl> <h2>SEE ALSO</h2>
<p>dig (1), dns_browse (1), perlrequick (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Javier Fernandez-Sanguino jfs@debian.org for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
