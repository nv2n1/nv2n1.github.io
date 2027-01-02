---
title: "Imager::File::PNG(3)"
name: "imager-file-png"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-file-png/"
description: "Imager::File::PNG – read and write PNG files"
---

<p>Imager::File::PNG – read and write PNG files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;"foo.png")
    or die $img-&gt;errstr;
  $img-&gt;write(file =&gt; "foo.png")
    or die $img-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p>Imager's PNG support is documented in Imager::Files.</p> <h2>METHODS</h2>
<p>Two low level class methods are provided, most for use by Imager::File::APNG, but it may later be used for other formats that can encapsulate PNG such as ICO.</p>
<dl> 
<dt>&quot;Imager::File::PNG-&gt;read($im, $io, %hsh)&quot;</dt> 
<dd>Read a PNG image from the supplied Imager::IO object $io into the Imager object $im. <p>Returns a true value on success.</p> </dd> 
<dt>&quot;Imager::File::PNG-&gt;write($im, $io, %hsh)&quot;</dt> 
<dd>Write a PNG image to the supplied Imager::IO object $io from the Imager object $im. <p>Returns a true value on success.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files.</p>
