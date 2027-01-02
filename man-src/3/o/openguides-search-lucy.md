---
title: "OpenGuides::Search::Lucy(3)"
name: "openguides-search-lucy"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-search-lucy/"
description: "OpenGuides::Search::Lucy – Run Lucy-backed text searches for OpenGuides."
---

<p>OpenGuides::Search::Lucy – Run Lucy-backed text searches for OpenGuides.</p> <h2>DESCRIPTION</h2>
<p>Does search stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpenGuides::Config;
  use OpenGuides::Search::Lucy;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $search = OpenGuides::Search::Lucy-&gt;new( config =&gt; $config );
  $search-&gt;run_text_search( search_string =&gt; "wombat defenestration" );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
  my $search = OpenGuides::Search::Lucy-&gt;new( config =&gt; $config );
    </pre> </dd> 
<dt><b>run_text_search</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
  my $search = OpenGuides::Search::Lucy-&gt;new( config =&gt; $config );
  $search-&gt;run_text_search( search_string =&gt; &quot;wombat defenestration&quot; );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>The OpenGuides distribution is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>OpenGuides</p>
