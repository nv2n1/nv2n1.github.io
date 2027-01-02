---
title: "SReview::Template::Synfig(3)"
name: "sreview-template-synfig"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-template-synfig/"
description: "SReview::Template::Synfig – module to process a Synfig template into a PNG file"
---

<p>SReview::Template::Synfig – module to process a Synfig template into a PNG file</p> <h2>SYNOPSIS</h2>
<pre><code>  use SReview::Template::Synfig qw/process_template/;
  use SReview::Talk;
  use SReview::Config::Common;
  my $talk = SReview::Talk-&gt;new(talkid =&gt; ...);
  my $config = SReview::Config::Common::setup();
  process_template($input_svg_template, $output_png_filename, $talk, $config);
  # now a PNG file is written to $output_png_filename</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SReview::Template::Synfig&quot; uses SReview::Template to process an input file into a templated Synfig file, and then runs synfig over it to convert the templated Synfig file to a PNG file at the given location.</p>
<p>The input file can either be a file on the local file system, or it can be an HTTP or HTTPS URL (in which case the template at that location will first be downloaded, transparently).</p> <h2>CONFIGURATION</h2>
<p>This module checks the following configuration values:</p> <h3>workdir</h3>
<p>The location for temporary files that the module needs.</p>
