---
title: "Test::TempDir::Factory(3)"
name: "test-tempdir-factory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tempdir-factory/"
description: "Test::TempDir::Factory – A factory for creating Test::TempDir::Handle objects"
---

<p>Test::TempDir::Factory – A factory for creating Test::TempDir::Handle objects</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = Test::TempDir::Factory-&gt;new;
    my $d = $f-&gt;create;
    $d-&gt;empty;
    # ...
    $d-&gt;cleanup</code></pre><h2>DESCRIPTION</h2>
<p>This class creates Test::TempDir::Handle objects with the right &quot;dir&quot; parameter, creating directories, and handling fallback logic.</p> <h2>ATTRIBUTES</h2> <h3>&quot;lock&quot;</h3>
<p>No longer used.</p> <h3>&quot;lock_opts&quot;</h3>
<p>No longer used.</p>
<p>Defaults to &quot;NONBLOCKING&quot;</p> <h3>&quot;lock_attempts&quot;</h3>
<p>No longer used.</p>
<p>Defaults to 2.</p> <h3>&quot;dir_name&quot;</h3>
<p>The directory under &quot;t_dir&quot; to use.</p>
<p>Defaults to &quot;tmp&quot;</p> <h3>&quot;t_dir&quot;</h3>
<p>Defaults to &quot;t&quot;</p> <h3>&quot;use_subdir&quot;</h3>
<p>Whether to always use a temporary subdirectory under the temporary root.</p>
<p>This means that with a &quot;success&quot; cleanup policy all failures are retained.</p>
<p>When disabled, &quot;t/tmp&quot; will be used directly as &quot;temp_root&quot;.</p>
<p>Defaults to true.</p> <h3>&quot;subdir_template&quot;</h3>
<p>The template to pass to &quot;tempdir&quot;. Defaults to &quot;File::Temp::TEMPXXX&quot;.</p> <h3>&quot;handle_class&quot;</h3>
<p>Defaults to Test::TempDir::Handle.</p> <h3>&quot;verbose&quot;</h3>
<p>Whether or not to &quot;carp&quot; diagnostics when falling back.</p>
<p>If you subclass this factory and add a &quot;logger&quot; method a la MooseX::Logger then this parameter is ignored and all messages will be &quot;warn&quot;ed on the logger.</p> <h2>METHODS</h2> <h3>&quot;create&quot;</h3>
<p>Create a Test::TempDir::Handle object with a proper &quot;dir&quot; attribute.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-TempDir&gt; (or bug-Test-TempDir@rt.cpan.org &lt;mailto:bug-Test-TempDir@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2006 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
