---

title: "sff2g3(1)"
name: "sff2g3"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sff2g3/"
description: "sff2g3 – convert CAPI SFF fax files into G3 fax files"
---

<p>sff2g3 – convert CAPI SFF fax files into G3 fax files</p> <h2>SYNOPSIS</h2>
<pre><code>sff2g3 [-r] [-d] [-v] input.SFF output.%03d.g3</code></pre><h2>DESCRIPTION</h2>
<p>Reads a Common ISDN API (CAPI) structured file format (SFF) input file, and converts every fax page contained in it to a raw G3 fax file.</p>
<p>The input SFF files typically come from fax reception programs using CAPI on active ISDN cards (isdn4linux, AVM or DIVA cards) or similar. The output G3 files are in the ``native'' format that all other G3 utilites in the mgetty+sendfax package use.</p>
<p>If the input file name is ``-'', <b>sff2g3</b> will read from stdin.</p>
<p>The output file name should contain a ``%d'' or ``%03d'' part. It will be replaced with the current page number. If there is no page number field, only the last page in the SFF file will be saved.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>reverse the bit order in the bytes of the output G3 file. The input bit order is fixed.</dd> 
<dt><b>-d</b></dt> 
<dd>will one day make sff2g3 prepend a digifax header to the page.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode - show what's going on. Multiple <b>-v</b> arguments increase debug output level.  </dd>
</dl> <h2>REFERENCES</h2>
<p>The standard for Group 3 fax is defined in CCITT Recommendation T.4. The SFF file format is specified in the CAPI specs (http://www.capi.org).</p> <h2>BUGS</h2>
<p>The -d option isn't implemented yet.</p>
<p>The output file name is not yet robust against format string attacks.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-g32pbm/">g32pbm</a>(1), <a href="/docs/linux/man/5-pbm/">pbm</a>(5)</p> <h2>AUTHOR</h2>
<p><i>sff2g3</i> is Copyright (C) 2004 by Gert Doering, &lt;gert@greenie.muc.de&gt;.</p>
