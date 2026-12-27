---
title: "DBI::ProfileDumper::Apache(3)"
name: "dbi-profiledumper-apache"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-profiledumper-apache/"
description: "DBI::ProfileDumper::Apache – capture DBI profiling data from Apache/mod_perl"
---

<p>DBI::ProfileDumper::Apache – capture DBI profiling data from Apache/mod_perl</p> <h2>SYNOPSIS</h2>
<p>Add this line to your httpd.conf:</p><pre><code>  PerlSetEnv DBI_PROFILE 2/DBI::ProfileDumper::Apache
(If you're using mod_perl2, see "When using mod_perl2" for some additional notes.)</code></pre><p>Then restart your server. Access the code you wish to test using a web browser, then shutdown your server. This will create a set of dbi.prof.* files in your Apache log directory.</p><p>Get a profiling report with dbiprof:</p><pre><code>  dbiprof /path/to/your/apache/logs/dbi.prof.*</code></pre><p>When you're ready to perform another profiling run, delete the old files and start again.</p><h2>DESCRIPTION</h2>
<p>This module interfaces DBI::ProfileDumper to Apache/mod_perl. Using this module you can collect profiling data from mod_perl applications. It works by creating a DBI::ProfileDumper data file for each Apache process. These files are created in your Apache log directory. You can then use the dbiprof utility to analyze the profile files.</p> <h2>USAGE</h2> <h3>LOADING THE MODULE</h3>
<p>The easiest way to use this module is just to set the DBI_PROFILE environment variable in your <i>httpd.conf</i>:</p>

<pre>  PerlSetEnv DBI_PROFILE 2/DBI::ProfileDumper::Apache
</pre>
<p>The DBI will look after loading and using the module when the first DBI handle is created.</p>
<p>It's also possible to use this module by setting the Profile attribute of any DBI handle:</p>

<pre>  $dbh-&gt;{Profile} = &quot;2/DBI::ProfileDumper::Apache&quot;;
</pre>
<p>See DBI::ProfileDumper for more possibilities, and DBI::Profile for full details of the DBI's profiling mechanism.</p> <h3>WRITING PROFILE DATA</h3>
<p>The profile data files will be written to your Apache log directory by default.</p>
<p>The user that the httpd processes run as will need write access to the directory. So, for example, if you're running the child httpds as user 'nobody' and using chronolog to write to the logs directory, then you'll need to change the default.</p>
<p>You can change the destination directory either by specifying a &quot;Dir&quot; value when creating the profile (like &quot;File&quot; in the DBI::ProfileDumper docs), or you can use the &quot;DBI_PROFILE_APACHE_LOG_DIR&quot; env var to change that. For example:</p>

<pre>  PerlSetEnv DBI_PROFILE_APACHE_LOG_DIR /server_root/logs
</pre>
<p><i>When using mod_perl2</i></p>
<p>Under mod_perl2 you'll need to either set the &quot;DBI_PROFILE_APACHE_LOG_DIR&quot; env var, or enable the mod_perl2 &quot;GlobalRequest&quot; option, like this:</p>

<pre>  PerlOptions +GlobalRequest
</pre>
<p>to the global config section you're about test with DBI::ProfileDumper::Apache. If you don't do one of those then you'll see messages in your error_log similar to:</p>

<pre>  DBI::ProfileDumper::Apache on_destroy failed: Global $r object is not available. Set:
    PerlOptions +GlobalRequest in httpd.conf at ..../DBI/ProfileDumper/Apache.pm line 144
</pre>
<p><i>Naming the files</i></p>
<p>The default file name is inherited from DBI::ProfileDumper via the <b>filename()</b> method, but DBI::ProfileDumper::Apache appends the parent pid and the current pid, separated by dots, to that name.</p>
<p><i>Silencing the log</i></p>
<p>By default a message is written to STDERR (i.e., the apache error_log file) when <b>flush_to_disk()</b> is called (either explicitly, or implicitly via DESTROY).</p>
<p>That's usually very useful. If you don't want the log message you can silence it by setting the &quot;Quiet&quot; attribute true.</p>

<pre>  PerlSetEnv DBI_PROFILE 2/DBI::ProfileDumper::Apache/Quiet:1
  $dbh-&gt;{Profile} = &quot;!Statement/DBI::ProfileDumper/Quiet:1&quot;;
  $dbh-&gt;{Profile} = DBI::ProfileDumper-&gt;new(
      Path =&gt; [ '!Statement' ]
      Quiet =&gt; 1
  );
</pre> <h3>GATHERING PROFILE DATA</h3>
<p>Once you have the module loaded, use your application as you normally would. Stop the webserver when your tests are complete. Profile data files will be produced when Apache exits and you'll see something like this in your error_log:</p>

<pre>  DBI::ProfileDumper::Apache writing to /usr/local/apache/logs/dbi.prof.2604.2619
</pre>
<p>Now you can use dbiprof to examine the data:</p>

<pre>  dbiprof /usr/local/apache/logs/dbi.prof.2604.*
</pre>
<p>By passing dbiprof a list of all generated files, dbiprof will automatically merge them into one result set. You can also pass dbiprof sorting and querying options, see dbiprof for details.</p> <h3>CLEANING UP</h3>
<p>Once you've made some code changes, you're ready to start again. First, delete the old profile data files:</p>

<pre>  rm /usr/local/apache/logs/dbi.prof.*
</pre>
<p>Then restart your server and get back to work.</p> <h2>OTHER ISSUES</h2> <h3>Memory usage</h3>
<p>DBI::Profile can use a lot of memory for very active applications because it collects profiling data in memory for each distinct query run. Calling flush_to_disk() will write the current data to disk and free the memory it's using. For example:</p>

<pre>  $dbh-&gt;{Profile}-&gt;flush_to_disk() if $dbh-&gt;{Profile};
</pre>
<p>or, rather than flush every time, you could flush less often:</p>

<pre>  $dbh-&gt;{Profile}-&gt;flush_to_disk()
    if $dbh-&gt;{Profile} and ++$i % 100;
</pre> <h2>AUTHOR</h2>
<p>Sam Tregar &lt;sam@tregar.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2002 Sam Tregar</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5 itself.</p>
