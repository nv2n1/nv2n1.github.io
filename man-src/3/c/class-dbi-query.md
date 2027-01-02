---
title: "Class::DBI::Query(3)"
name: "class-dbi-query"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-query/"
description: "Class::DBI::Query – Deprecated SQL manager for Class::DBI"
---

<p>Class::DBI::Query – Deprecated SQL manager for Class::DBI</p> <h2>SYNOPSIS</h2>
<pre><code>        my $sth = Class::DBI::Query
                -&gt;new({ 
                        owner =&gt; $class, 
                        sqlname =&gt; $type, 
                        essential =&gt; \@columns, 
                        where_columns =&gt; \@where_cols,
                })
                -&gt;run($val);</code></pre><h2>DESCRIPTION</h2>
<p>This abstracts away many of the details of the Class::DBI underlying SQL mechanism. For the most part you probably don't want to be interfacing directly with this.</p>
<p>The underlying mechanisms are not yet stable, and are subject to change at any time.</p> <h2>OPTIONS</h2>
<p>A Query can have many options set before executing. Most can either be passed as an option to <b>new()</b>, or set later if you are building the query up dynamically:</p> <h3>owner</h3>
<p>The Class::DBI subclass that 'owns' this query. In the vast majority of cases a query will return objects - the owner is the class of which instances will be returned.</p> <h3>sqlname</h3>
<p>This should be the name of a query set up using set_sql.</p> <h3>where_clause</h3>
<p>This is the raw SQL that will substituted into the 'WHERE %s' in your query. If you have multiple %s's in your query then you should supply a listref of where_clauses. This SQL can include placeholders, which will be used when you call <b>run()</b>.</p> <h3>essential</h3>
<p>When retrieving rows from the database that match the WHERE clause of the query, these are the columns that we fetch back and pre-load the resulting objects with. By default this is the Essential column group of the owner class.</p> <h2>METHODS</h2> <h3><b>where()</b></h3>
<pre>        $query-&gt;where($match, @columns);
</pre>
<p>This will extend your 'WHERE' clause by adding a 'AND $column = ?' (or whatever $match is, isntead of &quot;=&quot;) for each column passed. If you have multiple WHERE clauses this will extend the last one.</p>
