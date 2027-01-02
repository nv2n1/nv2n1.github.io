---
title: "CPAN::Reporter::History(3)"
name: "cpan-reporter-history"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-reporter-history/"
description: "CPAN::Reporter::History – Read or write a CPAN::Reporter history log"
---

<p>CPAN::Reporter::History – Read or write a CPAN::Reporter history log</p> <h2>VERSION</h2>
<p>version 1.2020</p> <h2>SYNOPSIS</h2>
<pre><code>     use CPAN::Reporter::History 'have_tested';
 
     @results = have_tested( dist =&gt; 'Dist-Name-1.23' );</code></pre><h2>DESCRIPTION</h2>
<p>Interface for interacting with the CPAN::Reporter history file. Most methods are private for use only within CPAN::Reporter itself. However, a public function is provided to query the history file for results.</p> <h2>USAGE</h2>
<p>The following function is available. It is not exported by default.</p> <h3>have_tested()</h3>
<pre>     # all reports for Foo-Bar-1.23
     @results = have_tested( dist =&gt; 'Foo-Bar-1.23' );
 
     # all NA reports
     @results = have_tested( grade =&gt; 'NA' );
 
     # all reports on the current Perl/platform
     @results = have_tested();
</pre>
<p>Searches the CPAN::Reporter history file for records exactly matching search criteria, given as pairs of field-names and desired values.</p>
<p>Ordinary search criteria include:</p>
<ul> <li>&quot;dist&quot; -- the distribution tarball name without any filename suffix; from a &quot;CPAN::Distribution&quot; object, this is provided by the &quot;base_id&quot; method.</li> <li>&quot;phase&quot; -- phase the report was generated during: either 'PL', 'make' or 'test'</li> <li>&quot;grade&quot; -- CPAN Testers grade: 'PASS', 'FAIL', 'NA' or 'UNKNOWN'; Also may be 'DISCARD' for any failing reports not sent due to missing prerequisites</li>
</ul>
<p>Without additional criteria, a search will be limited to the current version of Perl and the current architecture and OS version. Additional criteria may be specified explicitly or, by specifying the empty string, &quot;q{}&quot;, will match that field for <i>any</i> record.</p>

<pre>     # all reports for Foo-Bar-1.23 on any version of perl
     # on the current architecture and OS version
     @results = have_tested( dist =&gt; 'Foo-Bar-1.23', perl =&gt; q{} );
</pre>
<p>These additional criteria include:</p>
<ul> <li>&quot;perl&quot; -- perl version and possible patchlevel; this will be dotted decimal (5.6.2) starting with version 5.6, or will be numeric style as given by $] for older versions; if a patchlevel exists, it must be specified similar to &quot;5.11.0 patch 12345&quot;</li> <li>&quot;archname&quot; -- platform architecture name as given by $Config{archname}</li> <li>&quot;osvers&quot; -- operating system version as given by $Config{osvers}</li>
</ul>
<p>The function returns an array of hashes representing each test result, with all of the fields listed above.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN::Reporter</li> <li>CPAN::Reporter::FAQ</li>
</ul> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
