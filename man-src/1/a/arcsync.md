---

title: "arcsync(1)"
name: "arcsync"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcsync/"
description: "arcsync – ARC Synchronize"
---

<p>arcsync – ARC Synchronize</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcsync [OPTION...]</dd>
</dl>
<p>The arcsync command synchronizes your local job list with the information at the given CEs or registry servers.</p> <h3>Target endpoint selection:</h3>
<dl> 
<dt><b>-C</b>, <b>--computing-element</b>=<i>ce</i></dt> 
<dd>computing element hostname or a complete endpoint URL</dd> 
<dt><b>-Y</b>, <b>--registry</b>=<i>registry</i></dt> 
<dd>registry service URL with optional specification of protocol</dd>
</dl> <h3>Behaviour tuning:</h3>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>do not ask for verification</dd> 
<dt><b>-T</b>, <b>--truncate</b></dt> 
<dd>truncate the joblist before synchronizing</dd> 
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
<dt><b>--convert</b></dt> 
<dd>do not collect information, only convert jobs storage format</dd> 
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
<p>The ARC CLI keeps a local database of active jobs in the users home directory (see <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1)). If this file is lost, or the user wants to recreate the file on a different computer, the <b>arcsync</b> command can be used to recreate the file from the information available at the specified computing element or registry.</p>
<p>Since the information about a job retrieved from a CE can be slightly out of date if the user very recently submitted or removed a job a warning is issued when this command is run. The <b>--force</b> option disables this warning.</p>
<p>If the joblist is not empty when invoking synchronization the old jobs will be merged with the new jobs, unless the <b>--truncate</b> option is given, in which case the joblist will first be cleaned of old jobs and then the new jobs will be added.</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.  </dd> 
<dt><b>~/.arc/jobs.dat</b></dt> 
<dd>This a local database of the user's active jobs. When a job is successfully submitted it is added to database and when it is removed from the remote CE it is removed from this list. This database is used as the list of all active jobs when the user specifies the <b>--all</b> option to the various NorduGrid ARC user interface commands. By using the <b>--joblist</b> option a different file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arcinfo/">arcinfo</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcproxy/">arcproxy</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1), <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
