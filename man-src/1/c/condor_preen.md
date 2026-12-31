---

title: "condor_preen(1)"
name: "condor_preen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_preen/"
description: "remove extraneous files from HTCondor directories"
---

<p>condor_preen – HTCondor Manual</p>
<p>remove extraneous files from HTCondor directories</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_preen [-mail ] [-remove ] [-verbose ] [-debug ] [-log &lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_preen</i> examines the directories belonging to HTCondor, and removes extraneous files and directories which may be left over from HTCondor processes which terminated abnormally either due to internal errors or a system crash. The directories checked are the LOG &lt;href=&quot;../admin-manual/configuration/global.html#LOG&quot;&gt;, EXECUTE &lt;href=&quot;../admin-manual/configuration/global.html#EXECUTE&quot;&gt;, and SPOOL &lt;href=&quot;../admin-manual/configuration/global.html#SPOOL&quot;&gt; directories as defined in the HTCondor configuration files. <i>condor_preen</i> is intended to be run as user root or user condor periodically as a backup method to ensure reasonable file system cleanliness in the face of errors. This is done automatically by default by the <i>condor_master</i> daemon. It may also be explicitly invoked on an as needed basis.</p>
<p>When <i>condor_preen</i> cleans the SPOOL &lt;href=&quot;../admin-manual/configuration/global.html#SPOOL&quot;&gt; directory, it always leaves behind the files specified in the configuration variables VALID_SPOOL_FILES &lt;href=&quot;../admin-manual/configuration/preen.html#VALID_SPOOL_FILES&quot;&gt; and SYSTEM_VALID_SPOOL_FILES &lt;href=&quot;../admin-manual/configuration/preen.html#SYSTEM_VALID_SPOOL_FILES&quot;&gt;, as given by the configuration. For the LOG &lt;href=&quot;../admin-manual/configuration/global.html#LOG&quot;&gt; directory, the only files removed or reported are those listed within the configuration variable INVALID_LOG_FILES &lt;href=&quot;../admin-manual/configuration/preen.html#INVALID_LOG_FILES&quot;&gt; list. The reason for this difference is that, in general, the files in the LOG &lt;href=&quot;../admin-manual/configuration/global.html#LOG&quot;&gt; directory ought to be left alone, with few exceptions. An example of exceptions are core files. As there are new log files introduced regularly, it is less effort to specify those that ought to be removed than those that are not to be removed.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-mail</b></dt> 
<dd>Send mail to the user defined in the PREEN_ADMIN &lt;href=&quot;../admin-manual/configuration/preen.html#PREEN_ADMIN&quot;&gt; configuration variable, instead of writing to the standard output.</dd> 
<dt><b>-remove</b></dt> 
<dd>Remove the offending files and directories rather than reporting on them.</dd> 
<dt><b>-verbose</b></dt> 
<dd>List all files or directories found in the Condor directories and considered for deletion, even those which are not extraneous. This option also modifies the output produced by the <b>-debug</b> and <b>-log</b> options</dd> 
<dt><b>-debug</b></dt> 
<dd>Print extra debugging information to stderr as the command executes.</dd> 
<dt><b>-log &lt;filename&gt;</b></dt> 
<dd>Write extra debugging information to &lt;filename&gt; as the command executes.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_preen</i> will exit with a status value of 0 (zero) upon success, and it will exit with a non-zero value upon failure. An exit status of 2 indicates that <i>condor_preen</i> attempted to send email about deleted files but was unable to. This usually indicates an error in the configuration for sending email. An exit status of 1 indicates a general failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
