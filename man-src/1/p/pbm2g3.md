---

title: "pbm2g3(1)"
name: "pbm2g3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbm2g3/"
description: "pbm2g3 – convert portable bitmaps (PBM) into G3 fax files"
---

<p>pbm2g3 – convert portable bitmaps (PBM) into G3 fax files</p> <h2>SYNOPSIS</h2>
<pre><code>pbm2g3 [-r] [-w&lt;pagewidth&gt;] [-h&lt;blanklines&gt;] [-d] [-a] [pbmfile]</code></pre><h2>DESCRIPTION</h2>
<p>Reads a portable bitmap as input, converting it into a G3 fax file on stdout. That file is suitable for faxing it with <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8) or queueing it for faxing with <a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) (provided that it gets a ``.g3'' suffix).</p>
<p><a href="/docs/linux/man/1-faxspool/">faxspool</a>(1) uses <a href="/docs/linux/man/1-pbm2g3/">pbm2g3</a>(1) internally to convert various bitmap formats into fax g3 format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>byte-aligns the end-of-line codes, inserting padding bits as necessary.</dd> 
<dt><b>-w &lt;page width&gt;</b></dt> 
<dd>sets the width of the resulting G3 page. Default is 1728. If you want to be able to fax it with sendfax, don't use anything else. For other fax programs, 2048, 2432, 864 and 1216 may be useful. For other purposes, use what you like. <p>If you set it to 0, the width of the pbm file will be used.</p> </dd> 
<dt><b>-h &lt;blank lines&gt;</b></dt> 
<dd>specifies the number of blank lines <i>pbm2g3</i> should prepend to each page. Default is 0. <p>To produce identical output as pbmplus' pbm2g3 program (with my patch!) does, use ``-h 4''.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>reverse the bit order in the bytes.</dd> 
<dt><b>-d</b></dt> 
<dd>will one day make pbm2g3 prepend a digifax header to the page.  </dd>
</dl> <h2>REFERENCES</h2>
<p>The standard for Group 3 fax is defined in CCITT Recommendation T.4.</p> <h2>BUGS</h2>
<p>The -d option isn't implemented yet.</p>
<p>If a raw pbm file is converted, and the width of the g3 file is smaller than the width of the pbm file, the former is rounded up to the next multiple of 8.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-g32pbm/">g32pbm</a>(1), <a href="/docs/linux/man/5-pbm/">pbm</a>(5), <a href="/docs/linux/man/8-sendfax/">sendfax</a>(8)</p> <h2>AUTHOR</h2>
<p><i>pbm2g3</i> is Copyright (C) 1993 by Gert Doering, &lt;gert@greenie.muc.de&gt;. It is similar to the <i>pbmtog3</i> program in Jef Poskanzers <i>pbmplus</i> package, but it's a complete re-write. No code is copied.</p>
