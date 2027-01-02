---
title: "Bio::Graphics::Glyph::Factory(3)"
name: "bio-graphics-glyph-factory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-factory/"
description: "Bio::Graphics::Glyph::Factory – Factory for Bio::Graphics::Glyph objects"
---

<p>Bio::Graphics::Glyph::Factory – Factory for Bio::Graphics::Glyph objects</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Graphics::Panel.</code></pre><h2>DESCRIPTION</h2>
<p>This class is used internally by Bio::Graphics to generate new Glyph objects by combining a list of features with the user's desired configuration. It is intended to be used internally by Bio::Graphics.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email - lstein@cshl.org</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with an &quot;_&quot; (underscore).</p> <h3>new</h3>
<pre>  Title   : new
  Usage   : $f = Bio::Graphics::Glyph::Factory-&gt;new(
                     -stylesheet =&gt; $stylesheet,
                     -glyph_map  =&gt; $glyph_map,
                     -options    =&gt; $options);
  Function : create a new Bio::Graphics::Glyph::Factory object
  Returns  : the new object
  Args     : $stylesheet is a Bio::Das::Stylesheet object that can
                 convert Bio::Das feature objects into glyph names and
                 associated options.
             $glyph_map is a hash that maps primary tags to glyph names.
             $options is a hash that maps option names to their values.
  Status   : Internal to Bio::Graphics
</pre> <h3>clone</h3>
<pre>  Title    : clone
  Usage    : $f2 = $f-&gt;clone
  Function : Deep copy of a factory object
  Returns  : a deep copy of the factory object
  Args     : None
  Status   : Internal to Bio::Graphics
</pre> <h3>stylesheet</h3>
<pre>  Title    : stylesheet
  Usage    : $stylesheet = $f-&gt;stylesheet
  Function : accessor for stylesheet
  Returns  : a Bio::Das::Stylesheet object
  Args     : None
  Status   : Internal to Bio::Graphics
</pre> <h3>glyph_map</h3>
<pre>  Title    : glyph_map
  Usage    : $map = $f-&gt;glyph_map
  Function : accessor for the glyph map
  Returns  : a hash mapping primary tags to glyphs
  Args     : None
  Status   : Internal to Bio::Graphics
</pre> <h3>option_map</h3>
<pre>  Title    : option_map
  Usage    : $map = $f-&gt;option_map
  Function : accessor for the option map
  Returns  : a hash mapping option names to values
  Args     : None
  Status   : Internal to Bio::Graphics
</pre> <h3>global_opts</h3>
<pre>  Title    : global_opts
  Usage    : $map = $f-&gt;global_opts
  Function : accessor for global options
  Returns  : a hash mapping option names to values
  Args     : None
  Status   : Internal to Bio::Graphics
</pre>
<p>This returns a set of defaults for option values.</p> <h3>panel</h3>
<pre>  Title    : panel
  Usage    : $panel = $f-&gt;panel
  Function : accessor for Bio::Graphics::Panel
  Returns  : a Bio::Graphics::Panel
  Args     : None
  Status   : Internal to Bio::Graphics
</pre>
<p>This returns the panel with which the factory is associated.</p> <h3>scale</h3>
<pre>  Title    : scale
  Usage    : $scale = $f-&gt;scale
  Function : accessor for the scale
  Returns  : a floating point number
  Args     : None
  Status   : Internal to Bio::Graphics
</pre>
<p>This returns the scale, in pixels/bp for glyphs constructed by this factory.</p> <h3>font</h3>
<pre>  Title    : font
  Usage    : $font = $f-&gt;font
  Function : accessor for the font
  Returns  : a font name
  Args     : None
  Status   : Internal to Bio::Graphics
</pre>
<p>This returns a GD font name.</p> <h3>map_pt</h3>
<pre>  Title    : map_pt
  Usage    : @pixel_positions = $f-&gt;map_pt(@bp_positions)
  Function : map bp positions to pixel positions
  Returns  : a list of pixel positions
  Args     : a list of bp positions
  Status   : Internal to Bio::Graphics
</pre>
<p>The real work is done by the panel, but factory subclasses can override if desired.</p> <h3>map_no_trunc</h3>
<pre>  Title    : map_no_trunc
  Usage    : @pixel_positions = $f-&gt;map_no_trunc(@bp_positions)
  Function : map bp positions to pixel positions
  Returns  : a list of pixel positions
  Args     : a list of bp positions
  Status   : Internal to Bio::Graphics
</pre>
<p>Same as <b>map_pt()</b>, but it will NOT clip pixel positions to be within the drawing frame.</p> <h3>translate_color</h3>
<pre>  Title    : translate_color
  Usage    : $index = $f-&gt;translate_color($color_name)
  Function : translate symbolic color names into GD indexes
  Returns  : an integer
  Args     : a color name in format &quot;green&quot; or &quot;#00FF00&quot;
  Status   : Internal to Bio::Graphics
</pre>
<p>The real work is done by the panel, but factory subclasses can override if desired.</p> <h3>transparent_color</h3>
<pre>  Title    : transparent_color
  Usage    : $index = $f-&gt;transparent_color($opacity,$color_name)
  Function : translate symbolic color names into GD indexes, with
                an opacity value taken into account
  Returns  : an integer
  Args     : an opacity value from 0-1.0, plus a color name in format &quot;green&quot; or &quot;#00FF00&quot;
  Status   : Internal to Bio::Graphics
</pre>
<p>The real work is done by the panel, but factory subclasses can override if desired.</p> <h3>make_glyph</h3>
<pre>  Title    : make_glyph
  Usage    : @glyphs = $f-&gt;glyph($level,[$type,]$feature1,$feature2...)
  Function : transform features into glyphs.
  Returns  : a list of Bio::Graphics::Glyph objects
  Args     : a feature &quot;level&quot;, followed by a list of FeatureI objects.
  Status   : Internal to Bio::Graphics
</pre>
<p>The level is used to track the level of nesting of features that have subfeatures. The option $type argument can be used to force the glyph type</p> <h3>feature_to_glyph</h3>
<pre>  Title    : feature_to_glyph
  Usage    : $glyph_name = $f-&gt;feature_to_glyph($feature)
  Function : choose the glyph name given a feature
  Returns  : a glyph name
  Args     : a Bio::Seq::FeatureI object
  Status   : Internal to Bio::Graphics
</pre> <h3>set_option</h3>
<pre>  Title    : set_option
  Usage    : $f-&gt;set_option($option_name=&gt;$option_value)
  Function : set or change an option
  Returns  : nothing
  Args     : a name/value pair
  Status   : Internal to Bio::Graphics
</pre> <h3>options</h3>
<pre>  Title    : options
  Usage    : @option_names = $f-&gt;options
  Function : return all configured option names
  Returns  : a list of option names
  Args     : none
  Status   : Internal to Bio::Graphics
</pre>
