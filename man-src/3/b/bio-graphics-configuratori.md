---
title: "Bio::Graphics::ConfiguratorI(3)"
name: "bio-graphics-configuratori"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-configuratori/"
description: "Bio::Graphics::ConfiguratorI – A sectioned map of configuration options (a map of maps), with a default section. Intended to augment existing tag->value semantics (ie. of Bio::AnnotationCollectionI) for..."
---

<p>Bio::Graphics::ConfiguratorI – A sectioned map of configuration options (a map of maps), with a default section. Intended to augment existing tag-&gt;value semantics (ie. of Bio::AnnotationCollectionI) for object-representation information (eg. foreground color), and for general interface preferences (eg. image width in gbrowse).</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a ConfiguratorI somehow
    my $fg_color = $configurator-&gt;get('fgcolor');</code></pre><h2>DESCRIPTION</h2>
<p>This object contains various configuration parameters. It is divided up into sections and tags. This is essentially a multi-level map (section-&gt;tag-&gt;value). There is also the concept of a default section which is referenced when no section is passed to the ConfiguratorI methods.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Robert Hubley</h2>
<p>Email rhubley@systemsbiology.org</p> <h2>CONTRIBUTORS</h2>
<p>Paul Edlefsen, pedlefsen@systemsbiology.org Lincoln Stein, lstein@cshl.org Heikki Lehvaslaiho, heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_sections</h3>
<pre> Title   : get_sections
 Usage   : my @values = $configurator-&gt;get_sections();
 Function: Returns a list of the valid sections except
           the default or undef.
 Returns : A list of the sections which can be queried.
 Args    : (optional section as string, tag as string)
</pre> <h3>get_tags</h3>
<pre> Title   : get_tags
 Usage   : my @values = $configurator-&gt;get_tags();
           or
           my @values = $configurator-&gt;get_tags('dna');
 Function: Returns a list of tags for a given section
           or only the default tags section if no section
           is given.
 Returns : A scalar list of tags
 Args    :
</pre> <h3>get</h3>
<pre> Title   : get
 Usage   : my $value = $configurator-&gt;get('height');
           or
           my $value = $configurator-&gt;get('dna','height');
 Function: Returns a tag value from a configurator from the
           either the default &quot;_general&quot; section or from
           a specified section or undef.
 Returns : A scalar value for the tag
 Args    : (optional section as string, tag as string)
</pre> <h3>set</h3>
<pre> Title   : set
 Usage   : $configurator-&gt;set('fgcolor','chartreuse');
           or
           $configurator-&gt;set('EST','fgcolor','chartreuse');
 Function: Set a value for a tag
 Returns : The old value of the tag
 Args    : (optional section as string, tag as string, value as scalar)
</pre> <h3>get_and_eval</h3>
<pre> Title   : get_and_eval
 Usage   : my $value = $configurator-&gt;get_and_eval('height');
           or
           my $value = $configurator-&gt;get_and_eval('dna','height');
 Function: This works like get() except that it is
           also able to evaluate code references.  These are
           options whose values begin with the characters
           &quot;sub {&quot;.  In this case the value will be passed to
           an eval() and the resulting codereference returned.
 Returns : A value of the tag or undef.
 Args    : (optional section as string, tag as string)
</pre>
