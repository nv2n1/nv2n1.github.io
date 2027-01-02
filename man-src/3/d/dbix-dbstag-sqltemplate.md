---
title: "DBIx::DBStag::SQLTemplate(3)"
name: "dbix-dbstag-sqltemplate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbstag-sqltemplate/"
description: "DBIx::DBStag::SQLTemplate – A template represents a canned query that can be parameterized."
---

<pre>  DBIx::DBStag::SQLTemplate - A Template for an SQL query
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # find template by name
  $template = $dbh-&gt;find_template("mydb-personq");
  # execute this template, filling in the 'name' attribute
  $xml = $dbh-&gt;selectall_xml(-template=&gt;$template, 
                             -bind=&gt;{name =&gt; "fred"});</code></pre><h2>DESCRIPTION</h2>
<p>A template represents a canned query that can be parameterized.</p>
<p>Templates are collected in directories (in future it will be possible to store them in files or in the db itself).</p>
<p>To tell DBStag where your templates are, you should set:</p>

<pre>  setenv DBSTAG_TEMPLATE_DIRS &quot;$HOME/mytemplates:/data/bioconf/templates&quot;
</pre>
<p>Your templates should end with the suffix <b>.stg</b>, otherwise they will not be picked up</p>
<p>You can name templates any way you like, but the standard way is to use 2 or 3 fields</p>

<pre>  SCHEMA-OBJECT
</pre>
<p>or</p>

<pre>  SCHEMA-OBJECT-QUALIFIERS
</pre>
<p>(with underscores used within fields)</p>
<p>A template file should contain at minimum some SQL; for example:</p>
<dl> 
<dt>Example template 1</dt> 
<dd> <pre>  SELECT 
               studio.*,
               movie.*,
               star.*
  FROM
               studio NATURAL JOIN 
               movie NATURAL JOIN
               movie_to_star NATURAL JOIN
               star
  WHERE
               [movie.genre = &amp;genre&amp;] [star.lastname = &amp;lastname&amp;]
  USE NESTING (set(studio(movie(star))))
    </pre> <p>That's all! However, there are ways to make your template more useful</p> </dd> 
<dt>Example template 2</dt> 
<dd> <pre>  :SELECT 
               studio.*,
               movie.*,
               star.*
  :FROM
               studio NATURAL JOIN 
               movie NATURAL JOIN
               movie_to_star NATURAL JOIN
               star
  :WHERE
               [movie.genre = &amp;genre&amp;] [star.lastname = &amp;lastname&amp;]
  :USE NESTING (set(studio(movie(star))))
  //
  schema: movie
  desc: query for fetching movies
    </pre> <p>By including <b>:</b> at the beginning it makes it easier for parsers to assemble SQL (this is not necessary for DBStag however)</p> <p>After the // you can add tag: value data.</p> <p>You should set <b>schema:</b> if you want the template to be available to users of a db that conforms to that schema</p> </dd>
</dl> <h3>GETTING A TEMPLATE</h3>
<p>The DBIx::DBStag object gives various methods for fetching templates by name, by database or by schema</p> <h3>VARIABLES</h3>
<p>WHERE clause variables in the template look like this</p>

<pre>  &amp;foo&amp;
</pre>
<p>variables are bound at query time</p>

<pre>  my $set = $dbh-&gt;selectall_stag(-template=&gt;$t,
                                 -bind=&gt;[&quot;bar&quot;]);
</pre>
<p>or</p>

<pre>  my $set = $dbh-&gt;selectall_stag(-template=&gt;$t,
                                 -bind=&gt;{foo=&gt;&quot;bar&quot;});
</pre>
<p>If the former is chosen, variables are bound from the bind list as they are found</p> <h3>OPTIONAL BLOCKS</h3>
<pre>  WHERE [ foo = &amp;foo&amp; ]
</pre>
<p>If foo is not bound then the part between the square brackets is left out</p>
<p>Multiple option blocks are <b>AND</b>ed together</p>
<p>An option block need not contain a variable - if it contains no <b>&amp;variable&amp;</b> name it is automatically <b>AND</b>ed</p> <h3>BINDING OPERATORS</h3>
<p>The operator can be bound at query time too</p>

<pre>  WHERE [ foo =&gt; &amp;foo&amp; ]
</pre>
<p>Will become either</p>

<pre>  WHERE foo = ?
</pre>
<p>or</p>

<pre>  WHERE foo LIKE ?
</pre>
<p>or</p>

<pre>  WHERE foo IN (f0, f1, ..., fn)
</pre>
<p>Depending on whether foo contains the % character, or if foo is bound to an ARRAY</p> <h2>METHODS</h2> <h3>name</h3>
<pre>  Usage   - $name = $template-&gt;name
  Returns - str
  Args    -
</pre>
<p>every template has a name that (should) uniquely identify it</p> <h3>desc</h3>
<pre>  Usage   - $desc = $template-&gt;desc
  Returns - str
  Args    -
</pre>
<p>templates have optional descriptions</p> <h3>get_varnames</h3>
<pre>  Usage   - $varnames = $template-&gt;get_varnames
  Returns - listref of strs
  Args    -
</pre>
<p>Returns the names of all variable used in this template</p> <h2>WEBSITE</h2>
<p>&lt;http://stag.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Chris Mungall &lt;<i>cjm@fruitfly.org</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Chris Mungall</p>
<p>This module is free software. You may distribute this module under the same terms as perl itself</p>
