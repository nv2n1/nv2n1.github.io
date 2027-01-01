---
title: "Devel::NYTProf::Apache(3)"
name: "devel-nytprof-apache"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-nytprof-apache/"
description: "Devel::NYTProf::Apache – Profile mod_perl applications with Devel::NYTProf"
---

<p>Devel::NYTProf::Apache – Profile mod_perl applications with Devel::NYTProf</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your Apache config file with mod_perl installed
  PerlPassEnv NYTPROF
  PerlModule Devel::NYTProf::Apache</code></pre><p>If you're using virtual hosts with "PerlOptions" that include either "+Parent" or "+Clone" then see "VIRTUAL HOSTS" below.</p><h2>CAUTION</h2>
<p>Use of &quot;Devel::NYTProf::Apache&quot; is officially <b>discouraged</b>.</p>
<p>The &quot;Apache&quot; module is not exercised anywhere in Devel-NYTProf's test suite. To do so would require an Apache/mod_perl environment, which in turn would require a major redirection of developer efforts. The code may be perfectly sound -- so we're not officially deprecating it -- but it was last modified in 2010.</p>
<p>If ...</p>
<dl> 
<dt>1.</dt> 
<dd>You are an experienced user of <i>Devel-NYTProf</i>;</dd> 
<dt>2.</dt> 
<dd>you can set up a development/testing environment with Apache/mod_perl;</dd> 
<dt>3.</dt> 
<dd>can devise some tests that would demonstrate that <i>Devel::NYTProf::Apache</i> works as intended; and</dd> 
<dt>4.</dt> 
<dd>would be willing to support it as an independent CPAN distribution, then please let us know!</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This module allows mod_perl applications to be profiled using &quot;Devel::NYTProf&quot;.</p>
<p>If the NYTPROF environment variable isn't set <i>at the time</i> <i>Devel::NYTProf::Apache is loaded</i> then Devel::NYTProf::Apache will issue a warning and default it to:</p>

<pre>  file=/tmp/nytprof.$$.out:addpid=1:endatexit=1
</pre>
<p>The file actually created by NTProf will also have the process id appended to it because the &quot;addpid&quot; option is enabled by default.</p>
<p>See &quot;ENVIRONMENT VARIABLES&quot; in Devel::NYTProf for more details on the settings effected by this environment variable.</p>
<p>Try using &quot;PerlPassEnv&quot; in your httpd.conf if you can set the NYTPROF environment variable externally. Note that if you set the NYTPROF environment variable externally then the file name obviously can't include the parent process id. For example, to set stmts=0 externally, use:</p>

<pre>    NYTPROF=file=/tmp/nytprof.out:out:addpid=1:endatexit=1:stmts=0
</pre>
<p>Each profiled mod_perl process will need to have terminated cleanly before you can successfully read the profile data file. The simplest approach is to start the httpd, make some requests (e.g., 100 of the same request), then stop it and process the profile data.</p>
<p>Alternatively you could send a TERM signal to the httpd worker process to terminate that one process. The parent httpd process will start up another one for you ready for more profiling.</p> <h3>Example httpd.conf</h3>
<p>It's usually a good idea to use just one child process when profiling, which you can do by setting the &quot;MaxClients&quot; to 1 in httpd.conf.</p>
<p>Set &quot;MaxRequestsPerChild&quot; to 0 to avoid worker processes exiting and restarting during the profiling, which would split the profile data across multiple files.</p>
<p>Using an &quot;IfDefine&quot; blocks lets you leave the profile configuration in place and enable it whenever it's needed by adding &quot;-D NYTPROF&quot; to the httpd startup command line.</p>

<pre>  &lt;IfDefine NYTPROF&gt;
      MaxClients 1
      MaxRequestsPerChild 0
      PerlModule Devel::NYTProf::Apache
  &lt;/IfDefine&gt;
</pre>
<p>With that configuration you should get two profile files, one for the parent process and one for the worker.</p> <h2>VIRTUAL HOSTS</h2>
<p>If your httpd configuration includes virtual hosts with &quot;PerlOptions&quot; that include either &quot;+Parent&quot; or &quot;+Clone&quot; then mod_perl2 will create a new perl interpreter to handle requests for that virtual host. This causes some issues for profiling.</p>
<p>If &quot;Devel::NYTProf::Apache&quot; is loaded in the top-level configuration then activity in any virtual hosts that use their own perl interpreter won't be profiled. Normal virtual hosts will be profiled just fine.</p>
<p>You can profile a <i>single</i> virtual host that uses its own perl interpreter by loading &quot;Devel::NYTProf::Apache&quot; <i>inside the configuration for that virtual</i> <i>host</i>. In this case <i>do not</i> use &quot;PerlModule&quot; directive. You need to use a &quot;Perl&quot; directive instead, like this:</p>

<pre>    &lt;VirtualHost *:1234&gt;
        ...
        &lt;Perl&gt; use Devel::NYTProf::Apache; &lt;/Perl&gt;
        ...
    &lt;/VirtualHost&gt;
</pre> <h2>LIMITATIONS</h2>
<p>Profiling mod_perl on Windows is not supported because NYTProf currently doesn't support threads.</p> <h2>TROUBLESHOOTING</h2>
<p>Truncated profile: Profiles for large applications can take a while to write to the disk. Allow sufficient time after stopping apache, or check the process has actually exited, before trying to read the profile.</p>
<p>Truncated profile: The mod_perl <b>child_terminate()</b> function terminates the child without giving perl an opportunity to cleanup. Since &quot;Devel::NYTProf::Apache&quot; doesn't intercept the mod_perl <b>child_terminate()</b> function (yet) the profile will be corrupted if it's called. You're most likely to encounter this when using Apache::SizeLimit, so you may want to disable it while profiling.</p> <h2>SEE ALSO</h2>
<p>Devel::NYTProf</p> <h2>AUTHOR</h2>
<p><b>Adam Kaplan</b>, &quot;&lt;akaplan at nytimes.com&gt;&quot; <b>Tim Bunce</b>, &lt;http://blog.timbunce.org&gt; <b>Steve Peters</b>, &quot;&lt;steve at fisharerojo.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2008 by Adam Kaplan and The New York Times Company.
  Copyright (C) 2008 by Steve Peters.
  Copyright (C) 2008-2012 by Tim Bunce.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
