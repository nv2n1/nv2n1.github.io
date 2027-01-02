---
title: "MooX::Singleton(3)"
name: "moox-singleton"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-singleton/"
description: "MooX::Singleton – turn your Moo class into singleton"
---

<p>MooX::Singleton – turn your Moo class into singleton</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moo;
    with 'MooX::Singleton';
    package main;
    my $instance = MyApp-&gt;instance(@optional_init_args);
    my $same = MyApp-&gt;instance;</code></pre><h2>DESCRIPTION</h2>
<p>Role::Tiny role that provides &quot;instance&quot; method turning your object into singleton.</p> <h2>METHODS</h2> <h3>instance</h3>
<pre>    my $singleton = MyApp-&gt;instance(@args1);
    my $same = MyApp-&gt;instance;
    # @args2 are ignored
    my $above = MyApp-&gt;instance(@args2);
</pre>
<p>Creates a new object initialized with arguments provided and then returns it.</p>
<p>NOTE: Subsequent calls to &quot;instance&quot; will return the singleton instance ignoring any arguments. This is different from MooseX::Singleton which does not allow any arguments.</p> <h2>AUTHOR</h2>
<p>Alex J. G. BurzyXski &lt;ajgb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Alex J. G. BurzyXski &lt;ajgb@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
