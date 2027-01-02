---
title: "CPAN::SQLite::Search(3)"
name: "cpan-sqlite-search"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-search/"
description: "CPAN::SQLite::Search – perform queries on the database"
---

<p>CPAN::SQLite::Search – perform queries on the database</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>SYNOPSIS</h2>
<pre><code>  my $max_results = 200;
  my $query = CPAN::SQLite::Search-&gt;new(db_dir =&gt; $db_dir,
                                        db_name =&gt; $db_name,
                                        max_results =&gt; $max_results);
  $query-&gt;query(mode =&gt; 'module', name =&gt; 'Net::FTP');
  my $results = $query-&gt;{results};</code></pre><h2>CONSTRUCTING THE QUERY</h2>
<p>This module queries the database via various types of queries and returns the results for subsequent display. The &quot;CPAN::SQLite::Search&quot; object is created via the &quot;new&quot; method as</p>

<pre>  my $query = CPAN::SQLite::Search-&gt;new(db_dir =&gt; $db_dir,
                                        db_name =&gt; $db_name,
                                        max_results =&gt; $max_results);
</pre>
<p>which takes as arguments</p>
<ul> <li>db_dir =&gt; $db_dir <p>This is the directory where the database file is stored. This is optional if the &quot;CPAN&quot; option is given.</p> </li> <li>CPAN =&gt; $CPAN <p>This option specifies the &quot;cpan_home&quot; directory of an already configured CPAN.pm, which is where the database file will be stored if &quot;db_dir&quot; is not given.</p> </li> <li>max_results =&gt; $max_results <p>This is the maximum value used to limit the number of results returned under a user query. If not specified, a value contained within &quot;CPAN::SQLite::Search&quot; will be used.</p> </li>
</ul>
<p>A basic query then is constructed as</p>

<pre>   $query-&gt;query(mode =&gt; $mode, $type =&gt; $value);
</pre>
<p>with the results available as</p>

<pre>   my $results = $query-&gt;{results}
</pre>
<p>There are three basic modes:</p>
<ul> <li>module <p>This is for information on modules.</p> </li> <li>dist <p>This is for information on distributions.</p> </li> <li>author <p>This is for information on CPAN authors or cpanids.</p> </li>
</ul> <h3>&quot;module&quot;, &quot;dist&quot;, and &quot;author&quot; modes</h3>
<p>For a mode of &quot;module&quot;, &quot;dist&quot;, and &quot;author&quot;, there are four basic options to be used for the &quot;$type =&gt; $value&quot; option:</p>
<ul> <li>query =&gt; $query_term <p>This will search through module names, distribution names, or CPAN author names and ids (for &quot;module&quot;, &quot;dist&quot;, and &quot;author&quot; modes respectively). The results are case insensitive, and Perl regular expressions for the $query_term are recognized.</p> </li> <li>name =&gt; $name <p>This will report exact matches (in a case sensitive manner) for the module name, distribution name, or CPAN author id, for &quot;module&quot;, &quot;dist&quot;, and &quot;author&quot; modes respectively.</p> </li> <li>id =&gt; $id <p>This will look up information on the primary key according to the mode specified. This is more for internal use, to help speed up queries; using this &quot;publically&quot; is probably not a good idea, as the ids may change over the course of time.</p> </li>
</ul> <h2>RESULTS</h2>
<p>After making the query, the results can be accessed through</p>

