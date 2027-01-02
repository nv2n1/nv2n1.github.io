---
title: "Bio::DB::GFF::Adaptor::dbi::caching_handle(3)"
name: "bio-db-gff-adaptor-dbi-caching_handle"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-dbi-caching_handle/"
description: "Bio::DB::GFF::Adaptor::dbi::caching_handle – Cache for database handles"
---

<p>Bio::DB::GFF::Adaptor::dbi::caching_handle -- Cache for database handles</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::GFF::Adaptor::dbi::caching_handle;
 $db  = Bio::DB::GFF::Adaptor::dbi::caching_handle-&gt;new('dbi:mysql:test');
 $sth = $db-&gt;prepare('select * from foo');
 @h   = $sth-&gt;fetch_rowarray;
 $sth-&gt;finish</code></pre><h2>DESCRIPTION</h2>
<p>This module handles a pool of database handles. It was motivated by the MYSQL driver's {mysql_use_result} attribute, which dramatically improves query speed and memory usage, but forbids additional query statements from being evaluated while an existing one is in use.</p>
<p>This module is a plug-in replacement for vanilla DBI. It automatically activates the {mysql_use_result} attribute for the mysql driver, but avoids problems with multiple active statement handlers by creating new database handles as needed.</p> <h2>USAGE</h2>
<p>The object constructor is Bio::DB::GFF::Adaptor::dbi::caching_handle-&gt;<b>new()</b>. This is called like DBI-&gt;<b>connect()</b> and takes the same arguments. The returned object looks and acts like a conventional database handle.</p>
<p>In addition to all the standard DBI handle methods, this package adds the following:</p> <h3>dbi_quote</h3>
<pre> Title   : dbi_quote
 Usage   : $string = $db-&gt;dbi_quote($sql,@args)
 Function: perform bind variable substitution
 Returns : query string
 Args    : the query string and bind arguments
 Status  : public
</pre>
<p>This method replaces the bind variable &quot;?&quot; in a SQL statement with appropriately quoted bind arguments. It is used internally to handle drivers that don't support argument binding.</p> <h3>do_query</h3>
<pre> Title   : do_query
 Usage   : $sth = $db-&gt;do_query($query,@args)
 Function: perform a DBI query
 Returns : a statement handler
 Args    : query string and list of bind arguments
 Status  : Public
</pre>
<p>This method performs a DBI <b>prepare()</b> and <b>execute()</b>, returning a statement handle. You will typically call <b>fetch()</b> of <b>fetchrow_array()</b> on the statement handle. The parsed statement handle is cached for later use.</p> <h3>debug</h3>
<pre> Title   : debug
 Usage   : $debug = $db-&gt;debug([$debug])
 Function: activate debugging messages
 Returns : current state of flag
 Args    : optional new setting of flag
 Status  : public
</pre> <h3>attribute</h3>
<pre> Title   : attribute
 Usage   : $value = $db-&gt;attribute(AttributeName , [$newvalue])
 Function: get/set DBI::db handle attribute
 Returns : current state of the attribute
 Args    : name of the attribute and optional new setting of attribute
 Status  : public
  Under Bio::DB::GFF::Adaptor::dbi::caching_handle the DBI::db
  attributes that are usually set using hashref calls are unavailable.
  Use attribute() instead.  For example, instead of:
    $dbh-&gt;{AutoCommit} = 0;
  use
    $dbh-&gt;attribute(AutoCommit=&gt;0);
</pre> <h2>BUGS</h2>
<p>Report to the author.</p> <h2>SEE ALSO</h2>
<p>DBI, Bio::DB::GFF, bioperl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
