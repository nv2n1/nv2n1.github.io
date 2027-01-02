---
title: "SReview::Template::SVG(3)"
name: "sreview-template-svg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-template-svg/"
description: "SReview::Template::SVG – module to process an SVG template into a PNG file"
---

<p>SReview::Template::SVG – module to process an SVG template into a PNG file</p> <h2>SYNOPSIS</h2>
<pre><code>  use SReview::Template::SVG qw/process_template/;
  use SReview::Talk;
  use SReview::Config::Common;
  my $talk = SReview::Talk-&gt;new(talkid =&gt; ...);
  my $config = SReview::Config::Common::setup();
  process_template($input_svg_template, $output_png_filename, $talk, $config);
  # now a PNG file is written to $output_png_filename</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SReview::Template::SVG&quot; uses SReview::Template to process an input file into a templated SVG file, and then runs inkscape over it to convert the templated SVG file to a PNG file at the given location.</p>
<p>The input file can either be a file on the local file system, or it can be an HTTP or HTTPS URL (in which case the template at that location will first be downloaded, transparently).</p> <h2>TEMPLATE TAGS</h2>
<p>In addition to the Mojo::Template syntax on $talk that SReview::Template provides, &quot;SReview::Template::SVG&quot; also passes the these regexvars to SReview::Template (for more information, see SReview::Template):</p>
<dl> 
<dt>@SPEAKERS@</dt> 
<dd>The value of &quot;$talk-&gt;speakers&quot;</dd> 
<dt>@ROOM@</dt> 
<dd>The value of &quot;$talk-&gt;room&quot;</dd> 
<dt>@TITLE@</dt> 
<dd>The value of &quot;$talk&gt;title&quot;</dd> 
<dt>@SUBTITLE@</dt> 
<dd>The value of &quot;$talk&gt;subtitle&quot;</dd> 
<dt>@DATE@</dt> 
<dd>The value of &quot;$talk&gt;date&quot;</dd> 
<dt>@APOLOGY@</dt> 
<dd>The value of &quot;$talk&gt;apology&quot;</dd>
</dl>
<p>Note that all these values are XML-escaped first.</p> <h2>CONFIGURATION</h2>
<p>This module checks the following configuration values:</p> <h3>command_tune</h3>
<p>If the value &quot;inkscape&quot; in this hash is set to &quot;0.9&quot;, then the &quot;inkscape&quot; command is invoked with command-line parameters for Inkscape version 0.9 or below. In all other cases, command-line parameters for Inkscape version 1.0 or above are used instead.</p> <h3>workdir</h3>
<p>The location for temporary files that the module needs.</p>
