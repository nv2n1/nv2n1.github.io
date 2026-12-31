---

title: "md2html(1)"
name: "md2html"
section: "1"
letter: "m"
url: "/docs/linux/man/1-md2html/"
description: "md2html – convert Markdown to HTML"
---

<p>md2html – convert Markdown to HTML</p> <h2>SYNOPSIS</h2>
<pre><code>md2html [OPTION]... [FILE]</code></pre><h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output=</b><i>OUTFILE</i></dt> 
<dd>Write output to <i>OUTFILE</i> instead of <b><a href="/docs/linux/man/3-stdout/">stdout</a></b>(3)</dd> 
<dt><b>-f</b>, <b>--full-html</b></dt> 
<dd>Generate full HTML document, including header</dd> 
<dt><b>-s</b>, <b>--stat</b></dt> 
<dd>Measure time of input parsing</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl> <h3>Markdown dialect options:</h3>
<dl> 
<dt><b>--commonmark</b></dt> 
<dd>CommonMark (the default)</dd> 
<dt><b>--github</b></dt> 
<dd>Github Flavored Markdown</dd>
</dl>
<p>Note: dialect options are equivalent to some combination of flags below.</p> <h3>Markdown extension options:</h3>
<dl> 
<dt><b>--fcollapse-whitespace</b></dt> 
<dd>Collapse non-trivial whitespace</dd> 
<dt><b>--fverbatim-entities</b></dt> 
<dd>Do not translate entities</dd> 
<dt><b>--fpermissive-atx-headers</b></dt> 
<dd>Allow ATX headers without delimiting space</dd> 
<dt><b>--fpermissive-url-autolinks</b></dt> 
<dd>Allow URL autolinks without &quot;&lt;&quot; and &quot;&gt;&quot; delimiters</dd> 
<dt><b>--fpermissive-www-autolinks</b></dt> 
<dd>Allow WWW autolinks without any scheme (e.g. &quot;www.example.com&quot;)</dd> 
<dt><b>--fpermissive-email-autolinks</b></dt> 
<dd>Allow e-mail autolinks without &quot;&lt;&quot;, &quot;&gt;&quot; and &quot;mailto:&quot;</dd> 
<dt><b>--fpermissive-autolinks</b></dt> 
<dd>Enable all 3 of the above permissive autolinks options</dd> 
<dt><b>--fhard-soft-breaks</b></dt> 
<dd>Force all soft breaks to act as hard breaks</dd> 
<dt><b>--fno-indented-code</b></dt> 
<dd>Disable indented code blocks</dd> 
<dt><b>--fno-html-blocks</b></dt> 
<dd>Disable raw HTML blocks</dd> 
<dt><b>--fno-html-spans</b></dt> 
<dd>Disable raw HTML spans</dd> 
<dt><b>--fno-html</b></dt> 
<dd>Same as <b>--fno-html-blocks --fno-html-spans</b></dd> 
<dt><b>--ftables</b></dt> 
<dd>Enable tables</dd> 
<dt><b>--fstrikethrough</b></dt> 
<dd>Enable strikethrough spans</dd> 
<dt><b>--ftasklists</b></dt> 
<dd>Enable task lists</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://github.com/mity/md4c</p>
