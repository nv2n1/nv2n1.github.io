---
title: "Imager::File::JPEG(3)"
name: "imager-file-jpeg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-file-jpeg/"
description: "Imager::File::JPEG – read and write JPEG files"
---

<p>Imager::File::JPEG – read and write JPEG files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;"foo.jpg")
    or die $img-&gt;errstr;
  $img-&gt;write(file =&gt; "foo.jpg")
    or die $img-&gt;errstr;
  my $version = Imager::File::JPEG-&gt;libjpeg_version();
  if (Imager::File::JPEG-&gt;is_turbojpeg) { ... }
  if (Imager::File::JPEG-&gt;is_mozjpeg) { ... }
  if (Imager::File::JPEG-&gt;has_arith_coding) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>Imager's JPEG support is documented in Imager::Files.</p>
<p>Besides providing JPEG support, Imager::File::JPEG has the following methods:</p>
<dl> 
<dt><b>libjpeg_version()</b></dt> 
<dd> <pre>  Imager::File::JPEG-&gt;libjpeg_version();
    </pre> <p>Returns version information about the variety of &quot;libjpeg&quot; Imager::File::JPEG was compiled with. This is determined at build time. This includes:</p> </dd>
</dl> <ul> <li>The library type, one of &quot;libjpeg&quot;, &quot;libjpeg-turbo&quot; or &quot;mozjpeg&quot;.</li> <li>&quot;version&quot; followed by the library version number.</li> <li>&quot;api&quot; followed by the &quot;libjpeg&quot; API version.</li>
</ul> <p>For &quot;libjpeg&quot; the API and library versions are always equal.</p> <dl> 
<dt><b>is_turbojpeg()</b></dt> 
<dd> <pre>  Imager::File::JPEG-&gt;is_turbojpeg();
    </pre> <p>Returns true if Imager::File::JPEG was built with &quot;libjpeg-turbo&quot;. Note that &quot;mozjpeg&quot; is built on top of &quot;libjpeg-turbo&quot; so this will return true for &quot;mozjpeg&quot;.</p> </dd> 
<dt><b>is_mozjpeg()</b></dt> 
<dd> <pre>  Imager::File::JPEG-&gt;is_mozjpeg();
    </pre> <p>Returns true if Imager::File::JPEG was built with &quot;mozjpeg&quot;. Note that &quot;mozjpeg&quot; doesn't define its own version numbering, so &quot;mozjpeg&quot; is detected by defines that only &quot;mozjpeg&quot; currently defines.</p> </dd> 
<dt><b>has_arith_coding()</b></dt> 
<dd>Returns true if the &quot;libjpeg&quot; variant &quot;Imager::File::JPEG&quot; was built with has both encoding and decoding support for arithmetic coding.</dd> 
<dt><b>has_encode_arith_coding()</b></dt> 
<dd>Returns true if the &quot;libjpeg&quot; variant &quot;Imager::File::JPEG&quot; was built with has encoding support for arithmetic coding.</dd> 
<dt><b>has_decode_arith_coding()</b></dt> 
<dd>Returns true if the &quot;libjpeg&quot; variant &quot;Imager::File::JPEG&quot; was built with has decoding support for arithmetic coding.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files.</p>
