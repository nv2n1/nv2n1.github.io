---
title: "Ace::Graphics::Track(3)"
name: "ace-graphics-track"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ace-graphics-track/"
description: "Ace::Graphics::Track – PNG graphics of Ace::Sequence::Feature objects"
---

<p>Ace::Graphics::Track – PNG graphics of Ace::Sequence::Feature objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Ace::Sequence;
  use Ace::Graphics::Panel;
  my $db     = Ace-&gt;connect(-host=&gt;'brie2.cshl.org',-port=&gt;2005) or die;
  my $cosmid = Ace::Sequence-&gt;new(-seq=&gt;'Y16B4A',
                                  -db=&gt;$db,-start=&gt;-15000,-end=&gt;15000) or die;
  my @transcripts = $cosmid-&gt;transcripts;
  my $panel = Ace::Graphics::Panel-&gt;new(
                                      -segment =&gt; $cosmid,
                                      -width  =&gt; 800
                                     );
  my $track = $panel-&gt;add_track('transcript'
                                -fillcolor =&gt;  'wheat',
                                -fgcolor   =&gt;  'black',
                                -bump      =&gt;  +1,
                                -height    =&gt;  10,
                                -label     =&gt;  1);
  foreach (@transcripts) {
     $track-&gt;add_feature($_);
  }
  my $boxes = $panel-&gt;boxes;
  print $panel-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p>The Ace::Graphics::Track class is used by Ace::Graphics::Panel to lay out a set of sequence features using a uniform glyph type. You will ordinarily work with panels rather than directly with tracks.</p> <h2>METHODS</h2>
<p>This section describes the class and object methods for Ace::Graphics::Panel.</p> <h3>CONSTRUCTORS</h3>
<p>There is only one constructor, the <b>new()</b> method. It is ordinarily called by Ace::Graphics::Panel, and not in end-developer code.</p>
<dl> 
<dt>$track = Ace::Graphics::Track-&gt;new($glyph_name,$features,@options)</dt> 
<dd>The <b>new()</b> method creates a new track object from the provided glyph name and list of features. The arguments are similar to those in Ace::Graphics::Panel-&gt;<b>new()</b>. <p>If successful <b>new()</b> will return a new Ace::Graphics::Track. Otherwise, it will return undef.</p> <p>If the specified glyph name is not a valid one, <b>new()</b> will throw an exception.</p> </dd>
</dl> <h3>OBJECT METHODS</h3>
<p>Once a track is created, the following methods can be invoked.</p>
<dl> 
<dt>$track-&gt;add_feature($feature)</dt> 
<dd>This adds a new feature to the track. The feature can either be a single object that implements the Bio::SeqFeatureI interface (such as an Ace::Sequence::Feature or Das::Segment::Feature), or can be an anonymous array containing a set of related features. In the latter case, the track will attempt to keep the features in the same horizontal band and will not allow any other features to overlap.</dd> 
<dt>$track-&gt;add_group($group)</dt> 
<dd>This behaves the same as <b>add_feature()</b>, but requires that its argument be an array reference containing a list of grouped features.</dd> 
<dt>$track-&gt;draw($gd,$left,$top)</dt> 
<dd>Render the track on a previously-created GD::Image object. The $left and $top arguments indicate the position at which to start rendering.</dd> 
<dt>$boxes = $track-&gt;boxes($left,$top)</dt> 
 
<dt>@boxes = $track-&gt;boxes($left,$top)</dt> 
<dd>Return an array of array references indicating glyph coordinates for each of the render features. $left and $top indicate the offset for the track on the image plane. In a scalar context, this method returns an array reference of glyph coordinates. In a list context, it returns the list itself. <p>See Ace::Graphics::Panel-&gt;<b>boxes()</b> for the format of the result.</p> </dd>
</dl> <h3>ACCESSORS</h3>
<p>The following accessor methods provide access to various attributes of the track object. Called with no arguments, they each return the current value of the attribute. Called with a single argument, they set the attribute and return its previous value.</p>
<p>Note that in most cases you must change attributes before the track's <b>layout()</b> method is called.</p>

<pre>   Accessor Name      Description
   -------------      -----------
   scale()            Get/set the track scale, measured in pixels/bp
   lineheight()       Get/set the height of each glyph, pixels
   width()            Get/set the width of the track
   bump()             Get/set the bump direction
</pre> <h3>INTERNAL METHODS</h3>
<p>The following methods are used internally, but may be useful for those implementing new glyph types.</p>
<dl> 
<dt>$glyphs = $track-&gt;layout</dt> 
<dd>Layout the features, and return an anonymous array of Ace::Graphics::Glyph objects that have been created and correctly positioned. <p>Because layout is an expensive operation, calling this method several times will return the previously-cached result, ignoring any changes to track attributes.</p> </dd> 
<dt>$height = $track-&gt;height</dt> 
<dd>Invokes <b>layout()</b> and returns the height of the track.</dd> 
<dt>$glyphs = $track-&gt;glyphs</dt> 
<dd>Returns the glyph cache. Returns undef before <b>layout()</b> and a reference to an array of glyphs after <b>layout()</b>.</dd> 
<dt>$factory = $track-&gt;make_factory(@options)</dt> 
<dd>Given a set of options (argument/value pairs), returns a Ace::Graphics::GlyphFactory for use in creating the glyphs with the desired settings.</dd>
</dl> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Ace::Sequence,Ace::Sequence::Feature,Ace::Graphics::Panel, Ace::Graphics::GlyphFactory,Ace::Graphics::Glyph</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
