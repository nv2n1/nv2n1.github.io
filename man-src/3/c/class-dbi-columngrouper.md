---
title: "Class::DBI::ColumnGrouper(3)"
name: "class-dbi-columngrouper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-columngrouper/"
description: "Class::DBI::ColumnGrouper – Columns and Column Groups"
---

<p>Class::DBI::ColumnGrouper – Columns and Column Groups</p> <h2>SYNOPSIS</h2>
<pre><code>        my $colg = Class::DBI::ColumnGrouper-&gt;new;
           $colg-&gt;add_group(People =&gt; qw/star director producer/);
        my @cols = $colg-&gt;group_cols($group);
        my @all            = $colg-&gt;all_columns;
        my @pri_col        = $colg-&gt;primary;
        my @essential_cols = $colg-&gt;essential;</code></pre><h2>DESCRIPTION</h2>
<p>Each Class::DBI class maintains a list of its columns as class data. This provides an interface to that. You probably don't want to be dealing with this directly.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $colg = Class::DBI::ColumnGrouper-&gt;new;
</pre>
<p>A new blank ColumnnGrouper object.</p> <h3>clone</h3>
<pre>        my $colg2 = $colg-&gt;clone;
</pre>
<p>Clone an existing ColumnGrouper.</p> <h3>add_column / find_column</h3>
<pre>        $colg-&gt;add_column($name);
        my Class::DBI::Column $col = $colg-&gt;find_column($name);
</pre>
<p>Add or return a Column object for the given column name.</p> <h3>add_group</h3>
<pre>        $colg-&gt;add_group(People =&gt; qw/star director producer/);
</pre>
<p>This adds a list of columns as a column group.</p> <h3>group_cols / groups_for</h3>
<pre>        my @colg = $cols-&gt;group_cols($group);
        my @groups = $cols-&gt;groups_for(@cols);
</pre>
<p>This returns a list of all columns which are in the given group, or the groups a given column is in.</p> <h3>columns_in</h3>
<pre>        my @cols = $colg-&gt;columns_in(@groups);
</pre>
<p>This returns a list of all columns which are in the given groups.</p> <h3>all_columns</h3>
<pre>        my @all = $colg-&gt;all_columns;
</pre>
<p>This returns a list of all the real columns.</p> <h3>primary</h3>
<pre>        my $pri_col = $colg-&gt;primary;
</pre>
<p>This returns a list of the columns in the Primary group.</p> <h3>essential</h3>
<pre>        my @essential_cols = $colg-&gt;essential;
</pre>
<p>This returns a list of the columns in the Essential group.</p>
