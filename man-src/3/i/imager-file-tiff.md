---
title: "Imager::File::TIFF(3)"
name: "imager-file-tiff"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-file-tiff/"
description: "Imager::File::TIFF – read and write TIFF files"
---

<p>Imager::File::TIFF – read and write TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;"foo.tiff")
    or die $img-&gt;errstr;
  $img-&gt;write(file =&gt; "foo.tif")
    or die $img-&gt;errstr;
  my @codecs = Imager::File::TIFF-&gt;codecs;</code></pre><h2>DESCRIPTION</h2>
<p>Imager's TIFF support is documented in Imager::Files.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>Imager::File::TIFF-&gt;codecs</dt> 
<dd>Returns a list of hashrefs, each hash contains:</dd>
</dl> <ul> <li>&quot;code&quot; - the numeric TIFF defined identifier for this compression codec.</li> <li>&quot;name&quot; - the short name traditionally used by Imager::File::TIFF for this compression codec. This may be an empty string if Imager::File::TIFF doesn't have a name for this codec.</li> <li>&quot;description&quot; - the &quot;libtiff&quot; defined name for this codec. You can now supply this name in the &quot;tiff_compression&quot; tag to select this compression.</li>
</ul> 
<dl> 
<dt>Imager::File::TIFF-&gt;builddate</dt> 
<dd>The release date of the version of &quot;libtiff&quot; Imager::File::TIFF was built with. eg. 20230609.</dd> 
<dt>Imager::File::TIFF-&gt;buildversion</dt> 
<dd>The version number of &quot;libtiff&quot; Imager::File::TIFF was built with. eg. 4.5.0. Only available from &quot;libtiff&quot; 4.5.0.</dd> 
<dt>Imager::File::TIFF-&gt;libversion</dt> 
<dd>The version number of &quot;libtiff&quot; Imager::File::TIFF is running with. This should be the same as &quot;buildversion&quot; at build time, but an upgrade to libtiff may result in &quot;libversion&quot; changing without &quot;buildversion&quot; changing.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files.</p>
<p>http://www.simplesystems.org/libtiff/</p>