<pre>  my $results = $query-&gt;{results};
</pre>
<p>No results either can mean no matches were found, or else an error in making the query resulted (in which case, a brief error message is contained in &quot;$query-&gt;{error}&quot;). Assuming there are results, what is returned depends on the mode and on the type of query. See CPAN::SQLite::Populate for a description of the fields in the various tables listed below - these fields are used as the keys of the hash references that arise.</p> <h3>&quot;author&quot; mode</h3>
<ul> <li>&quot;name&quot; or &quot;id&quot; query <p>This returns the &quot;auth_id&quot;, &quot;cpanid&quot;, &quot;email&quot;, and &quot;fullname&quot; of the &quot;auths&quot; table. As well, an array reference &quot;$results-&gt;{dists}&quot; is returned representing all distributions associated with that &quot;cpanid&quot; - each member of the array reference is a hash reference describing the &quot;dist_id&quot;, &quot;dist_name&quot;, &quot;dist_abs&quot;, &quot;dist_vers&quot;, and &quot;dist_file&quot; fields in the &quot;dists&quot; table. An additional entry, &quot;download&quot;, is supplied, which can be used as &quot;$CPAN/authors/id/$download&quot; to specify the url of the distribution.</p> </li> <li>&quot;query&quot; query <p>If this results in more than one match, an array reference is returned, each member of which is a hash reference containing the &quot;auth_id&quot;, &quot;cpanid&quot;, and &quot;fullname&quot; fields. If there is only one result found, a &quot;name&quot; query based on the matched &quot;cpanid&quot; is performed.</p> </li>
</ul> <h3>&quot;module&quot; mode</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;name&quot; or &quot;id&quot; query <p>This returns the &quot;mod_id&quot;, &quot;mod_name&quot;, &quot;mod_abs&quot;, &quot;mod_vers&quot;, &quot;dist_id&quot;, &quot;dist_name&quot;, &quot;dist_file&quot;, &quot;auth_id&quot;, &quot;cpanid&quot;, &quot;fullname&quot;, and &quot;email&quot; of the &quot;auths&quot;, &quot;mods&quot;, and &quot;dists&quot; tables. As well, the following entries may be present.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;download&quot; <p>This can be used as &quot;$CPAN/authors/id/$download&quot; to specify the url of the distribution.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>&quot;query&quot; query <p>If this results in more than one match, an array reference is returned, each member of which is a hash reference containing the &quot;mod_id&quot;, &quot;mod_name&quot;, &quot;mod_abs&quot;, &quot;mod_abs&quot;, &quot;dist_vers&quot;, &quot;dist_abs&quot;, &quot;auth_id&quot;, &quot;cpanid&quot;, &quot;dist_id&quot;, &quot;dist_name&quot;, and &quot;dist_file&quot;. As well, a &quot;download&quot; field which can be used as &quot;$CPAN/authors/id/$download&quot; to specify the url of the distribution is provided. If there is only one result found, a &quot;name&quot; query based on the matched &quot;mod_name&quot; is performed.</p> </dd>
</dl> <h3>&quot;dist&quot; mode</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;name&quot; or &quot;id&quot; query <p>This returns the &quot;dist_id&quot;, &quot;dist_name&quot;, &quot;dist_abs&quot;, &quot;dist_vers&quot;, &quot;dist_file&quot;, &quot;size&quot;, &quot;birth&quot;, &quot;auth_id&quot;, &quot;cpanid&quot;, and &quot;fullname&quot; of the &quot;auths&quot;, &quot;mods&quot;, and &quot;dists&quot; tables. As well, the following entries may be present.</p> </dd>
</dl> <ul> <li>&quot;download&quot; <p>This can be used as &quot;$CPAN/authors/id/$download&quot; to specify the url of the distribution.</p> </li> <li>&quot;mods&quot; <p>This is an array reference containing information on the modules present. Each entry is a hash reference containing the &quot;mod_id&quot;, &quot;mod_name&quot;, &quot;mod_abs&quot;, and &quot;mod_vers&quot; fields for the module.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;query&quot; query <p>If this results in more than one match, an array reference is returned, each member of which is a hash reference containing the &quot;dist_id&quot;, &quot;dist_name&quot;, &quot;dist_abs&quot;, &quot;dist_file&quot;, and &quot;cpanid&quot; fields. As well, a &quot;download&quot; field which can be used as &quot;$CPAN/authors/id/$download&quot; to specify the url of the distribution is provided. If there is only one result found, a &quot;name&quot; query based on the matched &quot;dist_name&quot; is performed.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Populate.</p> <h2>AUTHORS</h2>
<p>Randy Kobes (passed away on September 18, 2010)</p>
<p>Serguei Trouchelle &lt;stro@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006,2008 by Randy Kobes &lt;r.kobes@uwinnipeg.ca&gt;.</p>
<p>Copyright 2011-2013 by Serguei Trouchelle &lt;stro@cpan.org&gt;.</p>
<p>Use and redistribution are under the same terms as Perl itself.</p>
