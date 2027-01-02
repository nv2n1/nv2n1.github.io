---
title: "Test::TempDir::Handle(3)"
name: "test-tempdir-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tempdir-handle/"
description: "Test::TempDir::Handle – A handle for managing a temporary directory root"
---

<p>Test::TempDir::Handle – A handle for managing a temporary directory root</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::TempDir::Handle;
    my $h = Test::TempDir::Handle-&gt;new( dir =&gt; dir("t/tmp") );
    $h-&gt;empty;
    # ...
    $h-&gt;cleanup; # will delete on success by default</code></pre><h2>DESCRIPTION</h2>
<p>This class manages a temporary directory.</p> <h2>ATTRIBUTES</h2> <h3>&quot;dir&quot;</h3>
<p>The Path::Class::Dir that is being managed.</p> <h3>&quot;lock&quot;</h3>
<p>No longer used.</p> <h3>&quot;cleanup_policy&quot;</h3>
<p>One of &quot;success&quot;, &quot;always&quot; or &quot;never&quot;.</p>
<p>&quot;success&quot; means that &quot;cleanup&quot; deletes only if &quot;test_builder&quot; says the tests have passed.</p> <h3>&quot;test_builder&quot;</h3>
<p>The Test::Builder singleton.</p> <h2>METHODS</h2> <h3>&quot;empty&quot;</h3>
<p>Cleans out the directory but doesn't delete it.</p> <h3>&quot;delete&quot;</h3>
<p>Cleans out the directory and removes it.</p> <h3>&quot;cleanup&quot;</h3>
<p>Calls &quot;delete&quot; if the &quot;cleanup_policy&quot; dictates to do so.</p>
<p>This is normally called automatically at destruction.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-TempDir&gt; (or bug-Test-TempDir@rt.cpan.org &lt;mailto:bug-Test-TempDir@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2006 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
