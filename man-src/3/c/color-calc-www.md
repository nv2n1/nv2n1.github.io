---
title: "Color::Calc::WWW(3)"
name: "color-calc-www"
section: "3"
letter: "c"
url: "/docs/linux/man/3-color-calc-www/"
description: "Color::Calc::WWW – Simple calculations with colors for the WWW."
---

<p>Color::Calc::WWW – Simple calculations with colors for the WWW.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Color::Calc::WWW;
  my $background = 'green';
  print 'background: ', color($background),';';
  print 'border-top: solid 1px ', color_light($background),';';
  print 'border-bottom: solid 1px ', color_dark($background),';';
  print 'color: ', color_contrast_bw($background),';';</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Color::Calc::WWW&quot; module implements simple calculations with RGB colors for the World Wide Web. This can be used to create a full color scheme from a few colors.</p>
<p>This module is nearly identical to using the following:</p>

<pre>  use Color::Calc('ColorScheme' =&gt; 'WWW', 'OutputFormat' =&gt; 'html');
</pre>
<p>However, this module also makes the functions available when not imported:</p>

<pre>  use Color::Calc::WWW();               # don't import
  Color::Calc::WWW::color('F00');
</pre> <h2>USAGE</h2>
<p>By default, all functions are imported.</p>
<p>All functions recognize all HTML color keywords (through Graphics::ColorNames::WWW) and output the results in WWW-compatible formats, i.e. as one of the 16 basic HTML keywords (see Graphics::ColorNames::WWW) or as #RRGGBB.</p>
<dl> 
<dt>color, color_mix, ...</dt> 
<dd> <pre>  See L&lt;Color::Calc&gt; for a list of available calculation functions.
    </pre> </dd>
</dl>  <h2>AUTHOR</h2>
<p>Claus Faerber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2004-2010 Claus Faerber.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
