---

title: "wmf2fig(1)"
name: "wmf2fig"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2fig/"
description: "wmf2fig – Convert metafile image to XFig format"
---

<p>wmf2fig – Convert metafile image to XFig format</p>

 <h2>SYNOPSIS</h2>
<p>wmf2fig [OPTION] ... [-o &lt;file.eps&gt;] &lt;file.wmf&gt;</p><p>wmf2fig [OPTION] ... --auto &lt;file1.wmf&gt; [&lt;file2.wmf&gt; ...]</p><h2>DESCRIPTION</h2>
<p>Convert metafile image to XFig format.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--figunit</b>=&lt;<i>int</i>&gt;</dt> 
<dd>the FIG unit as fraction of inch, default: 1200  </dd> 
<dt><b>--page</b>=&lt;<i>page</i>&gt;</dt> 
<dd>where &lt;<i>page</i>&gt; is one of (default A4): <p>A[01234] B5 Letter Legal Ledger Tabloid.</p>  </dd> 
<dt><b>--landscape</b></dt> 
<dd>switch to landscape view.  </dd> 
<dt><b>--portrait</b></dt> 
<dd>switch to portrait view (default).  </dd> 
<dt><b>--maxpect</b></dt> 
<dd>scale image: fit to page (1 inch margins)  </dd> 
<dt><b>--no-margins</b></dt> 
<dd>ignore margins when scaling  </dd> 
<dt><b>--flat</b></dt> 
<dd>render at one depth value  </dd> 
<dt><b>--image</b>=&lt;<i>fmt</i>&gt;</dt> 
<dd>where &lt;<i>fmt</i>&gt; is one of (default eps): eps,png,jpg  </dd> 
<dt><b>--title</b>=&lt;<i>str</i>&gt;</dt> 
<dd>comment # Title  </dd> 
<dt><b>--creator</b>=&lt;<i>str</i>&gt;</dt> 
<dd>comment # Creator  </dd> 
<dt><b>--date</b>=&lt;<i>str</i>&gt;</dt> 
<dd>comment # Date  </dd> 
<dt><b>--for</b>=&lt;<i>str</i>&gt;</dt> 
<dd>comment # For  </dd> 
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
<p><b>wmf2fig</b> is originally written by Martin Vermeer and currently maintained by <a href="mailto:caolanm@redhat.com">Caolán McNamara</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
