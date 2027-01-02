---
title: "Bio::Graphics::RendererI(3)"
name: "bio-graphics-rendereri"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-rendereri/"
description: "Bio::Graphics::RendererI – A renderer for the Bio::Graphics class that renders Bio::SeqFeature::CollectionI objects onto Bio::Graphics::Panels using configuration information provided by a Bio::Graphics::ConfiguratorI."
---

<p>Bio::Graphics::RendererI – A renderer for the Bio::Graphics class that renders Bio::SeqFeature::CollectionI objects onto Bio::Graphics::Panels using configuration information provided by a Bio::Graphics::ConfiguratorI.</p> <h2>SYNOPSIS</h2>
<pre><code> # Get a renderer somehow, called $renderer
 # create a new panel and render contents a feature collection onto it
 my $config = new ConfigIO( $config_file )-&gt;getConfig();
 my $features = $data_provider-&gt;getCollection();
 my ( $tracks_rendered, $panel ) = $renderer-&gt;render( $features, $prefs );</code></pre><h2>DESCRIPTION</h2>
<p>Renderer of Bio::SeqFeature::CollectionIs (collections of features) onto a Bio::Graphics::Panel using a Bio::Graphics::ConfiguratorI for general and track-specific rendering options.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR</h2>
<p>Paul Edlefsen &lt;paul@systemsbiology.org&gt;.</p>
<p>Copyright (c) 2003 Institute for Systems Biology</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>render</h3>
<pre> Title   : render
 Usage   : ( $rendered, $panel ) =
               $renderer-&gt;render( $collection, $configurator [, $panel ] );
 Function: Renders the SeqFeatures in the given collection onto a
           Bio::Graphics::Panel (if no panel is given, one will be
           created), using the given Bio::Graphics::ConfiguratorI for general
           and track-specific rendering options.
 Returns : In a scalar context returns the number of tracks rendered.
           In a list context, returns a two-element list containing
           the number of features rendered and the panel.
 Args    : A Bio::SeqFeature::CollectionI and a Bio::Graphics::ConfiguratorI
           and optionally a Bio::Graphics::Panel.
 Status  : Public
</pre>
