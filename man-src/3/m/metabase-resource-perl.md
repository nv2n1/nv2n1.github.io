---
title: "Metabase::Resource::perl(3)"
name: "metabase-resource-perl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-resource-perl/"
description: "Metabase::Resource::perl – class for Metabase resources under the perl scheme"
---

<p>Metabase::Resource::perl – class for Metabase resources under the perl scheme</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resource = Metabase::Resource-&gt;new(
    'perl:///commit/8c576062',
  );
  my $resource_meta = $resource-&gt;metadata;
  my $typemap       = $resource-&gt;metadata_types;</code></pre><h2>DESCRIPTION</h2>
<p>Generates resource metadata for resources of the scheme 'perl'.</p>
<p>The Metabase::Resource::perl class supports the following sub-type(s).</p> <h3>commit</h3>
<pre>  my $resource = Metabase::Resource-&gt;new(
    'perl:///commit/8c576062',
  );
</pre>
<p>For the example above, the resource metadata structure would contain the following elements:</p>

<pre>  scheme       =&gt; perl
  type         =&gt; commit
  sha1         =&gt; 8c576062
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
