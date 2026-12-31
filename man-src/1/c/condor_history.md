---

title: "condor_history(1)"
name: "condor_history"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_history/"
description: "condor_history – HTCondor Manual"
---

<p>condor_history – HTCondor Manual</p>
<p>View historical ClassAds.</p>

 <h2>SYNOPSIS</h2>
<p>condor_history [-help]</p><p>condor_history [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_history [-debug] [-name name] [-pool hostname[:port]] [-backwards | -forwards] [-constraint] [-since jobid | expr] [-completedsince timestamp] [-scanlimit N] [-match | -limit N] [-local] [-schedd | -startd | -epochs[:d] | -transfer-history[iIoOcC] | -daemon] [-file filename] [-userlog filename] [-search path] [-dir/-directory] [-format FormatString Attribute] [-af/-autoformat[:jlhVr,tng] Attribute [Attribute ...]] [-print-format filename] [-l/-long] [-attributes Attribute[,Attribute,...]] [-xml] [-json] [-jsonl] [-wide[:N]] [-extract filename] [-no-librarian]</p><h2>DESCRIPTION</h2>
<p>Read historical ClassAds from local history files. By default read job ClassAds from the HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#HISTORY&quot;&gt; files. With the command line option <b>-name</b>, read from remote APs.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-name</b> <i>name</i></dt> 
<dd>Query the named <i>condor_schedd</i> daemon. If used with <b>-startd</b>, query the named <i>condor_startd</i> daemon.</dd> 
<dt><b>-pool</b> <i>hostname[:port]</i></dt> 
<dd>Use the <i>hostname</i> as the central manager to locate daemons to query for historical ClassAds.</dd> 
<dt><b>-backwards</b></dt> 
<dd>List ClassAds in reverse chronological order. The ClassAd most recently added to the history file is first. This is the default ordering.</dd> 
<dt><b>-forwards</b></dt> 
<dd>List ClassAds in chronological order. The ClassAd most recently added to the history file is last.</dd> 
<dt><b>-no-librarian</b></dt> 
<dd>Ignore using the <i>condor_librarian</i> record index database regardless of USING_LIBRARIAN &lt;href=&quot;../admin-manual/configuration/librarian.html#USING_LIBRARIAN&quot;&gt; being <b>True</b>.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Only display ClassAds containing the specified ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;'s.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Only display ClassAds containing the specific JobID (ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;. ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt;).</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Only display ClassAds containing the specified Owner &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Owner&quot;&gt;.</dd> 
<dt><b>-constraint</b> <i>expr</i></dt> 
<dd>Display ClassAds that satisfy the expression.</dd> 
<dt><b>-since</b> <i>jobid or expr</i></dt> 
<dd>Stop scanning when the ClassAd contains the specified JobId or when the expresion evaluates to <b>True</b>.</dd> 
<dt><b>-completedsince</b> <i>timestamp</i></dt> 
<dd>Scan until the first ClassAd that completed on or before the given unix timestamp. The argument can be any expression that evaluates to a unix timestamp. This option is equivalent to <b>-since</b> <i>'CompletionDate&lt;=time_expr'</i>.</dd> 
<dt><b>-scanlimit</b> <i>N</i></dt> 
<dd>Stop scanning when the given number of ClassAds have been read.</dd> 
<dt><b>-limit</b> <i>N</i></dt> 
<dd>Limit the number of ClassAds displayed to <i>Number</i>. Same option as <b>-match</b>.</dd> 
<dt><b>-match</b> <i>Number</i></dt> 
<dd>Limit the number of ClassAds displayed to <i>Number</i>. Same option as <b>-limit</b>.</dd> 
<dt><b>-local</b></dt> 
<dd>Read from local history files even if there is a SCHEDD_HOST &lt;href=&quot;../admin-manual/configuration/global.html#SCHEDD_HOST&quot;&gt; configured.</dd> 
<dt><b>-schedd</b></dt> 
<dd>Query for ClassAds recorded in the HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#HISTORY&quot;&gt; files. This is the default.</dd> 
<dt><b>-startd</b></dt> 
<dd>Query for ClassAds recorded in the STARTD_HISTORY &lt;href=&quot;../admin-manual/configuration/startd.html#STARTD_HISTORY&quot;&gt; rather than the Schedd's history files. Use the <i>-name</i> option to query a remote StartD.</dd> 
<dt><b>-epochs[:d]</b></dt> 
<dd>Query for ClassAds recorded in the JOB_EPOCH_HISTORY &lt;href=&quot;../admin-manual/configuration/shadow.html#JOB_EPOCH_HISTORY&quot;&gt; rather than the Schedd's default completion history file.This option may be followed by a colon character for extra functionality: <p><b>d</b> Delete job epoch files after finished reading. This option only deletes epoch files store within JOB_EPOCH_HISTORY_DIR &lt;href=&quot;../admin-manual/configuration/shadow.html#JOB_EPOCH_HISTORY_DIR&quot;&gt;, and can not be used with <b>-match</b>, <b>-limit</b>, or <b>-scanlimit</b>.</p> </dd> 
<dt><b>-transfer/-transfer-history[:iIoOcC]</b></dt> 
<dd>Query input, output, and checkpoint transfer ClassAds recorded in the JOB_EPOCH_HISTORY &lt;href=&quot;../admin-manual/configuration/shadow.html#JOB_EPOCH_HISTORY&quot;&gt;. This option may be followed by a colon to specify specific transfer types to query:</dd>
</dl> <ul> <li><b>I/i</b> Query Input transfer ClassAds.</li> <li><b>O/o</b> Query Output transfer ClassAds.</li> <li><b>C/c</b> Query Checkpoint transfer ClassAds.</li>
</ul>
<p><b>Note:</b></p> <p>This option does not have a default print format table and requires a format to be specified (i.e. <b>-long</b>, <b>-json</b>, <b>-af</b>, etc.).</p><dl> 
<dt><b>-daemon</b></dt> 
<dd>Query for ClassAds recorded in the &lt;SUBSYS&gt;_DAEMON_HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#&lt;SUBSYS&gt;_DAEMON_HISTORY&quot;&gt; <p><b>Note:</b></p> </dd>
</dl> <p>Currently only Schedd ClassAds are written into this history file.</p><dl> 
<dt><b>-file</b> <i>filename</i></dt> 
<dd>Query ClassAd records from the specified <i>filename</i>.</dd> 
<dt><b>-userlog</b> <i>filename</i></dt> 
<dd>Display HTCondor job information coming from a job event log. A job event log does not contain all of the job information so some fields in the normal output of will be blank.</dd> 
<dt><b>-search</b> <i>path</i></dt> 
<dd>Query ClassAd records from the specified <i>path</i> filename and all matching HTCondor time rotated files (<b>filename.YYYYMMDDTHHMMSS</b>). If used with <b>-dir</b> option then the <i>path</i> directory is used to search for specific pattern matching history files.</dd> 
<dt><b>-dir/-directory</b></dt> 
<dd>Search for files in a sources alternate directory configuration knob to read from instead of default history file. <p><b>Note:</b></p> </dd>
</dl> <p>Only applies to the <b>-epochs</b> option</p><dl> 
<dt><b>-format</b> <i>formatString</i> <i>AttributeName</i></dt> 
<dd>Display jobs with a custom format. See the condor_q <b>-format</b> option for details.</dd> 
<dt><b>-af/-autoformat[:jlhVr,tng]</b> <i>Attribute [Attribute ...]</i></dt> 
<dd>Display attribute(s) or expression(s) formatted in a default way depending on the type of each <i>Attribute</i> specified after the option. It is assumed that no <i>Attribute</i>s begin with a dash character so that the next word that begins with a dash is considered another option. This option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</dd>
</dl> <ul> <li><b>j</b> print the ClassAds associated JobID as the first field.</li> <li><b>l</b> label each field.</li> <li><b>h</b> print column headings before the first line of output.</li> <li><b>V</b> use <b>%V</b> rather than <b>%v</b> for formatting (string values are quoted).</li> <li><b>r</b> print &quot;raw&quot;, or unevaluated values.</li> <li><b>,</b> add a comma character after each field.</li> <li><b>t</b> add a tab character before each field instead of the default space character.</li> <li><b>n</b> add a newline character after each field.</li> <li><b>g</b> add a newline character between ClassAds, and suppress spaces before each field.</li>
</ul>
<p><b>Warning:</b></p> <p>The <b>n</b> and <b>,</b> qualifiers may not be used together.</p><p>The <b>l</b> and <b>h</b> qualifiers may not be used together.</p>
<dl> 
<dt><b>-print-format</b> <i>filename</i></dt> 
<dd>Read output formatting information from the given custom print format file. See /classads/print-formats for more information about custom print format files.</dd> 
<dt><b>-l/-long</b></dt> 
<dd>Display ClassAds in long format.</dd> 
<dt><b>-attributes</b> <i>Attribute[,Attribute,...]</i></dt> 
<dd>Display only the <i>Attribute</i>s specified when using the <b>-long</b> option. Display only the given attributes when the <b>-long</b> <i>o</i> ption is used.</dd> 
<dt><b>-xml</b></dt> 
<dd>Display job ClassAds in XML format.</dd> 
<dt><b>-json</b></dt> 
<dd>Display job ClassAds in JSON format.</dd> 
<dt><b>-jsonl</b></dt> 
<dd>Display job ClassAds in JSON-Lines format: one job ad per line.</dd> 
<dt><b>-wide[:N]</b></dt> 
<dd>Restrict output to the given column width. Default width is 80 columns, if <b>-wide</b> is used without the optional <i>N</i> argument, the width of the output is not restricted.</dd> 
<dt><b>-extract</b> <i>filename</i></dt> 
<dd>Copy all constraint matching ClassAd entries from history files into the spceifed <i>filename</i> to create a miniature history file for faster queries via <b>-file</b> <i>filename</i>. By default this option will copy up to <b>100,000</b> matching ads. To increase or decrease this limit use the <b>-limit</b> option. To disable the limit use <b>-limit -1</b>. <p><b>Note:</b></p> </dd>
</dl> <p>This option requires a constraint of ClassAds to copy.</p><p><b>Warning:</b></p> <p>This option cannot be used in a remote query.</p><dl> 
<dt><b>-stream-results</b></dt> 
<dd>Send parsed ClassAds over socket rather than displaying to terminal. <p><b>Warning:</b></p> </dd>
</dl> <p>Only used internally be Daemons executing History Helper functionality</p><dl> 
<dt><b>-inherit</b></dt> 
<dd>Inherit the command socket of the Daemon that shelled this tool. <p><b>Warning:</b></p> </dd>
</dl> <p>Only used internally be Daemons executing History Helper functionality</p><dl> 
<dt><b>-type</b> <i>type[,type,...]</i></dt> 
<dd>Specify historical ClassAd banner types to use as an allow filter. Use <b>ALL</b> to parse all ClassAds found in the history files.</dd> 
<dt><b>-diagnostic</b></dt> 
<dd>Run tool in diagnostic mode increasing tool output. Separate from <b>-debug</b>.</dd>
</dl><h2>GENERAL REMARKS</h2>
<p>By default this tool queries for historical HTCondor Job ClassAds that have completed.</p>
<p>The default listing summarizes in reverse chronological order each ClassAd on a single line, and contains the following items:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ID</td> <td>The ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;. ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt; of the job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OWNER</td> <td>The Owner &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Owner&quot;&gt; of the job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SUBMITTED</td> <td>The month, day, hour, and minute the job was submitted to the queue.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RUN_TIME</td> <td>Remote wall clock time accumulated by the job to date in days, hours, minutes, and seconds, given as the job ClassAd attribute RemoteWallClockTime &lt;href=&quot;../classad-attributes/job-classad-attributes.html#RemoteWallClockTime&quot;&gt;.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ST</td> <td>Completion status of the job (C = completed and X = removed).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">COMPLETED</td> <td>The time the job was completed.</td> </tr> <tr> <td style="border-right-style: solid;">CMD</td> <td>The name of the job's executable.</td> </tr>
</table>
<p>The default information displayed for historical Schedd ClassAds queried from the SCHEDD_DAEMON_HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#&lt;SUBSYS&gt;_DAEMON_HISTORY&quot;&gt; are the following:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">TIMESTAMP</td> <td>The UNIX timestamp representing exactly when the record was written to the history file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DUTY_CYCLE</td> <td>The Schedd's RecentDaemonCoreDutyCycle &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#RecentDaemonCoreDutyCycle&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">RunningJobs</td> <td>The Schedd's TotalRunningJobs &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TotalRunningJobs&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IdleJobs</td> <td>The Schedd's TotalIdleJobs &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TotalIdleJobs&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HeldJobs</td> <td>The Schedd's TotalHeldJobs &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TotalHeldJobs&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Download</td> <td>The Schedd's TransferQueueNumDownloading &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TransferQueueNumDownloading&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Waiting (download)</td> <td>The Schedd's TransferQueueNumWaitingToDownload &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TransferQueueNumWaitingToDownload&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">WaitingMB (download)</td> <td>The Schedd's FileTransferMBWaitingToDownload &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#FileTransferMBWaitingToDownload&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Upload</td> <td>The Schedd's TransferQueueNumUploading &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TransferQueueNumUploading&quot;&gt; at the time the record was written.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Waiting (upload)</td> <td>The Schedd's TransferQueueNumWaitingToUpload &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#TransferQueueNumWaitingToUpload&quot;&gt; at the time the record was written.</td> </tr> <tr> <td style="border-right-style: solid;">WaitingMB (upload)</td> <td>The Schedd's FileTransferMBWaitingToUpload &lt;href=&quot;../classad-attributes/scheduler-classad-attributes.html#FileTransferMBWaitingToUpload&quot;&gt; at the time the record was written.</td> </tr>
</table> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>Query all historical Job ClassAds with ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; 42:</p> 
<pre>$ condor_history 42
</pre>
<p>Query the historical Job ClassAd for job 42.8:</p> 
<pre>$ condor_history 42.8
</pre>
<p>Query all historical Job ClassAds for user Cole:</p> 
<pre>$ condor_history cole
</pre>
<p>Query all historical Job ClassAds that have completed since job 42.8:</p> 
<pre>$ condor_history -since 42.8
</pre>
<p>Query all historical Job ClassAds completed since February 14th, 2002:</p> 
<pre>$ condor_history -completedsince 1644818400
</pre>
<p>Display specific ClassAd attributes nicely with JobIDs and a header for each historical Job ClassAd:</p> 
<pre>$ condor_history -af:jh CpusProvisioned DiskProvisioned GPUsProvisioned ExitCode
</pre>
<p>Query the oldest ClassAds in the history files:</p> 
<pre>$ condor_history -forwards
</pre>
<p>Query partial job information from a job event log:</p> 
<pre>$ condor_history -userlog job-42.8.log
</pre>
<p>Query historical ClassAds from a specific file:</p> 
<pre>$ condor_history -file temp-job.hist
</pre>
<p>Query historical Job ClassAds from remote Schedd:</p> 
<pre>$ condor_history -name ap2.chtc.wisc.edu
</pre>
<p>Query per run instance (epoch) historical Job ClassAds:</p> 
<pre>$ condor_history -epochs
</pre>
<p>Query all transfer ClassAds in json format:</p> 
<pre>$ condor_history -transfer -json
</pre>
<p>Query only Input and Output transfer ClassAds in long format:</p> 
<pre>$ condor_history -transfer-history:IO -l
</pre>
<p>Query historical Job ClassAds from StartD:</p> 
<pre>$ condor_history -startd
</pre>
<p>Extract last 100 of user Greg's jobs to use for quicker queries:</p> 
<pre>$ condor_history -extract subset.hist greg -limit 100
$ condor_history -file subset.hist
</pre>
<p>Query historical Schedd ClassAds:</p> 
<pre>$ condor_history -daemon
</pre>
<p>Query historical Schedd ClassAds from a remote Schedd:</p> 
<pre>$ condor_history -name ap2.chtc.wisc.edu -daemon
</pre>
<h2>SEE ALSO</h2>
<p>htcondor, condor_q</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
