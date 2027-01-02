---
title: "Imager::Font::FT2(3)"
name: "imager-font-ft2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-font-ft2/"
description: "Imager::Font::FT2 – font support using FreeType 2"
---

<p>Imager::Font::FT2 – font support using FreeType 2</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = Imager-&gt;new;
  my $font = Imager::Font-&gt;new(file =&gt; "foo.ttf", type =&gt; "ft2");
  $img-&gt;string(... font =&gt; $font);</code></pre><h2>DESCRIPTION</h2>
<p>This provides font support on FreeType 2.</p> <h2>CAVEATS</h2>
<p>Unfortunately, older versions of Imager would install &quot;Imager::Font::FreeType2&quot; even if FreeType 2 wasn't available, and if no font was created would succeed in loading the module. This means that an existing &quot;FreeType2.pm&quot; could cause a probe success for supported font files, so I've renamed it.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Font.</p>
