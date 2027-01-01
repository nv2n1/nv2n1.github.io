---
title: "web2disk(1)"
name: "web2disk"
section: "1"
letter: "w"
url: "/docs/linux/man/1-web2disk/"
description: "web2disk – web2disk"
---

<p>web2disk – web2disk</p> 
<pre>web2disk URL
</pre>
<p>Where URL is for example: &lt;https://google.com&gt;</p>
<p>Whenever you pass arguments to <b>web2disk</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--base-dir, -d</b></dt> 
<dd>Base folder into which URL is saved. Default is .</dd>
</dl><dl> 
<dt><b>--delay</b></dt> 
<dd>Minimum interval in seconds between consecutive fetches. Default is 0 s</dd>
</dl><dl> 
<dt><b>--dont-download-stylesheets</b></dt> 
<dd>Do not download CSS stylesheets.</dd>
</dl><dl> 
<dt><b>--encoding</b></dt> 
<dd>The character encoding for the websites you are trying to download. The default is to try and guess the encoding.</dd>
</dl><dl> 
<dt><b>--filter-regexp</b></dt> 
<dd>Any link that matches this regular expression will be ignored. This option can be specified multiple times, in which case as long as any regexp matches a link, it will be ignored. By default, no links are ignored. If both filter regexp and match regexp are specified, then filter regexp is applied first.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--match-regexp</b></dt> 
<dd>Only links that match this regular expression will be followed. This option can be specified multiple times, in which case as long as a link matches any one regexp, it will be followed. By default all links are followed.</dd>
</dl><dl> 
<dt><b>--max-files, -n</b></dt> 
<dd>The maximum number of files to download. This only applies to files from &lt;a href&gt; tags. Default is 9223372036854775807</dd>
</dl><dl> 
<dt><b>--max-recursions, -r</b></dt> 
<dd>Maximum number of levels to recurse i.e. depth of links to follow. Default 1</dd>
</dl><dl> 
<dt><b>--timeout, -t</b></dt> 
<dd>Timeout in seconds to wait for a response from the server. Default: 10.0 s</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Show detailed output information. Useful for debugging</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
