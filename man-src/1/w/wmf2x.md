---

title: "wmf2x(1)"
name: "wmf2x"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2x/"
description: "wmf2x – Display metafile image"
---

<p>wmf2x – Display metafile image</p>

 <h2>SYNOPSIS</h2>
<pre><code>wmf2x [OPTION] ... &lt;file.wmf&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Display metafile image.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-display</b> &lt;<i>display</i>&gt;</dt> 
<dd>where &lt;<i>display</i>&gt; is the display name.  </dd> 
<dt><b>--width</b>=&lt;<i>w</i>&gt;</dt> 
<dd>where &lt;<i>w</i>&gt; is the width of the image.  </dd> 
<dt><b>--height</b>=&lt;<i>h</i>&gt;</dt> 
<dd>where &lt;<i>h</i>&gt; is the height of the image.  </dd> 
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
<p><b>wmf2x</b> is originally written by Martin Vermeer and currently maintained by <a href="mailto:caolanm@redhat.com">Caolán McNamara</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
