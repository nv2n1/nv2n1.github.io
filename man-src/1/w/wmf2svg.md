---

title: "wmf2svg(1)"
name: "wmf2svg"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2svg/"
description: "wmf2svg – Convert metafile image to W3C's scalable vector graphic (SVG) format"
---

<p>wmf2svg – Convert metafile image to W3C's scalable vector graphic (SVG) format</p>

 <h2>SYNOPSIS</h2>
<p>wmf2svg [OPTION] ... [-o &lt;file.swg&gt;] &lt;file.wmf&gt;</p><p>wmf2svg [OPTION] ... --auto &lt;file1.wmf&gt; [&lt;file2.wmf&gt; ...]</p><h2>DESCRIPTION</h2>
<p>Convert metafile image to W3C's scalable vector graphic (SVG) format.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-z</b></dt> 
<dd>compressed output (.svgz)  </dd> 
<dt><b>--inline</b></dt> 
<dd>include images in the svg code  </dd> 
<dt><b>--desc</b>=&lt;<i>str</i>&gt;</dt> 
<dd>description tag  </dd> 
<dt><b>--maxwidth</b>=&lt;<i>w</i>&gt;</dt> 
<dd>where &lt;<i>w</i>&gt; is maximum width image may have.  </dd> 
<dt><b>--maxheight</b>=&lt;<i>h</i>&gt;</dt> 
<dd>where &lt;<i>h</i>&gt; is maximum height image may have.  </dd> 
<dt><b>--maxpect</b></dt> 
<dd>scale image to maximum size keeping aspect.  </dd> 
<dt><b>--maxsize</b></dt> 
<dd>scale image to maximum size.  </dd> 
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
<p><b>wmf2svg</b> is originally written by Martin Vermeer and currently maintained by <a href="mailto:caolanm@redhat.com">Caolán McNamara</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
