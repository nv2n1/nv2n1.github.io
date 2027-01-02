---
title: "CPAN::SQLite::META(3)"
name: "cpan-sqlite-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-meta/"
description: "CPAN::SQLite::META – helper module for CPAN.pm integration"
---

<p>CPAN::SQLite::META – helper module for CPAN.pm integration</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module has no direct public interface, but is intended as a helper module for use of CPAN::SQLite within the CPAN.pm module. A new object is created as</p>

<pre>  my $obj = CPAN::SQLite::META-&gt;new($CPAN::META);
</pre>
<p>where $CPAN::META comes from CPAN.pm. There are then two main methods available.</p>
<dl> 
<dt>&quot;set&quot;</dt> 
<dd>This is used as  <pre>   $obj-&gt;set($class, $id);
    </pre> <p>where $class is one of &quot;CPAN::Author&quot;, &quot;CPAN::Module&quot;, or &quot;CPAN::Distribution&quot;, and $id is the id CPAN.pm uses to identify the class. The method searches the &quot;CPAN::SQLite&quot; database by name using the appropriate &quot;author&quot;, &quot;dist&quot;, or &quot;module&quot; mode, and if a result is found, calls</p>  <pre>    $CPAN::META-&gt;instance(
                         $class =&gt; $id
                         )-&gt;set(
                          %attributes
                         );
    </pre> <p>to register an instance of this class within &quot;CPAN.pm&quot;.</p> </dd> 
<dt>&quot;ssearch&quot;</dt> 
<dd>This is used as  <pre>   $obj-&gt;search($class, $id);
    </pre> <p>where $class is one of &quot;CPAN::Author&quot;, &quot;CPAN::Module&quot;, or &quot;CPAN::Distribution&quot;, and $id is the id CPAN.pm uses to identify the class. The method searches the &quot;CPAN::SQLite&quot; database by &quot;query&quot; using the appropriate &quot;author&quot;, &quot;dist&quot;, or &quot;module&quot; mode, and if results are found, calls</p>  <pre>    $CPAN::META-&gt;instance(
                         $class =&gt; $id
                         )-&gt;set(
                          %attributes
                         );
    </pre> <p>for each match to register an instance of this class within &quot;CPAN.pm&quot;.</p> </dd>
</dl>
<p>The attributes set within &quot;$CPAN::META-&quot;instance&gt; depend on the particular class.</p>
<dl> 
<dt>author</dt> 
<dd>The attributes are  <pre>       'FULLNAME' =&gt; $results-&gt;{fullname},
       'EMAIL' =&gt; $results-&gt;{email},
    </pre> <p>where $results are the results returned from &quot;CPAN::SQLite&quot;.</p> </dd> 
<dt>module</dt> 
<dd>The attributes are  <pre>        'description' =&gt; $results-&gt;{mod_abs},
        'userid' =&gt; $results-&gt;{cpanid},
        'CPAN_VERSION' =&gt; $results-&gt;{mod_vers},
        'CPAN_FILE' =&gt; $results-&gt;{download},
        'CPAN_USERID' =&gt; $results-&gt;{cpanid},
    </pre> <p>where $results are the results returned from &quot;CPAN::SQLite&quot;.</p> </dd> 
<dt>dist</dt> 
<dd>The attributes are  <pre>       'DESCRIPTION' =&gt; $results-&gt;{dist_abs},
       'CPAN_USERID' =&gt; $results-&gt;{cpanid},
       'CPAN_VERSION' =&gt; $results-&gt;{dist_vers},
    </pre> <p>As well, a &quot;CONTAINSMODS&quot; key to $CPAN::META is added, this being a hash reference whose keys are the modules contained within the distribution.</p> </dd>
</dl>
<p>There is also a method available &quot;reload&quot;, which rebuilds the database. It can be used as</p>

<pre>   $obj-&gt;reload(force =&gt; 1, time =&gt; $time);
</pre>
<p>The &quot;time&quot; option (which, if not passed in, will default to the current time) will be used to compare the current time to the mtime of the database file; if they differ by more than one day, the database will be rebuilt. The &lt;force&gt; option, if given, will force a rebuilding of the database regardless of the time difference.</p>
