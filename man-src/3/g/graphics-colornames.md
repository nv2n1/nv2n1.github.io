---
title: "Graphics::ColorNames(3)"
name: "graphics-colornames"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames/"
description: "Graphics::ColorNames – defines RGB values for common color names"
---

<p>Graphics::ColorNames – defines RGB values for common color names</p> <h2>VERSION</h2>
<p>version v3.5.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::ColorNames;
  use Graphics::ColorNames::WWW;
  $pal = Graphics::ColorNames-&gt;new( qw[ X WWW ] );
  $rgb = $pal-&gt;hex('green');          # returns '00ff00'
  $rgb = $pal-&gt;hex('green', '0x');    # returns '0x00ff00'
  $rgb = $pal-&gt;hex('green', '#');     # returns '#00ff00'
  $rgb = $pal-&gt;rgb('green');          # returns '0,255,0'
  @rgb = $pal-&gt;rgb('green');          # returns (0, 255, 0)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a common interface for obtaining the RGB values of colors by standard names. The intention is to (1) provide a common module that authors can use with other modules to specify colors by name; and (2) free module authors from having to &quot;re-invent the wheel&quot; whenever they decide to give the users the option of specifying a color by name rather than RGB value.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>The constructor is as follows:</p>

<pre>  my $pal = Graphics::ColorNames-&gt;new( @schemes );
</pre>
<p>where @schemes is an array of color schemes (palettes, dictionaries).</p>
<p>A valid color scheme may be the name of a color scheme (such as &quot;X&quot; or a full module name such as &quot;Graphics::ColorNames::X&quot;), a reference to a color scheme hash or subroutine, or to the path or open filehandle for a <i>rgb.txt</i> file.</p>
<p>If none are specified, it uses the default &quot;X&quot; color scheme, which corresponds to the X-Windows <i>rgb.txt</i> colors. For most purposes, this is good enough. Since v3.2.0, it was updated to use the 2014-07-06 colors, so includes the standard CSS colors as well.</p>
<p>Other color schemes are available on CPAN, e.g. Graphics::ColorNames::WWW.</p>
<p>Since version 2.1002, Color::Library dictionaries can be used as well:</p>

<pre>  my $pal = Graphics::ColorNames-&gt;new( 'Color::Library::Dictionary::HTML' );
</pre> <h3>&quot;rgb&quot;</h3>
<pre>  @rgb = $pal-&gt;rgb($name);
  $rgb = $pal-&gt;rgb($name, $separator);
</pre>
<p>If called in a list context, returns a triplet.</p>
<p>If called in a scalar context, returns a string separated by an optional separator (which defauls to a comma). For example,</p>

<pre>  @rgb = $pal-&gt;rgb('blue');      # returns (0, 0, 255)
  $rgb = $pal-&gt;rgb('blue', ','); # returns &quot;0,0,255&quot;
</pre>
<p>Unknown color names return empty lists or strings, depending on the context.</p>
<p>Color names are case insensitive, and spaces or punctuation are ignored. So &quot;Alice Blue&quot; returns the same value as &quot;aliceblue&quot;, &quot;ALICE-BLUE&quot; and &quot;a*lICEbl-ue&quot;. (If you are using color names based on user input, you should add additional validation of the color names.)</p>
<p>The value returned is in the six-digit hexidecimal format used in HTML and CSS (without the initial '#'). To convert it to separate red, green, and blue values (between 0 and 255), use the &quot;hex2tuple&quot; function.</p>
<p>You may also specify an absolute filename as a color scheme, if the file is in the same format as the standard <i>rgb.txt</i> file.</p> <h3>&quot;hex&quot;</h3>
<pre>  $hex = $pal-&gt;hex($name, $prefix);
</pre>
<p>Returns a 6-digit hexidecimal RGB code for the color. If an optional prefix is specified, it will prefix the code with that string. For example,</p>

<pre>  $hex = $pal-&gt;hex('blue', '#'); # returns &quot;#0000ff&quot;
</pre>
<p>If the color does not exist, it will return an empty string.</p>
<p>A hexidecimal RGB value in the form of &quot;#RRGGBB&quot;, &quot;0xRRGGBB&quot; or &quot;RRGGBB&quot; will return itself:</p>

<pre>  $color = $pal-&gt;hex('#123abc');         # returns '123abc'
</pre> <h3>autoloaded color name methods</h3>
<p>Autoloaded color name methods were removed in v3.4.0.</p> <h3>&quot;load_scheme&quot;</h3>
<pre>  $pal-&gt;load_scheme( $scheme );
</pre>
<p>This dynamically loads a color scheme, which can be either a hash reference or code reference.</p> <h2>EXPORTS</h2> <h3>&quot;all_schemes&quot;</h3>
<pre>  my @schemes = all_schemes();
</pre>
<p>Returns a list of all available color schemes installed on the machine in the <i>Graphics::ColorNames</i> namespace.</p>
<p>The order has no significance.</p> <h3>&quot;hex2tuple&quot;</h3>
<p>Converts a hexidecimal string to a tuple.</p> <h3>&quot;tuple2hex&quot;</h3>
<p>Converts a tuple to a hexidecimal string.</p> <h2>TIED INTERFACE</h2>
<p>The standard interface (prior to version 0.40) was through a tied hash:</p>

