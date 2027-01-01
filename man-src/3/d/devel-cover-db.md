---
title: "Devel::Cover::DB(3)"
name: "devel-cover-db"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-db/"
description: "Devel::Cover::DB – Code coverage metrics for Perl"
---

<p>Devel::Cover::DB – Code coverage metrics for Perl</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Cover::DB;
 my $db = Devel::Cover::DB-&gt;new(db =&gt; "my_coverage_db");
 $db-&gt;print_summary([$file1, $file2], ["statement", "pod"]);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to a database of code coverage information.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $db = Devel::Cover::DB-&gt;new(db =&gt; &quot;my_coverage_db&quot;);
</pre>
<p>Constructs the DB from the specified database.</p> <h3>cover</h3>
<pre> my $cover = $db-&gt;cover;
</pre>
<p>Returns a Devel::Cover::DB::Cover object. From here all the coverage data may be accessed.</p>

<pre> my $cover = $db-&gt;cover;
 for my $file ($cover-&gt;items) {
     print &quot;$file\n&quot;;
     my $f = $cover-&gt;file($file);
     for my $criterion ($f-&gt;items) {
         print &quot;  $criterion\n&quot;;
         my $c = $f-&gt;criterion($criterion);
         for my $location ($c-&gt;items) {
             my $l = $c-&gt;location($location);
             print &quot;    $location @$l\n&quot;;
         }
     }
 }
</pre>
<p>Data for different criteria will be in different formats, so that will need special handling. This is not yet documented so your best bet for now is to look at some of the simpler reports and/or the source.</p>
<p>The methods in the above example are actually aliases for methods in Devel::Cover::DB::Base (the base class for all Devel::Cover::DB::* classes):</p>
<ul> <li>Devel::Cover::DB::Base-&gt;values <p>Aliased to Devel::Cover::DB::Cover-&gt;files, Devel::Cover::DB::File-&gt;criteria, Devel::Cover::DB::Criterion-&gt;locations, and Devel::Cover::DB::Location-&gt;data</p> </li> <li>Devel::Cover::DB::Base-&gt;get <p>Aliased to Devel::Cover::DB::Cover-&gt;file, Devel::Cover::DB::File-&gt;criterion, Devel::Cover::DB::Criterion-&gt;location, and Devel::Cover::DB::Location-&gt;datum</p> </li>
</ul>
<p>Instead of calling $file-&gt;criterion(&quot;x&quot;) you can also call $file-&gt;x.</p> <h3>is_valid</h3>
<pre> my $valid = $db-&gt;is_valid;
</pre>
<p>Returns true if $db is valid (or looks valid, the function is too lax).</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
 Devel::Cover::DB::Base
 Devel::Cover::DB::Cover
 Devel::Cover::DB::File
 Devel::Cover::DB::Criterion
 Devel::Cover::DB::Location
</pre> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
