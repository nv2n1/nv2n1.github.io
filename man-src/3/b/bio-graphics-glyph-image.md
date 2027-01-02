---
title: "Bio::Graphics::Glyph::image(3)"
name: "bio-graphics-glyph-image"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-image/"
description: "Bio::Graphics::Glyph::image – A glyph that draws photographs & other images"
---

<p>Bio::Graphics::Glyph::image – A glyph that draws photographs &amp; other images</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Graphics;
 use Bio::Seq;
 use Bio::SeqFeature::Generic;
 my $bsg = 'Bio::SeqFeature::Generic';
 my $seq    = Bio::Seq-&gt;new(-length=&gt;1000);
 my $whole  = $bsg-&gt;new(-display_name =&gt; 'Clone82',
                        -start        =&gt; 1,
                        -end          =&gt; $seq-&gt;length);
 my $image1 = $bsg-&gt;new(-start        =&gt; 100,
                        -end          =&gt; 300,
                        -display_name =&gt; 'Excretory System',
                        -tag=&gt;{
                              image=&gt;"http://www.flybase.org/anatomy/image-browser_files/excretory-system.gif"
                              }
                       );
 my $image2 = $bsg-&gt;new(-start        =&gt; 500,
                        -end          =&gt; 800,
                        -display_name =&gt; 'Expression Pattern',
                        -tag=&gt;{
                              image=&gt;"http://www.flybase.org/anatomy/image-browser_files/embryonic-expression-pattern.gif"
                              }
                       );
 my $panel = Bio::Graphics::Panel-&gt;new(-length    =&gt; $seq-&gt;length,
                                       -width     =&gt; 800,
                                       -truecolor =&gt; 1,
                                       -key_style =&gt; 'between',
                                       -pad_left  =&gt; 10,
                                       -pad_right =&gt; 10,
                                      );
 $panel-&gt;add_track($whole,
                   -glyph    =&gt; 'arrow',
                   -double   =&gt; 1,
                   -tick     =&gt; 2,
                   -label    =&gt; 1,
                   );
 $panel-&gt;add_track([$image1,$image2],
                   -glyph    =&gt; 'image',
                   -label    =&gt; 1,
                   -key       =&gt; 'Example images');
 binmode STDOUT;
 print $panel-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>This glyph inserts an image into the track at the indicated feature coordinates. The image can be in PNG, JPEG, GIF or GD format, and can be either 8-bit or 24-bit (&quot;truecolor&quot;). The image can be located on the local filesystem or located at a remote URL (provided that you have the LWP module installed).</p>
<p>When working with photographic images, you may wish to have Bio::Graphics::Panel create 24-bit (truecolor) images in order to avoid running out of colors. The symptom of this is that images appear posterized. To turn on truecolor images, pass the -truecolor option to Bio::Graphics::Panel as shown in the synopsis.</p> <h3>OPTIONS</h3>
<p>The following options are standard among all Glyphs. See Bio::Graphics::Glyph for a full explanation.</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -fgcolor      Foreground color               black
  -outlinecolor Synonym for -fgcolor
  -bgcolor      Background color               turquoise
  -fillcolor    Synonym for -bgcolor
  -linewidth    Line width                     1
  -height       Height of glyph                10
  -font         Glyph font                     gdSmallFont
  -connector    Connector type                 0 (false)
  -connector_color
                Connector color                black
  -label        Whether to draw a label        0 (false)
  -description  Whether to draw a description  0 (false)
  -hilite       Highlight color                undef (no color)
</pre>
<p>The following additional options are available to the &quot;image&quot; glyph:</p>

<pre>  Option            Description                       Default
  ------            -----------                       -------
  -image            Specify the image path or URL     none
                    to use for this feature.
  -image_prefix     String to prepend to              none
                    each image path. You may prepend
                    a directory or a partial URL.
  -vertical_spacing Vertical distance from the box    20
                    that shows the physical span of
                    of the feature to the top of
                    the picture (in pixels).
  -glyph_delegate   Glyph to use for the part of      'generic'
                    the glyph that shows the physical
                    span of the feature.
</pre>
<p>Set <b>-vertical_spacing</b> to 0 to completely suppress the diagonal lines that connect the physical span of the feature to the image.</p> <h3>Specifying the Image</h3>
<p>The path to the image can be specified in two ways. First, you can place it in the feature itself using a tag named &quot;image&quot;. Second, you can specify it as a track option using a callback:</p>

<pre>  $panel-&gt;add_track(\@features,
                    -glyph=&gt;'image',
                    -image =&gt; sub { my $feature = shift;
                                    my $image_path = do_something();
                                    return $image }
                    );
</pre>
<p>You can of course give -image a constant string, in which case each feature will show the same image.</p>
<p>The image can be a file on the local operating system or a URL. However, URL fetching will only work if the LWP module is installed on your system. Otherwise the glyph will fail with an error message.</p>
<p>If the image is a relative path (it does not begin with a slash or a URL protocol), then the contents of -image_prefix will be prepended to it. This allows you to specify images that are relative to a particular directory or a partial URL. Example:</p>

<pre>  $panel-&gt;add_track(\@features,
                    -glyph =&gt; 'image',
                    -image_prefix =&gt; 'http://www.flybase.org/anatomy/image-browser_files',
                   );
</pre>
<p>This specifies that each feature's &quot;image&quot; tag is to be appended to the partial FlyBase URL, thereby saving space.</p> <h3>Glyph Delegation</h3>
<p>The image glyph consists of two parts: an upper part that shows the extent of the feature in base pair coordinates, and a lower part that shows the image. No scaling of the image is done; its height and width are fixed.</p>
<p>By default the upper part uses the &quot;generic&quot; glyph, which is a simple rectangle filled with the bgcolor and outlined with the fgcolor. To use a different glyph in the upper part, specify the -glyph_delegate option, giving the name of the glyph you wish to use. For instance, to use the &quot;span&quot; glyph:</p>

<pre>  $panel-&gt;add_track(\@features,
                    -glyph          =&gt; 'image',
                    -glyph_delegate =&gt; 'span'
                   );
</pre>
<p>This feature does not work with all glyphs, and in particular requires a recent CVS checkout of Bio::Perl to work properly with the &quot;arrow&quot;, &quot;span&quot; and &quot;primers&quot; glyphs (support for the feature did not make it into version 1.5).</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This glyph does not work with GD::SVG. If you try to render it onto a GD::SVG panel, the image will be shown as a gray box. This will be fixed in a future version of GD::SVG.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::arrow, Bio::Graphics::Glyph::cds, Bio::Graphics::Glyph::crossbox, Bio::Graphics::Glyph::diamond, Bio::Graphics::Glyph::dna, Bio::Graphics::Glyph::dot, Bio::Graphics::Glyph::ellipse, Bio::Graphics::Glyph::extending_arrow, Bio::Graphics::Glyph::generic, Bio::Graphics::Glyph::graded_segments, Bio::Graphics::Glyph::heterogeneous_segments, Bio::Graphics::Glyph::line, Bio::Graphics::Glyph::pinsertion, Bio::Graphics::Glyph::primers, Bio::Graphics::Glyph::rndrect, Bio::Graphics::Glyph::segments, Bio::Graphics::Glyph::ruler_arrow, Bio::Graphics::Glyph::toomany, Bio::Graphics::Glyph::transcript, Bio::Graphics::Glyph::transcript2, Bio::Graphics::Glyph::translation, Bio::Graphics::Glyph::triangle, Bio::DB::GFF, Bio::SeqI, Bio::SeqFeatureI, Bio::Das, GD</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;, Todd Harris &lt;harris@cshl.org&gt;</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
