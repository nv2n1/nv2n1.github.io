---

title: "arcget(1)"
name: "arcget"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcget/"
description: "arcget – ARC Get"
---

<p>arcget – ARC Get</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcget [OPTION...] [job ...]</dd>
</dl>
<p>The arcget command is used for retrieving the results from a job.</p> <h3>Brokering and filtering:</h3>
<dl> 
<dt><b>-C</b>, <b>--computing-element</b>=<i>ce</i></dt> 
<dd>only select jobs that were submitted to this computing element</dd> 
<dt><b>-s</b>, <b>--status</b>=<i>statusstr</i></dt> 
<dd>only select jobs whose status is statusstr</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>all jobs</dd> 
<dt><b>-r</b>, <b>--rejectmanagement</b>=<i>URL</i></dt> 
<dd>skip jobs that are on a computing element with a given URL</dd>
</dl> <h3>Behaviour tuning:</h3>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>keep the files on the server (do not clean)</dd> 
<dt><b>-D</b>, <b>--dir</b>=<i>dirname</i></dt> 
<dd>download directory (the job directory will be created in this directory)</dd> 
<dt><b>-J</b>, <b>--usejobname</b></dt> 
<dd>use the jobname instead of the short ID as the job directory name</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force download (overwrite existing job directory)</dd> 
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
<p>The <b>arcget</b> command downloads the results after a job has completed on the computing element. Only the results of jobs that have finished can be downloaded. The job can be referred to either by the jobid that was returned by <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1) at submission time or by its jobname if the job description that was submitted contained a jobname attribute.</p>
<p>More than one jobid and/or jobname can be given. If several jobs were submitted with the same jobname the results of all those jobs are downloaded. If the <b>--joblist</b> option is used the list of jobs is read from a file with the specified filename. By specifying the <b>--all</b> option, the results of all active jobs are downloaded.</p>
<p>The <b>--compute-element</b> option can be used to select or reject jobs at specific clusters. See <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1) for a discussion of the format of arguments to this option. The <b>--status</b> option can be used to select jobs in a specific state. These options can be repeated several times. See <b>arstat</b>(1) for possible state values.</p>
<p>For each job that is downloaded a subdirectory will be created in the download directory that will contain the downloaded files.</p>
<p>If the download was successful the job will be removed from the remote cluster unless the <b>--keep</b> option was specified.</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.  </dd> 
<dt><b>~/.arc/jobs.dat</b></dt> 
<dd>This a local database of the user's active jobs. When a job is successfully submitted it is added to database and when it is removed from the remote CE it is removed from this list. This database is used as the list of all active jobs when the user specifies the <b>--all</b> option to the various NorduGrid ARC user interface commands. By using the <b>--joblist</b> option a different file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcinfo/">arcinfo</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcproxy/">arcproxy</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1), <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1), <b><a href="/docs/linux/man/1-arcsync/">arcsync</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
