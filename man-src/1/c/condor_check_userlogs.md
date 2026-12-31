---

title: "condor_check_userlogs(1)"
name: "condor_check_userlogs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_check_userlogs/"
description: "condor_check_userlogs – HTCondor Manual"
---

<p>condor_check_userlogs – HTCondor Manual</p>
<p>Check job event log files for errors</p>

 <h2>SYNOPSIS</h2>
<pre><code>condor_check_userlogs UserLogFile1 [UserLogFile2 ...UserLogFileN ]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_check_userlogs</i> is a program for checking a job event log or a set of job event logs for errors. Output includes an indication that no errors were found within a log file, or a list of errors such as an execute or terminate event without a corresponding submit event, or multiple terminated events for the same job.</p>
<p><i>condor_check_userlogs</i> is especially useful for debugging <i>condor_dagman</i> problems. If <i>condor_dagman</i> reports an error it is often useful to run <i>condor_check_userlogs</i> on the relevant log files.</p> <h2>EXIT STATUS</h2>
<p><i>condor_check_userlogs</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
