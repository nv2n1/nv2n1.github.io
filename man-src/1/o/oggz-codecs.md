---

title: "oggz-codecs(1)"
name: "oggz-codecs"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-codecs/"
description: "oggz-codecs – List codecs in one or more Ogg files and their bitstreams."
---

<p>oggz-codecs – List codecs in one or more Ogg files and their bitstreams.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-codecs [-a | --all ] [-m | --mime ] [-1 | --one-per-line] filename ...</p><p>oggz-codecs [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-codecs</b> displays a list of codecs found in one or more Ogg files and their bitstreams. The default comma-separated output is designed for use in an HTML5 &lt;video&gt; codecs attribute.</p>
 <h2>Options</h2>
<p><b>oggz-codecs</b> accepts the following options:</p>
 <h3>Display options</h3>
<dl> 
<dt>-a, --all</dt> 
<dd>Display codec names multiple times if present in multiple tracks.</dd> 
<dt>-m, --mime</dt> 
<dd>Display MIME types rather than codec names.</dd> 
<dt>-1, --one-per-line</dt> 
<dd>Display one entry per line.</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Conrad Parker May 15, 2008;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Annodex Association</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-info</b><b>(1)</b> <b>hogg</b><b>(1)</b></p>
