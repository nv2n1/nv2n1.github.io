---
title: "Imager::File::ICO(3)"
name: "imager-file-ico"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-file-ico/"
description: "Imager::File::ICO – read MS Icon files"
---

<p>Imager::File::ICO – read MS Icon files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;"foo.ico")
    or die $img-&gt;errstr;
  my @imgs = Imager-&gt;read_multi(file =&gt; "foo.ico")
    or die Imager-&gt;errstr;
  $img-&gt;write(file =&gt; "foo.ico")
    or die $img-&gt;errstr;
  Imager-&gt;write_multi({ file =&gt; "foo.ico" }, @imgs)
    or die Imager-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p>Imager's MS Icon support is documented in Imager::Files.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files.</p>
