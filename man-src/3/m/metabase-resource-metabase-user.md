---
title: "Metabase::Resource::metabase::user(3)"
name: "metabase-resource-metabase-user"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-resource-metabase-user/"
description: "Metabase::Resource::metabase::user – class for Metabase user profiles"
---

<p>Metabase::Resource::metabase::user – class for Metabase user profiles</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  my $resource = Metabase::Resource-&gt;new(
    "metabase:user:B66C7662-1D34-11DE-A668-0DF08D1878C0"
  );
  my $resource_meta = $resource-&gt;metadata;
  my $typemap       = $resource-&gt;metadata_types;
  my $user_id = $resource-&gt;guid;</code></pre><h2>DESCRIPTION</h2>
<p>This resource is for a Metabase user. (I.e. corresponding to the GUID of a Metabase::User::Profile.) For the example above, the resource metadata structure would contain the following elements:</p>

<pre>  scheme       =&gt; metabase
  type         =&gt; user
  guid         =&gt; b66c7662-1d34-11de-a668-0df08d1878c0
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
