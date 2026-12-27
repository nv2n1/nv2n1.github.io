---
title: "DBI::ProfileDumper(3)"
name: "dbi-profiledumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-profiledumper/"
description: "DBI::ProfileDumper – profile DBI usage and output data to a file"
---

<p>DBI::ProfileDumper – profile DBI usage and output data to a file</p> <h2>SYNOPSIS</h2>
<p>To profile an existing program using DBI::ProfileDumper, set the DBI_PROFILE environment variable and run your program as usual. For example, using bash:</p><pre><code>  DBI_PROFILE=2/DBI::ProfileDumper program.pl</code></pre><p>Then analyze the generated file (dbi.prof) with dbiprof:</p><pre><code>  dbiprof</code></pre><p>You can also activate DBI::ProfileDumper from within your code:</p><pre><code>  use DBI;
  # profile with default path (2) and output file (dbi.prof)
  $dbh-&gt;{Profile} = "!Statement/DBI::ProfileDumper";
  # same thing, spelled out
  $dbh-&gt;{Profile} = "!Statement/DBI::ProfileDumper/File:dbi.prof";
  # another way to say it
  use DBI::ProfileDumper;
  $dbh-&gt;{Profile} = DBI::ProfileDumper-&gt;new(
                        Path =&gt; [ '!Statement' ],
                        File =&gt; 'dbi.prof' );
  # using a custom path
  $dbh-&gt;{Profile} = DBI::ProfileDumper-&gt;new(
      Path =&gt; [ "foo", "bar" ],
      File =&gt; 'dbi.prof',
  );</code></pre><h2>DESCRIPTION</h2>
<p>DBI::ProfileDumper is a subclass of DBI::Profile which dumps profile data to disk instead of printing a summary to your screen. You can then use dbiprof to analyze the data in a number of interesting ways, or you can roll your own analysis using DBI::ProfileData.</p>
<p><b>NOTE:</b> For Apache/mod_perl applications, use DBI::ProfileDumper::Apache.</p> <h2>USAGE</h2>
<p>One way to use this module is just to enable it in your $dbh:</p>

<pre>  $dbh-&gt;{Profile} = &quot;1/DBI::ProfileDumper&quot;;
</pre>
<p>This will write out profile data by statement into a file called <i>dbi.prof</i>. If you want to modify either of these properties, you can construct the DBI::ProfileDumper object yourself:</p>

<pre>  use DBI::ProfileDumper;
  $dbh-&gt;{Profile} = DBI::ProfileDumper-&gt;new(
      Path =&gt; [ '!Statement' ],
      File =&gt; 'dbi.prof'
  );
</pre>
<p>The &quot;Path&quot; option takes the same values as in DBI::Profile. The &quot;File&quot; option gives the name of the file where results will be collected. If it already exists it will be overwritten.</p>
<p>You can also activate this module by setting the DBI_PROFILE environment variable:</p>

<pre>  $ENV{DBI_PROFILE} = &quot;!Statement/DBI::ProfileDumper&quot;;
</pre>
<p>This will cause all DBI handles to share the same profiling object.</p> <h2>METHODS</h2>
<p>The following methods are available to be called using the profile object. You can get access to the profile object from the Profile key in any DBI handle:</p>

<pre>  my $profile = $dbh-&gt;{Profile};
</pre> <h3>flush_to_disk</h3>
<pre>  $profile-&gt;flush_to_disk()
</pre>
<p>Flushes all collected profile data to disk and empties the Data hash. Returns the filename written to. If no profile data has been collected then the file is not written and <b>flush_to_disk()</b> returns undef.</p>
<p>The file is locked while it's being written. A process 'consuming' the files while they're being written to, should rename the file first, then lock it, then read it, then close and delete it. The &quot;DeleteFiles&quot; option to DBI::ProfileData does the right thing.</p>
<p>This method may be called multiple times during a program run.</p> <h3>empty</h3>
<pre>  $profile-&gt;empty()
</pre>
<p>Clears the Data hash without writing to disk.</p> <h3>filename</h3>
<pre>  $filename = $profile-&gt;filename();
</pre>
<p>Get or set the filename.</p>
<p>The filename can be specified as a CODE reference, in which case the referenced code should return the filename to be used. The code will be called with the profile object as its first argument.</p> <h2>DATA FORMAT</h2>
<p>The data format written by DBI::ProfileDumper starts with a header containing the version number of the module used to generate it. Then a block of variable declarations describes the profile. After two newlines, the profile data forms the body of the file. For example:</p>

<pre>  DBI::ProfileDumper 2.003762
  Path = [ '!Statement', '!MethodName' ]
  Program = t/42profile_data.t
  + 1 SELECT name FROM users WHERE id = ?
  + 2 prepare
  = 1 0.0312958955764771 0.000490069389343262 0.000176072120666504 0.00140702724456787 1023115819.83019 1023115819.86576
  + 2 execute
  1 0.0312958955764771 0.000490069389343262 0.000176072120666504 0.00140702724456787 1023115819.83019 1023115819.86576
  + 2 fetchrow_hashref
  = 1 0.0312958955764771 0.000490069389343262 0.000176072120666504 0.00140702724456787 1023115819.83019 1023115819.86576
  + 1 UPDATE users SET name = ? WHERE id = ?
  + 2 prepare
  = 1 0.0312958955764771 0.000490069389343262 0.000176072120666504 0.00140702724456787 1023115819.83019 1023115819.86576
  + 2 execute
  = 1 0.0312958955764771 0.000490069389343262 0.000176072120666504 0.00140702724456787 1023115819.83019 1023115819.86576
</pre>
<p>The lines beginning with &quot;+&quot; signs signify keys. The number after the &quot;+&quot; sign shows the nesting level of the key. Lines beginning with &quot;=&quot; are the actual profile data, in the same order as in DBI::Profile.</p>
<p>Note that the same path may be present multiple times in the data file since format() may be called more than once. When read by DBI::ProfileData the data points will be merged to produce a single data set for each distinct path.</p>
<p>The key strings are transformed in three ways. First, all backslashes are doubled. Then all newlines and carriage-returns are transformed into &quot;\n&quot; and &quot;\r&quot; respectively. Finally, any NULL bytes (&quot;\0&quot;) are entirely removed. When DBI::ProfileData reads the file the first two transformations will be reversed, but NULL bytes will not be restored.</p> <h2>AUTHOR</h2>
<p>Sam Tregar &lt;sam@tregar.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2002 Sam Tregar</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
