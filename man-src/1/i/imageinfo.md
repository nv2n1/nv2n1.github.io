---

title: "imageinfo(1)"
name: "imageinfo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imageinfo/"
description: "imageinfo – display selected image information"
---

<p> imageinfo &#8211; display selected image information </p>
<h2>SYNOPSIS</h2>
<p> <code>imageinfo</code> [<code>--help</code>] [<code>--version</code>] [<code>--format</code>] [<code>--fmtdscr</code>] [<code>--size</code>] [<code>--depth</code>] [<code>--geom</code>] [<code>--width</code>] [<code>--height</code>] [<code>--iccname</code>] [<code>--iccfile</code>=file] [<code>--iccmd5</code>] [<code>--md5hash</code>] [<code>--sha256hash</code>] <code>imagefile</code></p>
<h2>DESCRIPTION</h2>
<p> <i>imageinfo</i> computes and displays selected image attributes. It is similar in function to the ImageMagick <i>identify</i> utility, but provides a few additional attributes (such as details of embedded ICC profiles), and allows command line selection of the attributes to be computed, avoiding unnecessary computation and and allowing easier parsing of results when this utility is called from a script.</p>
<h2>OPTIONS</h2>
<p> <i>imageinfo</i> accepts the following options:</p>
<dl>
<dt><code>--help</code></dt>
<dd> Display help message</dd>
<dt><code>--version</code></dt>
<dd> Display imageinfo version</dd>
<dt><code>--format</code></dt>
<dd> Display image format</dd>
<dt><code>--fmtdscr</code></dt>
<dd> Display image format description</dd>
<dt><code>--size</code></dt>
<dd> Display image size</dd>
<dt><code>--depth</code></dt>
<dd> Display bit depth</dd>
<dt><code>--geom</code></dt>
<dd> Display image geometry</dd>
<dt><code>--width</code></dt>
<dd> Display image width</dd>
<dt><code>--height</code></dt>
<dd> Display image height</dd>
<dt><code>--iccname</code></dt>
<dd> Display ICC profile name</dd>
<dt><code>--iccfile=file</code></dt>
<dd> Save ICC profile to file</dd>
<dt><code>--iccmd5</code></dt>
<dd> Display MD5 hash of ICC profile</dd>
<dt><code>--md5hash</code></dt>
<dd> Display MD5 hash of image</dd>
<dt><code>--sha256hash</code></dt>
<dd> Display SHA-256 hash of image</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-identify/">identify</a></code>(1)</p>
<h2>AUTHOR</h2>
<p> Brendt Wohlberg &lt;software [at] wohlberg.net&gt; </p>
