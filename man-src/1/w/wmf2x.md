---

title: "wmf2x(1)"
name: "wmf2x"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2x/"
description: "wmf2x – Display metafile image"
---

<p> wmf2x &#8211; Display metafile image </p>
<h2>SYNOPSIS</h2>
<p> <code>wmf2x</code> [<i>OPTION</i>] &#8230; &lt;<i>file.wmf</i>&gt; </p>
<h2>DESCRIPTION</h2>
<p> Display metafile image. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-display</code> &lt;<i>display</i>&gt;</dt>
<dd> where &lt;<i>display</i>&gt; is the display name. </dd>
<dt><code>--width</code>=&lt;<i>w</i>&gt;</dt>
<dd> where &lt;<i>w</i>&gt; is the width of the image. </dd>
<dt><code>--height</code>=&lt;<i>h</i>&gt;</dt>
<dd> where &lt;<i>h</i>&gt; is the height of the image. </dd>
<dt><code>--version</code></dt>
<dd> display version info and exit. </dd>
<dt><code>--help</code></dt>
<dd> display this help and exit. </dd>
<dt><code>--wmf-help</code></dt>
<dd> display wmf-related help and exit. </dd>
</dl>
<h2>Additional wmf-related options</h2>
<dl>
<dt><code>--wmf-error</code>[=yes|no]</dt>
<dd> switch for error reports. </dd>
<dt><code>--wmf-debug</code>[=yes|no]</dt>
<dd> switch for debug reports, if any. </dd>
<dt><code>--wmf-ignore-nonfatal</code>[=yes|no]</dt>
<dd> switch to ignore (some) non-fatal errors. </dd>
<dt><code>--wmf-diagnostics</code></dt>
<dd> emit diagnostic information. </dd>
<dt><code>--wmf-fontdir</code>=&lt;<i>path</i>&gt;</dt>
<dd> add &lt;<i>path</i>&gt; to list of font directories. </dd>
<dt><code>--wmf-sys-fonts</code></dt>
<dd> use system fonts, if any found. </dd>
<dt><code>--wmf-sys-fontmap</code>=&lt;<i>file</i>&gt;</dt>
<dd> use system xml-fontmap file &lt;<i>file</i>&gt;. </dd>
<dt><code>--wmf-xtra-fonts</code></dt>
<dd> use non-system fonts, if any found. </dd>
<dt><code>--wmf-xtra-fontmap</code>=&lt;<i>file</i>&gt;</dt>
<dd> use non-system xml-fontmap file &lt;<i>file</i>&gt;. </dd>
<dt><code>--wmf-gs-fontmap</code>=&lt;<i>file</i>&gt;</dt>
<dd> use ghostscript file &lt;<i>file</i>&gt;. </dd>
<dt><code>--wmf-write</code>=&lt;<i>file</i>&gt;</dt>
<dd> write metafile to &lt;<i>file</i>&gt;. </dd>
</dl>
<h2>AUTHOR</h2>
<p> <code>wmf2x</code> is originally written by Martin Vermeer and currently maintained by Caolán McNamara </p>
<p> This manual page was written by Yangfl for the Debian Project (and may be used by others). </p>
