---
title: "CPANPLUS::Internals::Report(3)"
name: "cpanplus-internals-report"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-report/"
description: "CPANPLUS::Internals::Report – internals for sending test reports"
---

<p>CPANPLUS::Internals::Report – internals for sending test reports</p> <h2>SYNOPSIS</h2>
<pre><code>  ### enable test reporting
  $cb-&gt;configure_object-&gt;set_conf( cpantest =&gt; 1 );
  ### set custom mx host, shouldn't normally be needed
  $cb-&gt;configure_object-&gt;set_conf( cpantest_mx =&gt; 'smtp.example.com' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides all the functionality to send test reports to &quot;http://testers.cpan.org&quot; using the &quot;Test::Reporter&quot; module.</p>
<p>All methods will be called automatically if you have &quot;CPANPLUS&quot; configured to enable test reporting (see the &quot;SYNOPSIS&quot;).</p> <h2>METHODS</h2> <h3>$bool = $cb-&gt;_have_query_report_modules</h3>
<p>This function checks if all the required modules are here for querying reports. It returns true and loads them if they are, or returns false otherwise.</p> <h3>$bool = $cb-&gt;_have_send_report_modules</h3>
<p>This function checks if all the required modules are here for sending reports. It returns true and loads them if they are, or returns false otherwise.</p> <h3>@list = $cb-&gt;_query_report( module =&gt; $modobj, [all_versions =&gt; BOOL, verbose =&gt; BOOL] )</h3>
<p>This function queries the CPAN testers database at <i>http://testers.cpan.org/</i> for test results of specified module objects, module names or distributions.</p>
<p>The optional argument &quot;all_versions&quot; controls whether all versions of a given distribution should be grabbed. It defaults to false (fetching only reports for the current version).</p>
<p>Returns the a list with the following data structures (for CPANPLUS version 0.042) on success, or false on failure. The contents of the data structure depends on what <i>http://testers.cpan.org</i> returns, but generally looks like this:</p>

<pre>          {
            'grade' =&gt; 'PASS',
            'dist' =&gt; 'CPANPLUS-0.042',
            'platform' =&gt; 'i686-pld-linux-thread-multi'
            'details' =&gt; 'http://nntp.x.perl.org/group/perl.cpan.testers/98316'
            ...
          },
          {
            'grade' =&gt; 'PASS',
            'dist' =&gt; 'CPANPLUS-0.042',
            'platform' =&gt; 'i686-linux-thread-multi'
            'details' =&gt; 'http://nntp.x.perl.org/group/perl.cpan.testers/99416'
            ...
          },
          {
            'grade' =&gt; 'FAIL',
            'dist' =&gt; 'CPANPLUS-0.042',
            'platform' =&gt; 'cygwin-multi-64int',
            'details' =&gt; 'http://nntp.x.perl.org/group/perl.cpan.testers/99371'
            ...
          },
          {
            'grade' =&gt; 'FAIL',
            'dist' =&gt; 'CPANPLUS-0.042',
            'platform' =&gt; 'i586-linux',
            'details' =&gt; 'http://nntp.x.perl.org/group/perl.cpan.testers/99396'
            ...
          },
</pre>
<p>The status of the test can be one of the following: UNKNOWN, PASS, FAIL or NA (not applicable).</p> <h3>$bool = $cb-&gt;_send_report( module =&gt; $modobj, buffer =&gt; $make_output, failed =&gt; BOOL, [save =&gt; BOOL, address =&gt; $email_to, verbose =&gt; BOOL, force =&gt; BOOL]);</h3>
<p>This function sends a testers report to &quot;cpan-testers@perl.org&quot; for a particular distribution. It returns true on success, and false on failure.</p>
<p>It takes the following options:</p>
<dl> 
<dt>module</dt> 
<dd>The module object of this particular distribution</dd> 
<dt>buffer</dt> 
<dd>The output buffer from the 'make/make test' process</dd> 
<dt>failed</dt> 
<dd>Boolean indicating if the 'make/make test' went wrong</dd> 
<dt>save</dt> 
<dd>Boolean indicating if the report should be saved locally instead of mailed out. If provided, this function will return the location the report was saved to, rather than a simple boolean 'TRUE'. <p>Defaults to false.</p> </dd> 
<dt>address</dt> 
<dd>The email address to mail the report for. You should never need to override this, but it might be useful for debugging purposes. <p>Defaults to &quot;cpan-testers@perl.org&quot;.</p> </dd> 
<dt>verbose</dt> 
<dd>Boolean indicating on whether or not to be verbose. <p>Defaults to your configuration settings</p> </dd> 
<dt>force</dt> 
<dd>Boolean indicating whether to force the sending, even if the max amount of reports for fails have already been reached, or if you may already have sent it before. <p>Defaults to your configuration settings</p> </dd>
</dl>
