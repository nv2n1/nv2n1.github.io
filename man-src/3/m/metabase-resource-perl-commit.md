---
title: "Metabase::Resource::perl::commit(3)"
name: "metabase-resource-perl-commit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-resource-perl-commit/"
description: "Metabase::Resource::perl::commit – class for Metabase resources about perl commits"
---

<p>Metabase::Resource::perl::commit – class for Metabase resources about perl commits</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resource = Metabase::Resource-&gt;new(
    'perl:///commit/8c576062',
  );
  my $resource_meta = $resource-&gt;metadata;
  my $typemap       = $resource-&gt;metadata_types;
  my $url = $self-&gt;full_url;</code></pre><h2>DESCRIPTION</h2>
<p>Generates resource metadata for resources of the scheme 'perl:///commit'.</p>

<pre>  my $resource = Metabase::Resource-&gt;new(
    'perl:///commit/8c576062',
  );
</pre>
<p>For the example above, the resource metadata structure would contain the following elements:</p>

<pre>  scheme       =&gt; perl
  type         =&gt; commit
  sha1         =&gt; 8c576062
</pre> <h2>METHODS</h2> <h3>full_url</h3>
<pre>  my $url = $self-&gt;full_url($host);
</pre>
<p>Returns an ordinary HTTP URL to the resource. If $host is not given, it defaults to the official master Perl repository at &lt;http://perl5.git.perl.org&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
