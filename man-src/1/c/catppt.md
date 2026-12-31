---

title: "catppt(1)"
name: "catppt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catppt/"
description: "catppt – reads MS-PowerPoint file and puts its content on standard output"
---

<p>catppt – reads MS-PowerPoint file and puts its content on standard output</p> <h2>SYNOPSIS</h2>
<pre><code>catppt [-lV] [-b string ] [-s charset ] [-d charset ] files</code></pre><h2>DESCRIPTION</h2>
<p><b>catppt</b> reads MS-PowerPoint presentations and dumps its content to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>list known charsets and exit successfully</dd> 
<dt><b>-b</b><i>string</i></dt> 
<dd>slides break string. This string (by default - formfeed) would be output at the end of each slide page.  </dd> 
<dt><b>-d</b><i>charset`</i></dt> 
<dd>- specifies destination charset name. Charset file has format described in CHARACTER SETS section of <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1) manual page. By default, current locale charset would be used if langinfo support was enabled at the compile time.  </dd> 
<dt><b>-s</b><i>charset</i></dt> 
<dd>- specifies source charset. Typically, PowerPoint files use UNICODE strings with known charsets, but for some reason you may wish to override it.  </dd> 
<dt><b>-V</b></dt> 
<dd>outputs version number  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-catdoc/">catdoc</a></b>(1), <b><a href="/docs/linux/man/1-xls2csv/">xls2csv</a></b>(1), <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1), <b>utf</b>(4), <b>unicode</b>(4)</p>
 <h2>AUTHOR</h2>
<p>Alex Ott &lt;alexott@gmail.com&gt;</p>
