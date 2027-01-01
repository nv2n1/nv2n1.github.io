---
title: "CPANPLUS::Module::Fake(3)"
name: "cpanplus-module-fake"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-module-fake/"
description: "CPANPLUS::Module::Fake – fake module object for internal use"
---

<p>CPANPLUS::Module::Fake – fake module object for internal use</p> <h2>SYNOPSIS</h2>
<pre><code>    my $obj = CPANPLUS::Module::Fake-&gt;new(
                module  =&gt; 'Foo',
                path    =&gt; 'ftp/path/to/foo',
                author  =&gt; CPANPLUS::Module::Author::Fake-&gt;new,
                package =&gt; 'fake-1.1.tgz',
                _id     =&gt; $cpan-&gt;_id,
            );</code></pre><h2>DESCRIPTION</h2>
<p>A class for creating fake module objects, for shortcut use internally by CPANPLUS.</p>
<p>Inherits from &quot;CPANPLUS::Module&quot;.</p> <h2>METHODS</h2> <h3>new( module =&gt; $mod, path =&gt; $path, package =&gt; $pkg, [_id =&gt; DIGIT] )</h3>
<p>Creates a dummy module object from the above parameters. It can take more options (same as &quot;CPANPLUS::Module-&gt;new&quot; but the above are required.</p>
