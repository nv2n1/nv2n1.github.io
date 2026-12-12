---

title: "wmf2svg(1)"
name: "wmf2svg"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmf2svg/"
description: "wmf2svg – Convert metafile image to W3C's scalable vector graphic (SVG) format"
---

<p> wmf2svg &#8211; Convert metafile image to W3C&#8217;s scalable vector graphic (SVG) format </p>
<h2>SYNOPSIS</h2>
<p> <code>wmf2svg</code> [<i>OPTION</i>] &#8230; [<code>-o</code><i> &lt;file.swg</i>&gt;] &lt;<i>file.wmf</i>&gt; </p>
<p> <code>wmf2svg</code> [<i>OPTION</i>] &#8230; <code>--auto</code><i> &lt;file1.wmf</i>&gt; [&lt;<i>file2.wmf</i>&gt; &#8230;] </p>
<h2>DESCRIPTION</h2>
<p> Convert metafile image to W3C&#8217;s scalable vector graphic (SVG) format. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-z</code></dt>
<dd> compressed output (.svgz) </dd>
<dt><code>--inline</code></dt>
<dd> include images in the svg code </dd>
<dt><code>--desc</code>=&lt;<i>str</i>&gt;</dt>
<dd> description tag </dd>
<dt><code>--maxwidth</code>=&lt;<i>w</i>&gt;</dt>
<dd> where &lt;<i>w</i>&gt; is maximum width image may have. </dd>
<dt><code>--maxheight</code>=&lt;<i>h</i>&gt;</dt>
<dd> where &lt;<i>h</i>&gt; is maximum height image may have. </dd>
<dt><code>--maxpect</code></dt>
<dd> scale image to maximum size keeping aspect. </dd>
<dt><code>--maxsize</code></dt>
<dd> scale image to maximum size. </dd>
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
<p> <code>wmf2svg</code> is originally written by Martin Vermeer and currently maintained by Caolán McNamara </p>
<p> This manual page was written by Yangfl for the Debian Project (and may be used by others). </p>
