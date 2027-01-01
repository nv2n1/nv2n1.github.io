---
title: "Image::Magick(3)"
name: "image-magick"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-magick/"
description: "Image::Magick – objected-oriented Perl interface to ImageMagick for default quantum (Q16). Use it to read, manipulate, or write an image or image sequence from within a Perl script."
---

<p>Image::Magick – objected-oriented Perl interface to ImageMagick for default quantum (Q16). Use it to read, manipulate, or write an image or image sequence from within a Perl script.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Image::Magick;
  $p = new Image::Magick;
  $p-&gt;Read("imagefile");
  $p-&gt;Set(attribute =&gt; value, ...)
  ($a, ...) = $p-&gt;Get("attribute", ...)
  $p-&gt;routine(parameter =&gt; value, ...)
  $p-&gt;Mogrify("Routine", parameter =&gt; value, ...)
  $p-&gt;Write("filename");</code></pre><h2>DESCRIPTION</h2>
<p>This Perl extension allows the reading, manipulation and writing of a large number of image file formats using the ImageMagick library. It was originally developed to be used by CGI scripts for Web pages.</p>
<p>A web page has been set up for this extension. See:</p>

<pre>         file:///usr/share/doc/imagemagick-7-common/html/www/perl-magick.html
         https://imagemagick.org/script/perl-magick.php
</pre>
<p>If you have problems, go to</p>

<pre>   https://imagemagick.org/discourse-server/viewforum.php?f=7
</pre> <h2>AUTHOR</h2>
<p>Kyle Shorter	magick-users@imagemagick.org</p> <h2>BUGS</h2>
<p>Has all the bugs of ImageMagick and much, much more!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
