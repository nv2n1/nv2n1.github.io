---

title: "arcstat(1)"
name: "arcstat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcstat/"
description: "arcstat – ARC Job Status"
---

<p>arcstat – ARC Job Status</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcstat [OPTION...] [job ...]</dd>
</dl>
<p>The arcstat command is used for obtaining the status of jobs that have been submitted to Grid enabled resources.</p> <h3>Brokering and filtering:</h3>
<dl> 
<dt><b>-C</b>, <b>--computing-element</b>=<i>ce</i></dt> 
<dd>only select jobs that were submitted to this computing element</dd> 
<dt><b>-s</b>, <b>--status</b>=<i>statusstr</i></dt> 
<dd>only select jobs whose status is statusstr</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>all jobs</dd> 
<dt><b>-r</b>, <b>--rejectmanagement</b>=<i>URL</i></dt> 
<dd>skip jobs that are on a computing element with a given URL</dd>
</dl> <h3>Output format modifiers:</h3>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>long format (more information)</dd> 
<dt><b>-J</b>, <b>--json</b></dt> 
<dd>show status information in JSON format</dd>
</dl> <h3>Behaviour tuning:</h3>
<dl> 
<dt><b>-S</b>, <b>--sort</b>=<i>order</i></dt> 
<dd>sort jobs according to jobid, submissiontime or jobname</dd> 
<dt><b>-R</b>, <b>--rsort</b>=<i>order</i></dt> 
<dd>reverse sorting of jobs according to jobid, submissiontime or jobname</dd> 
<dt><b>-u</b>, <b>--show-unavailable</b></dt> 
<dd>show jobs where status information is unavailable</dd> 
<dt><b>-i</b>, <b>--jobids-from-file</b>=<i>filename</i></dt> 
<dd>a file containing a list of jobIDs</dd> 
<dt><b>-j</b>, <b>--joblist</b>=<i>filename</i></dt> 
<dd>the file storing information about active jobs (default <i>/build/nordugrid-arc-TBAMTA/nordugrid-arc-7.1</i>.2/debian/.debhelper/generated/_source/home/.arc/jobs.dat)</dd> 
<dt><b>--no-authentication</b></dt> 
<dd>do not perform any authentication for opened connections</dd> 
<dt><b>--x509-authentication</b></dt> 
<dd>perform X.509 authentication for opened connections</dd> 
<dt><b>--token-authentication</b></dt> 
<dd>perform token authentication for opened connections</dd> 
<dt><b>--systemca</b></dt> 
<dd>force using CA certificates configuration provided by OpenSSL</dd> 
<dt><b>--gridca</b></dt> 
<dd>force using CA certificates configuration for Grid services (typically IGTF)</dd> 
<dt><b>--anyca</b></dt> 
<dd>force using CA certificates configuration for Grid services (typically IGTF) and one provided by OpenSSL</dd>
</dl> <h3>Other actions:</h3>
<dl> 
<dt><b>-p</b>, <b>--print-jobids</b></dt> 
<dd>instead of the status only the IDs of the selected jobs will be printed</dd> 
<dt><b>-P</b>, <b>--listplugins</b></dt> 
<dd>list the available plugins</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-z</b>, <b>--conffile</b>=<i>filename</i></dt> 
<dd>configuration file (default ~/.arc/client.conf)</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>timeout in seconds (default 20)</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>debuglevel</i></dt> 
<dd>FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information</dd>
</dl> <h2>EXTENDED DESCRIPTION</h2>
<p>The <b>arcstat</b> command gives the status of a job submitted to a ARC CE. The job can be referred to either by the jobid that was returned by <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1) at submission time or by its jobname if the job description that was submitted contained a jobname attribute.</p>
<p>More than one jobid and/or jobname can be given. If several jobs were submitted with the same jobname the status of all those jobs are shown. If the <b>--joblist</b> option is used the list of jobs is read from a file with the specified filename. By specifying the <b>--all</b> option, the status of all active jobs will be shown.</p>
<p>By default <b>arcstat</b> presents job states as defined internally followed by middleware specific representation of job state in brackets. The following internal job states are defined:</p>
<p><b>Accepted</b> - job accepted on cluster but not being processed yet</p>
<p><b>Preparing</b> - job is in phase of preparing for submission to batch system</p>
<p><b>Submitting</b> - communication with batch system in ongoing</p>
<p><b>Hold</b> - job's processing is suspended dueto internal reason or user request</p>
<p><b>Queuing</b> - job is passed to batch system but not being executed yet</p>
<p><b>Running</b> - job being execcuted in batch system</p>
<p><b>Finishing</b> - job in phase of post-execution procedures being run</p>
<p><b>Finished</b> - job successfully completed all processing phases</p>
<p><b>Killed</b> - job processing was interrupted by user request</p>
<p><b>Failed</b> - job processing was interrupted due to detected failure</p>
<p><b>Deleted</b> - job was removed from cluster (usually because it stayed there too long)</p>
<p><b>Other</b> - middleware specific job state could not be adequately mappped to internal state</p>
<p>Those are also states which are used by <b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1) to perform job filtering.</p>
<p>If the <b>--long</b> option is given more detailed information is shown.</p>
<p>Jobs can be sorted according to the jobid, submissiontime or jobname, either in normal or reverse order. By using the <b>--sort</b> or <b>--rsort</b> option followed by the desired ordering ('jobid', 'submissiontime' or 'jobname'), jobs will be sorted in normal or reverse order. Note that the options <b>--sort</b> and <b>--rsort</b> cannot be used at the same time.</p>
<p>The <b>--computing-element</b> option can be used to select or reject jobs at specific clusters. The <b>--status</b> option can be used to select jobs in a specific state. These options can be repeated several times. See <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1) for possible state values.</p>
<p>Also in this case the <b>--long</b> option can be used to obtain more detailed information.</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.  </dd> 
<dt><b>~/.arc/jobs.dat</b></dt> 
<dd>This a local database of the user's active jobs. When a job is successfully submitted it is added to database and when it is removed from the remote CE it is removed from this list. This database is used as the list of all active jobs when the user specifies the <b>--all</b> option to the various NorduGrid ARC user interface commands. By using the <b>--joblist</b> option a different file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arcinfo/">arcinfo</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcproxy/">arcproxy</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1), <b><a href="/docs/linux/man/1-arcsync/">arcsync</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
