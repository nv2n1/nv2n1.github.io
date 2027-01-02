---
title: "Sys::Info::Base(3)"
name: "sys-info-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-base/"
description: "Sys::Info::Base – Base class for Sys::Info"
---

<p>Sys::Info::Base</p> <h2>VERSION</h2>
<p>version 0.7810</p> <h2>SYNOPSIS</h2>
<pre><code>    use parent qw(Sys::Info::Base);
    #...
    sub foo {
        my $self = shift;
        my $data = $self-&gt;slurp("/foo/bar.txt");
    }</code></pre><h2>DESCRIPTION</h2>
<p>Includes some common methods.</p> <h2>NAME</h2>
<p>Sys::Info::Base - Base class for Sys::Info</p> <h2>METHODS</h2> <h3>load_module CLASS</h3>
<p>Loads the module named with &quot;CLASS&quot;.</p> <h3>load_subclass TEMPLATE</h3>
<p>Loads the specified class via &quot;TEMPLATE&quot;:</p>

<pre>    my $class = __PACKAGE__-&gt;load_subclass('Sys::Info::Driver::%s::OS');
</pre>
<p>%s will be replaced with &quot;OSID&quot;. Apart from the template usage, it is the same as &quot;load_module&quot;.</p> <h3>trim STRING</h3>
<p>Returns the trimmed version of &quot;STRING&quot;.</p> <h3>slurp FILE</h3>
<p>Caches all contents of &quot;FILE&quot; into a scalar and then returns it.</p> <h3>read_file FILE</h3>
<p>Caches all contents of &quot;FILE&quot; into an array and then returns it.</p> <h3>date2time DATE_STRING</h3>
<p>Converts &quot;DATE_STRING&quot; into unix timestamp.</p> <h3>uname</h3>
<p>Returns a hashref built from &quot;POSIX::uname&quot;.</p> <h2>SEE ALSO</h2>
<p>Sys::Info.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
