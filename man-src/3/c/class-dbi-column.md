---
title: "Class::DBI::Column(3)"
name: "class-dbi-column"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-column/"
description: "Class::DBI::Column – A column in a table"
---

<p>Class::DBI::Column – A column in a table</p> <h2>SYNOPSIS</h2>
<pre><code>        my $column = Class::DBI::Column-&gt;new($name);
        my $name  = $column-&gt;name;
        my @groups = $column-&gt;groups;
        my $pri_col = $colg-&gt;primary;
        if ($column-&gt;in_database) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>Each Class::DBI class maintains a list of its columns as class data. This provides an interface to those columns. You probably shouldn't be dealing with this directly.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $column = Class::DBI::Column-&gt;new($column)
</pre>
<p>A new object for this column.</p>
