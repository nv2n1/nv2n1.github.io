---
title: "Image::Magick::Q16(3)"
name: "image-magick-q16"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-magick-q16/"
description: "Image::Magick::Q16 – objected-oriented Perl interface to ImageMagick (Q16). Use it to create, edit, compose, or convert bitmap images from within a Perl script."
---

<p>Image::Magick::Q16 – objected-oriented Perl interface to ImageMagick (Q16). Use it to create, edit, compose, or convert bitmap images from within a Perl script.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Image::Magick::Q16;
  $p = new Image::Magick::Q16;
  $p-&gt;Read("imagefile");
  $p-&gt;Set(attribute =&gt; value, ...)
  ($a, ...) = $p-&gt;Get("attribute", ...)
  $p-&gt;routine(parameter =&gt; value, ...)
  $p-&gt;Mogrify("Routine", parameter =&gt; value, ...)
  $p-&gt;Write("filename");</code></pre><h2>DESCRIPTION</h2>
<p>This Perl extension allows the reading, manipulation and writing of a large number of image file formats using the ImageMagick library. It was originally developed to be used by CGI scripts for Web pages.</p>
<p>A web page has been set up for this extension. See:</p>

<pre>         https://imagemagick.org/script/perl-magick.php
</pre>
<p>If you have problems, go to</p>

<pre>   https://github.com/ImageMagick/ImageMagick/discussions/categories/development
</pre> <h2>AUTHOR</h2>
<p>Kyle Shorter	magick-users@imagemagick.org</p> <h2>BUGS</h2>
<p>Has all the bugs of ImageMagick and much, much more!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
