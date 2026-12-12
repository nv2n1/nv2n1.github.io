---

title: "oggz-codecs(1)"
name: "oggz-codecs"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-codecs/"
description: "oggz-codecs — List codecs in one or more Ogg files and their bitstreams."
---

<p> oggz-codecs &#8212; List codecs in one or more Ogg files and their bitstreams.<br/>
&nbsp;</p>
<h2>SYNOPSIS</h2>
<p> <code>oggz-codecs</code> [-a | --all ] [-m | --mime ] [-1 | --one-per-line] filename &#8230; </p>
<p> <code>oggz-codecs</code> [-h | --help ] [-v | --version ]</p>
<h2>Description</h2>
<p> <code>oggz-codecs</code> displays a list of codecs found in one or more Ogg files and their bitstreams. The default comma-separated output is designed for use in an HTML5 &lt;video&gt; codecs attribute.<br/>
&nbsp;</p>
<h2>Options</h2>
<p> <code>oggz-codecs</code> accepts the following options:<br/>
&nbsp;</p>
<h3>Display options</h3>
<dl>
<dt>-a, --all</dt>
<dd> Display codec names multiple times if present in multiple tracks.</dd>
<dt>-m, --mime</dt>
<dd> Display MIME types rather than codec names.</dd>
<dt>-1, --one-per-line</dt>
<dd> Display one entry per line.</dd></dl>
<h3>Miscellaneous options</h3>
<dl>
<dt>-h, --help</dt>
<dd> Display usage information and exit.</dd>
<dt>-v, --version</dt>
<dd> Output version information and exit.</dd></dl>
<h2>AUTHOR</h2>
<p> Conrad Parker May 15, 2008;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2009 Annodex Association<br/>
&nbsp;</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-oggz-info/">oggz-info</a></code><code>(1)</code> <code>hogg</code><code>(1)</code> </p>
