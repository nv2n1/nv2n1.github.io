---
title: "Class::DBI::Loader::Generic(3)"
name: "class-dbi-loader-generic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-loader-generic/"
description: "Class::DBI::Loader::Generic – Generic Class::DBI::Loader Implementation."
---

<p>Class::DBI::Loader::Generic – Generic Class::DBI::Loader Implementation.</p> <h2>SYNOPSIS</h2>
<pre><code>See Class::DBI::Loader</code></pre> <h2>METHODS</h2> <h3>new %args</h3>
<p>See the documentation for &quot;Class::DBI::Loader-&gt;new()&quot;</p>
<p><i>find_class</i></p>
<p>Returns a tables class.</p>

<pre>    my $class = $loader-&gt;find_class($table);
</pre>
<p><i>classes</i></p>
<p>Returns a sorted list of classes.</p>

<pre>    my $@classes = $loader-&gt;classes;
</pre>
<p><i>debug</i></p>
<p>Overload to enable debug messages.</p>
<p><i>tables</i></p>
<p>Returns a sorted list of tables.</p>

<pre>    my @tables = $loader-&gt;tables;
</pre> <h2>SEE ALSO</h2>
<p>Class::DBI::Loader, Class::DBI::Loader::mysql, Class::DBI::Loader::Pg, Class::DBI::Loader::SQLite</p>
