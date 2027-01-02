---
title: "Metabase::User::Secret(3)"
name: "metabase-user-secret"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metabase-user-secret/"
description: "Metabase::User::Secret – Metabase fact for user shared authentication secret"
---

<p>Metabase::User::Secret – Metabase fact for user shared authentication secret</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>  my $secret = Metabase::User::Secret-&gt;new(
    resource =&gt; 'metabase:user:B66C7662-1D34-11DE-A668-0DF08D1878C0',
    content  =&gt; 'aixuZuo8',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This fact is a simple string, storing the shared secret that will be used to authenticate user during fact submission.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Metabase-Fact&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
