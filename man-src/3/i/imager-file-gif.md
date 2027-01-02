---
title: "Imager::File::GIF(3)"
name: "imager-file-gif"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-file-gif/"
description: "Imager::File::GIF – read and write GIF files"
---

<p>Imager::File::GIF – read and write GIF files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;"foo.gif")
    or die $img-&gt;errstr;
  $img-&gt;write(file =&gt; "foo.gif")
    or die $img-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p>Imager's GIF support is documented in Imager::Files.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Files.</p>
