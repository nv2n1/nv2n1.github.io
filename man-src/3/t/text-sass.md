---
title: "Text::Sass(3)"
name: "text-sass"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-sass/"
description: "Text::Sass – A Naieve Perl implementation of Sass & SCSS."
---

<p>Text::Sass – A Naieve Perl implementation of Sass &amp; SCSS.</p> <h2>VERSION</h2>
<p>See Text/Sass.pm</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Sass;
  my $sass = Text::Sass-&gt;new();
  print $sass-&gt;sass2css(&lt;&lt;'EOF');
  $font-stack:    Helvetica, sans-serif
  $primary-color: #333
  body
    font: 100% $font-stack
    color: $primary-color
  EOF
  print $sass-&gt;scss2css(&lt;&lt;'EOF');
  $font-stack:    Helvetica, sans-serif;
  $primary-color: #333;
  body {
    font: 100% $font-stack;
    color: $primary-color;
  }
  EOF</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure perl implementation of Sass and SCSS languages. Currently it implements only a subset of the specification.</p>
<p>Sass project page &lt;http://sass-lang.com&gt;</p> <h2>SUBROUTINES/METHODS</h2> <h3>new - Constructor - nothing special</h3>
<pre>  my $oSass = Text::Sass-&gt;new;
</pre> <h3>css2sass - Translate CSS to Sass</h3>
<pre>  my $sSass = $oSass-&gt;css2sass($sCSS);
</pre> <h3>sass2css - Translate Sass to CSS</h3>
<pre>  my $sCSS = $oSass-&gt;sass2css($sSass);
</pre> <h3>scss2css - Translate Scss to CSS</h3>
<pre>  my $sCSS = $oSass-&gt;scss2css($sScss);
</pre> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Readonly</dt> 
 
<dt>Convert::Color</dt> 

</dl> <h2>INCOMPATIBILITIES</h2>
<p>All variables are currently global. This can be quite unpleasant.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>See README</p> <h2>SEE ALSO</h2>
<p>Text::Sass::XS - Perl binding for libsass. Consider using it if you need higher level of language conformance and/or faster execution.</p>
<p>CSS::Sass - Yet another libsass binding.</p>
<p>Plack::Middleware::File::Sass - Sass and SCSS support for all Plack frameworks. Can use this module as one of its backends.</p> <h2>AUTHOR</h2>
<p>Roger Pettett &lt;rmp@psyphi.net&gt;</p> <h2>DIAGNOSTICS</h2>
<pre> Set $Text::Sass::DEBUG = 1;
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Nothing required beyond $DEBUG</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.10 or, at your option, any later version of Perl 5 you may have available.</p>
