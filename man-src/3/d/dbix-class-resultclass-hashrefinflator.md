---
title: "DBIx::Class::ResultClass::HashRefInflator(3)"
name: "dbix-class-resultclass-hashrefinflator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultclass-hashrefinflator/"
description: "DBIx::Class::ResultClass::HashRefInflator – Get raw hashrefs from a resultset"
---

<p>DBIx::Class::ResultClass::HashRefInflator – Get raw hashrefs from a resultset</p> <h2>SYNOPSIS</h2>
<pre><code> use DBIx::Class::ResultClass::HashRefInflator;
 my $rs = $schema-&gt;resultset('CD');
 $rs-&gt;result_class('DBIx::Class::ResultClass::HashRefInflator');
 while (my $hashref = $rs-&gt;next) {
   ...
 }
  OR as an attribute:
 my $rs = $schema-&gt;resultset('CD')-&gt;search({}, {
   result_class =&gt; 'DBIx::Class::ResultClass::HashRefInflator',
 });
 while (my $hashref = $rs-&gt;next) {
   ...
 }</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Class is faster than older ORMs like Class::DBI but it still isn't designed primarily for speed. Sometimes you need to quickly retrieve the data from a massive resultset, while skipping the creation of fancy result objects. Specifying this class as a &quot;result_class&quot; for a resultset will change &quot;$rs-&gt;next&quot; to return a plain data hash-ref (or a list of such hash-refs if &quot;$rs-&gt;all&quot; is used).</p>
<p>There are two ways of applying this class to a resultset:</p>
<ul> <li>Specify &quot;$rs-&gt;result_class&quot; on a specific resultset to affect only that resultset (and any chained off of it); or</li> <li>Specify &quot;__PACKAGE__-&gt;result_class&quot; on your source object to force all uses of that result source to be inflated to hash-refs - this approach is not recommended.</li>
</ul> <h2>METHODS</h2> <h3>inflate_result</h3>
<p>Inflates the result and prefetched data into a hash-ref (invoked by DBIx::Class::ResultSet)</p> <h2>CAVEATS</h2>
<ul> <li>This will not work for relationships that have been prefetched. Consider the following:  <pre> my $artist = $artitsts_rs-&gt;search({}, {prefetch =&gt; 'cds' })-&gt;first;
 my $cds = $artist-&gt;cds;
 $cds-&gt;result_class('DBIx::Class::ResultClass::HashRefInflator');
 my $first = $cds-&gt;first;
    </pre> <p>$first will <b>not</b> be a hashref, it will be a normal CD row since HashRefInflator only affects resultsets at inflation time, and prefetch causes relations to be inflated when the master $artist row is inflated.</p> </li> <li>Column value inflation, e.g., using modules like DBIx::Class::InflateColumn::DateTime, is not performed. The returned hash contains the raw database values.</li>
</ul> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
