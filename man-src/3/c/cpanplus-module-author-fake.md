---
title: "CPANPLUS::Module::Author::Fake(3)"
name: "cpanplus-module-author-fake"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-module-author-fake/"
description: "CPANPLUS::Module::Author::Fake – dummy author object for CPANPLUS"
---

<p>CPANPLUS::Module::Author::Fake – dummy author object for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    my $auth = CPANPLUS::Module::Author::Fake-&gt;new(
                    author  =&gt; 'Foo Bar',
                    email   =&gt; 'luser@foo.com',
                    cpanid  =&gt; 'FOO',
                    _id     =&gt; $cpan-&gt;id,
                );</code></pre><h2>DESCRIPTION</h2>
<p>A class for creating fake author objects, for shortcut use internally by CPANPLUS.</p>
<p>Inherits from &quot;CPANPLUS::Module::Author&quot;.</p> <h2>METHODS</h2> <h3>new( _id =&gt; DIGIT )</h3>
<p>Creates a dummy author object. It can take the same options as &quot;CPANPLUS::Module::Author-&gt;new&quot;, but will fill in default ones if none are provided. Only the _id key is required.</p>