<pre>  tie %pal, 'Graphics::ColorNames', qw[ X WWW ];
</pre>
<p>This interface is deprecated, and will be moved to a separate module in the future.</p> <h2>CUSTOM COLOR SCHEMES</h2>
<p>You can add naming scheme files by creating a Perl module is the name &quot;Graphics::ColorNames::SCHEMENAME&quot; which has a subroutine named &quot;NamesRgbTable&quot; that returns a hash of color names and RGB values. (Schemes with a different base namespace will require the fill namespace to be given.)</p>
<p>The color names must be in all lower-case, and the RGB values must be 24-bit numbers containing the red, green, and blue values in most- significant to least- significant byte order.</p>
<p>An example naming schema is below:</p>

<pre>  package Graphics::ColorNames::Metallic;
  sub NamesRgbTable() {
    use integer;
    return {
      copper =&gt; 0xb87333,
      gold   =&gt; 0xcd7f32,
      silver =&gt; 0xe6e8fa,
    };
  }
</pre>
<p>You would use the above schema as follows:</p>

<pre>  tie %colors, 'Graphics::ColorNames', 'Metallic';
</pre>
<p>The behavior of specifying multiple keys with the same name is undefined as to which one takes precedence.</p>
<p>As of version 2.10, case, spaces and punctuation are ignored in color names. So a name like &quot;Willy's Favorite Shade-of-Blue&quot; is treated the same as &quot;willysfavoroteshadeofblue&quot;. (If your scheme does not include duplicate entrieswith spaces and punctuation, then the minimum version of Graphics::ColorNames should be 2.10 in your requirements.)</p>
<p>An example of an additional module is the Graphics::ColorNames::Mozilla module.</p>
<p>Since version 1.03, &quot;NamesRgbTable&quot; may also return a code reference:</p>

<pre>  package Graphics::ColorNames::Orange;
  sub NamesRgbTable() {
    return sub {
      my $name = shift;
      return 0xffa500;
    };
  }
</pre>
<p>See Graphics::ColorNames::GrayScale for an example.</p> <h2>ROADMAP</h2>
<p>The following changes are planned in the future:</p>
<ul> <li>The tied interface will be removed, but implemented in a separate module for users that wish to use it.</li> <li>The namespace for color schemes will be moved to the &quot;Graphics::ColorNames::Schemes&quot; but options will be added to use the existing scheme. <p>This will allow modules to be named like &quot;Graphics::ColorNames::Tied&quot; without being confused for color schemes.</p> </li> <li>This module will be rewritten to be a Moo-based class.</li>
</ul> <h2>SEE ALSO</h2>
<p>Color::Library provides an extensive library of color schemes. A notable difference is that it supports more complex schemes which contain additional information about individual colors and map multiple colors to a single name.</p>
<p>Color::Rgb has a similar function to this module, but parses an <i>rgb.txt</i> file.</p>
<p>Graphics::ColorObject can convert between RGB and other color space types.</p>
<p>Graphics::ColorUtils can also convert betweeb RGB and other color space types, and supports RGB from names in various color schemes.</p>
<p>Acme::AutoColor provides subroutines corresponding to color names.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/robrwo/Graphics-ColorNames&gt; and may be cloned from &lt;git://github.com/robrwo/Graphics-ColorNames.git&gt;</p>
<p>The SourceForge project for this module at &lt;http://sourceforge.net/projects/colornames/&gt; is no longer maintained.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Graphics-ColorNames&gt; or by email to bug-Graphics-ColorNames@rt.cpan.org &lt;mailto:bug-Graphics-ColorNames@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Robert Rothenberg &lt;rrwo@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alan D. Salewski &lt;alans@cji.com&gt;</li> <li>Steve Pomeroy &lt;xavier@cpan.org&gt;</li> <li>&quot;chemboy&quot; &lt;chemboy@perlmonk.org&gt;</li> <li>Magnus Cedergren &lt;magnus@mbox604.swipnet.se&gt;</li> <li>Gary Vollink &lt;gary@vollink.com&gt;</li> <li>Claus Färber &lt;cfaerber@cpan.org&gt;</li> <li>Andreas J. König &lt;andk@cpan.org&gt;</li> <li>Slaven Rezić &lt;slaven@rezic.de&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2001-2019 by Robert Rothenberg.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
