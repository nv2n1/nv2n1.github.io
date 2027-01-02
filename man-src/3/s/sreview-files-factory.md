---
title: "SReview::Files::Factory(3)"
name: "sreview-files-factory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-files-factory/"
description: "SReview::Files::Factory"
---

<p>SReview::Files::Factory</p> <h2>SYNOPSIS</h2>
<pre><code>  my $config = SReview::Config::Common::setup();
  my $collection = SReview::Files::Factory-&gt;create("input", $config-&gt;get("inputglob"), $config);
  my $contents = $collection-&gt;children;
  NAME:
  foreach my $name(@$contents) {
        next NAME if($name-&gt;is_collection);
        print $name-&gt;url . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by SReview to abstract access to files.</p>
<p>The &quot;Factory&quot; class contains an implementation for direct (i.e., through the filesystem) access to files. Alternative implementations exist for other access methods (through HTTP, S3, SSH, etc.) as separate modules.</p> <h2>METHODS</h2> <h3>create</h3>
<p>Factory method to create an object for a specific collection.</p>
<p>Takes two positional arguments: the first is the name of the collection; the second is the &quot;relname&quot; of the collection.</p>
<p>If the name is &quot;input&quot;, the &quot;relname&quot; argument is passed as the &quot;globpattern&quot; property for the newly-created collection. In all other cases, the &quot;relname&quot; is passed as the &quot;baseurl&quot;.</p>
<p>Returns a new SReview::Files::Collection::Base object.</p> <h2>AUTHOR</h2>
<p>Wouter Verhelst &lt;w@uter.be&gt;</p>
