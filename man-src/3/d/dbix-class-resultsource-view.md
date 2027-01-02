---
title: "DBIx::Class::ResultSource::View(3)"
name: "dbix-class-resultsource-view"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsource-view/"
description: "DBIx::Class::ResultSource::View – ResultSource object representing a view"
---

<p>DBIx::Class::ResultSource::View – ResultSource object representing a view</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Schema::Result::Year2000CDs;
  use base qw/DBIx::Class::Core/;
  __PACKAGE__-&gt;table_class('DBIx::Class::ResultSource::View');
  __PACKAGE__-&gt;table('year2000cds');
  __PACKAGE__-&gt;result_source_instance-&gt;is_virtual(1);
  __PACKAGE__-&gt;result_source_instance-&gt;view_definition(
      "SELECT cdid, artist, title FROM cd WHERE year ='2000'"
  );
  __PACKAGE__-&gt;add_columns(
    'cdid' =&gt; {
      data_type =&gt; 'integer',
      is_auto_increment =&gt; 1,
    },
    'artist' =&gt; {
      data_type =&gt; 'integer',
    },
    'title' =&gt; {
      data_type =&gt; 'varchar',
      size      =&gt; 100,
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>View object that inherits from DBIx::Class::ResultSource</p>
<p>This class extends ResultSource to add basic view support.</p>
<p>A view has a &quot;view_definition&quot;, which contains a SQL query. The query can only have parameters if &quot;is_virtual&quot; is set to true. It may contain JOINs, sub selects and any other SQL your database supports.</p>
<p>View definition SQL is deployed to your database on &quot;deploy&quot; in DBIx::Class::Schema unless you set &quot;is_virtual&quot; to true.</p>
<p>Deploying the view does <b>not</b> translate it between different database syntaxes, so be careful what you write in your view SQL.</p>
<p>Virtual views (&quot;is_virtual&quot; true), are assumed to not exist in your database as a real view. The &quot;view_definition&quot; in this case replaces the view name in a FROM clause in a subselect.</p> <h2>EXAMPLES</h2>
<p>Having created the MyApp::Schema::Year2000CDs schema as shown in the SYNOPSIS above, you can then:</p>

<pre>  $2000_cds = $schema-&gt;resultset('Year2000CDs')
                     -&gt;search()
                     -&gt;all();
  $count    = $schema-&gt;resultset('Year2000CDs')
                     -&gt;search()
                     -&gt;count();
</pre>
<p>If you modified the schema to include a placeholder</p>

<pre>  __PACKAGE__-&gt;result_source_instance-&gt;view_definition(
      &quot;SELECT cdid, artist, title FROM cd WHERE year = ?&quot;
  );
</pre>
<p>and ensuring you have is_virtual set to true:</p>

<pre>  __PACKAGE__-&gt;result_source_instance-&gt;is_virtual(1);
</pre>
<p>You could now say:</p>

<pre>  $2001_cds = $schema-&gt;resultset('Year2000CDs')
                     -&gt;search({}, { bind =&gt; [2001] })
                     -&gt;all();
  $count    = $schema-&gt;resultset('Year2000CDs')
                     -&gt;search({}, { bind =&gt; [2001] })
                     -&gt;count();
</pre> <h2>SQL EXAMPLES</h2>
<dl> 
<dt>is_virtual set to false</dt> 
<dd> <pre>  $schema-&gt;resultset('Year2000CDs')-&gt;all();
  SELECT cdid, artist, title FROM year2000cds me
    </pre> </dd> 
<dt>is_virtual set to true</dt> 
<dd> <pre>  $schema-&gt;resultset('Year2000CDs')-&gt;all();
  SELECT cdid, artist, title FROM
    (SELECT cdid, artist, title FROM cd WHERE year ='2000') me
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>is_virtual</h3>
<pre>  __PACKAGE__-&gt;result_source_instance-&gt;is_virtual(1);
</pre>
<p>Set to true for a virtual view, false or unset for a real database-based view.</p> <h3>view_definition</h3>
<pre>  __PACKAGE__-&gt;result_source_instance-&gt;view_definition(
      &quot;SELECT cdid, artist, title FROM cd WHERE year ='2000'&quot;
      );
</pre>
<p>An SQL query for your view. Will not be translated across database syntaxes.</p> <h3>deploy_depends_on</h3>
<pre>  __PACKAGE__-&gt;result_source_instance-&gt;deploy_depends_on(
      [&quot;MyApp::Schema::Result::Year&quot;,&quot;MyApp::Schema::Result::CD&quot;]
      );
</pre>
<p>Specify the views (and only the views) that this view depends on. Pass this an array reference of fully qualified result classes.</p> <h2>OVERRIDDEN METHODS</h2> <h3>from</h3>
<p>Returns the FROM entry for the table (i.e. the view name) or the SQL as a subselect if this is a virtual view.</p> <h2>OTHER METHODS</h2> <h3>new</h3>
<p>The constructor.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
