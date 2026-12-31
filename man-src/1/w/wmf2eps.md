---

title: "wmf2eps(1)"
name: "wmf2eps"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2eps/"
description: "wmf2eps – Convert metafile image to postscript"
---

<p>wmf2eps – Convert metafile image to postscript</p>

 <h2>SYNOPSIS</h2>
<p>wmf2eps [OPTION] ... [-o &lt;file.eps&gt;] &lt;file.wmf&gt;</p><p>wmf2eps [OPTION] ... --auto &lt;file1.wmf&gt; [&lt;file2.wmf&gt; ...]</p><h2>DESCRIPTION</h2>
<p>Convert metafile image to postscript.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--eps</b></dt> 
<dd>output as eps (default).  </dd> 
<dt><b>--ps</b></dt> 
<dd>output as ps.  </dd> 
<dt><b>--page</b>=&lt;<i>page</i>&gt;</dt> 
<dd>where &lt;<i>page</i>&gt; is one of A4 (default). [ps-mode only]  </dd> 
<dt><b>--landscape</b></dt> 
<dd>switch to landscape view. [ps-mode only]  </dd> 
<dt><b>--portrait</b></dt> 
<dd>switch to portrait view (default). [ps-mode only]  </dd> 
<dt><b>--bbox</b>=&lt;<i>geom</i>&gt;</dt> 
<dd>geometry setting: <b>--bbox</b>=<i>W</i>x<i>H</i>+<i>X</i>+<i>Y</i> [ps-mode only]  </dd> 
<dt><b>--centre</b></dt> 
<dd>centre image in page. [ps-mode only]  </dd> 
<dt><b>--maxpect</b></dt> 
<dd>scale image to maximum size keeping aspect. [ps-mode only]  </dd> 
<dt><b>--title</b>=&lt;<i>str</i>&gt;</dt> 
<dd>postscript %%Title  </dd> 
<dt><b>--creator</b>=&lt;<i>str</i>&gt;</dt> 
<dd>postscript %%Creator  </dd> 
<dt><b>--date</b>=&lt;<i>str</i>&gt;</dt> 
<dd>postscript %%Date  </dd> 
<dt><b>--for</b>=&lt;<i>str</i>&gt;</dt> 
<dd>postscript %%For  </dd> 
<dt><b>--version</b></dt> 
<dd>display version info and exit.  </dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit.  </dd> 
<dt><b>--wmf-help</b></dt> 
<dd>display wmf-related help and exit.   </dd>
</dl> <h2>Additional wmf-related options</h2>
<dl> 
<dt><b>--wmf-error</b>[=yes|no]</dt> 
<dd>switch for error reports.  </dd> 
<dt><b>--wmf-debug</b>[=yes|no]</dt> 
<dd>switch for debug reports, if any.  </dd> 
<dt><b>--wmf-ignore-nonfatal</b>[=yes|no]</dt> 
<dd>switch to ignore (some) non-fatal errors.  </dd> 
<dt><b>--wmf-diagnostics</b></dt> 
<dd>emit diagnostic information.  </dd> 
<dt><b>--wmf-fontdir</b>=&lt;<i>path</i>&gt;</dt> 
<dd>add &lt;<i>path</i>&gt; to list of font directories.  </dd> 
<dt><b>--wmf-sys-fonts</b></dt> 
<dd>use system fonts, if any found.  </dd> 
<dt><b>--wmf-sys-fontmap</b>=&lt;<i>file</i>&gt;</dt> 
<dd>use system xml-fontmap file &lt;<i>file</i>&gt;.  </dd> 
<dt><b>--wmf-xtra-fonts</b></dt> 
<dd>use non-system fonts, if any found.  </dd> 
<dt><b>--wmf-xtra-fontmap</b>=&lt;<i>file</i>&gt;</dt> 
<dd>use non-system xml-fontmap file &lt;<i>file</i>&gt;.  </dd> 
<dt><b>--wmf-gs-fontmap</b>=&lt;<i>file</i>&gt;</dt> 
<dd>use ghostscript file &lt;<i>file</i>&gt;.  </dd> 
<dt><b>--wmf-write</b>=&lt;<i>file</i>&gt;</dt> 
<dd>write metafile to &lt;<i>file</i>&gt;.   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>wmf2eps</b> is originally written by Martin Vermeer and currently maintained by <a href="mailto:caolanm@redhat.com">Caolán McNamara</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
