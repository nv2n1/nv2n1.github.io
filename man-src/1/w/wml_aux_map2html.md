---
title: "wml_aux_map2html(1)"
name: "wml_aux_map2html"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_aux_map2html/"
description: "map2html – convert server-side to client-side imagemap"
---

<p>map2html – convert server-side to client-side imagemap</p> <h2>SYNOPSIS</h2>
<pre><code>map2html [-t type] [-d shape] [-n name] [-o outputfile] [-v] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>map2html</i> program reads <i>inputfile</i> and converts its contents from a server-side map to a client-side map.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>type</i></dt> 
<dd>Sets the type of the server-side map. Either &quot;ncsa&quot; (default) or &quot;cern&quot;.</dd> 
<dt><b>-d</b> <i>shape</i></dt> 
<dd>Sets the default area shape. Either &quot;def&quot; (default) or &quot;rect&quot;.</dd> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>Produce a map called <i>name</i>. Default is <i>inputfile</i>.</dd> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to &quot;stdout&quot; if no such option is specified or <i>outputfile</i> is &quot;&quot;-&quot;&quot;.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre>
