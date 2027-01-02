---
title: "DBIx::Simple::Comparison(3)"
name: "dbix-simple-comparison"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-simple-comparison/"
description: "DBIx::Simple::Comparison – DBIx::Simple in DBI jargon"
---

<p>DBIx::Simple::Comparison – DBIx::Simple in DBI jargon</p> <h2>DESCRIPTION</h2>
<p>This is just a simple and <b>inaccurate</b> overview of what DBI things the DBIx::Simple things represent, or the other way around.</p>
<p>This document can be useful to find the foo equivalent of bar.</p>
<p>&quot;?&quot; means that DBI doesn't have an equivalent or that I couldn't find one.</p>
<p>&quot;=&quot; means that DBIx::Simple provides a direct wrapper to the DBI function.</p>
<p>&quot;~&quot; means that DBIx::Simple's method does more or less the same, but usually in a more high level way: context sensitive, combining things, automatically taking care of something.</p>
<p>Note that DBIx::Simple is a wrapper around DBI. It is not &quot;better&quot; than DBI. In fact, DBIx::Simple cannot work without DBI.</p>
<p>Using DBI directly is always faster than using DBIx::Simple's equivalents. (For the computer, that is. For you, DBIx::Simple is supposed to be faster.)</p> <h3>Classes, common names</h3>
<pre> use DBI       ~  use DBIx::Simple
 $DBI::errstr  =  DBIx::Simple-&gt;error
 DBI::db       ~  DBIx::Simple
 $dbh          ~  $db
 $dbh-&gt;errstr  =  $db-&gt;error
 connect       ~  connect
 connect       ~  new
 DBI::st       ~  DBIx::Simple::Result
 &lt;undef&gt;       ~  DBIx::Simple::Dummy
 $sth          ~  $result
</pre> <h3>Queries</h3>
<p>DBI</p>

<pre> my $sth = $dbh-&gt;prepare_cached($query);
 $sth-&gt;execute(@values);
</pre>
<p>~ DBIx::Simple</p>

<pre> my $result = $db-&gt;query($query, $values);
</pre> <h3>Results</h3>
<pre> DBI                          DBIx::Simple
 bind_columns              ~  bind
 fetchrow_arrayref/fetch   =  fetch
 fetchrow_array            ~  list
 *1                        ~  flat
 [@{fetchrow_arrayref}]    =  array
 fetchall_arrayref         ~  arrays
 fetchrow_hashref() *2*3   =  hash
 fetchall_arrayref({}) *4  ~  hashes
 fetchall_hashref *2       =  map_hashes
 ?                         ?  map_arrays
 fetchall_hashref(1) *2    =  map
 $sth-&gt;{NAME_lc/NAME}      =  $result-&gt;columns
</pre>
<p>*1 There's no fetch variant, but you can do &quot;{ @{ $dbh-&gt;selectcol_arrayref('SELECT ...', { Slice =&gt; [] }) } }&quot;.</p>
<p>*2 To receive the keys (column names) lowercased, use &quot;$db-&gt;{FetchHashKeyName} = 'NAME_lc'&quot;. DBIx::Simple lower cases them by default.</p>
<p>*3 Or supply an argument, 'NAME_lc'.</p>
<p>*4 No, arrayref isn't a typo. When supplied an empty hash reference, DBI's fetchall_arrayref actually returns hashrefs. This DBI method does not support lower casing of keys, DBIx::Simple does.</p> <h3>Direct access</h3>
<pre> DBI                 DBIx::Simple
 $dbh             =  $db-&gt;dbh
 $sth-&gt;{$foo}     =  $result-&gt;attr($foo)
 func             =  func
 begin_work       =  begin_work
 commit           =  commit
 rollback         =  rollback
 last_insert_id   =  last_insert_id
 rows             =  rows
 disconnect       ~  disconnect
 finish           ~  finish
</pre> <h3>DBIx::Simple specific (?)</h3>
<pre> keep_statements
 lc_columns
 iquery (via SQL::Interp)
 select, insert, update, delete (via SQL::Abstract)
 abstract (via SQL::Abstract)
 flat
 hashes
 map_arrays
 map
</pre> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@cpan.org&gt; &lt;http://juerd.nl/&gt;</p> <h2>SEE ALSO</h2>
<p>DBI, DBIx::Simple</p>
