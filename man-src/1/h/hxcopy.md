---
title: "hxcopy(1)"
name: "hxcopy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxcopy/"
description: "hxcopy – copy an HTML file and update its relative links"
---

<p>hxcopy – copy an HTML file and update its relative links</p> <h2>SYNOPSIS</h2>
<pre><code>hxcopy [ -i old-URL ] [ -o new-URL ] [ -s ] [ -v ] [ file-or-URL [ file-or-URL ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxcopy</b> command copies its first argument to its second argument, while updating relative links. The input is assumed to be HTML or XHTML and may be slightly reformatted in the process.</p>
<p>If the second argument is omitted, <b>hxcopy</b> writes to standard output. In this case the option <b>-o</b> is required. If the first argument is also omitted, <b>hxcopy</b> reads from standard input. In this case the option <b>-i</b> is required.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-i</b><i> old-URL</i></dt> 
<dd>For the purposes of updating relative links, act as if <i>old-URL</i> is the location from which the input is copied. If this option is omitted, the actual location of the first argument is used for calculating relative links.</dd> 
<dt><b>-o</b><i> new-URL</i></dt> 
<dd>For the purposed of updating relative links, act as if <i>new-URL</i> is the location to which the input is copied. If this option is omitted, the actual location of the second argument is used for calculating relative links.</dd> 
<dt><b>-s</b></dt> 
<dd>Also replace links to self. This effects the treatment of empty URLs, i.e., links to the document itself that do not explicitly name the document. Without <b>-s</b>, implicit links to the document itself (href=&quot;&quot;), to a fragment of the document itself (href=&quot;#foo&quot;) or to a query over the document itself (href=&quot;?query&quot;) are not changed and will thus refer to (a fragment of) the new document. With <b>-s</b>, these links are rewritten to refer to (a fragment of) the old document instead.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number and exit immediately.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>To use a proxy to retrieve remote files, set the environment variables <b>http_proxy</b> and <b>ftp_proxy</b>. E.g., <b>http_proxy=&quot;http://localhost:8080/&quot;</b></p> <h2>BUGS</h2>
<p>Unlike the last argument of <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1), the last argument of <b>hxcopy</b> must be a file, not a directory.</p>
<p>The second argument must be a local file. Writing to a URL is not yet implemented. To work around this, replace <b>hxcopy file.html http://example.org/file.html</b> by <b>hxcopy -o http://example.org/file.html file.html tmp.html</b> and then upload tmp.html to the given URL with some other command, such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1). The first argument, however, may be a URL. <b>hxcopy</b> will download the given file. (Currently only HTTP is supported.)</p> <h2>EXAMPLE</h2>
<p>Assume the HTML file foo.html contains a relative link to &quot;../bar.html&quot;. Here are some examples of commands:</p>
<dl> 
<dt><b>hxcopy foo.html bar/foo.html</b></dt> 
<dd>The file foo.html is copied to ../bar/foo.html and the relative link to &quot;../bar.html&quot; becomes &quot;../../bar.html&quot;.</dd> 
<dt><b>hxcopy foo.html ../foo.html</b></dt> 
<dd>The file foo.html is copied to ../foo.html and the relative link to &quot;../bar.html&quot; is rewritten as &quot;bar.html&quot;.</dd> 
<dt><b>hxcopy -i http://my.org/dir1/foo.html -o http://my.org/foo.html file1.html file2.html</b></dt> 
<dd>The file file1.html is copied to file2.html and the relative link to &quot;../bar.html&quot; is rewritten as &quot;bar.html&quot;. A command like this may be useful to update files that are later uploaded to a server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cp/">cp</a></b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b>hxwls</b>(1)</p>
