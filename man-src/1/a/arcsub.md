---

title: "arcsub(1)"
name: "arcsub"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcsub/"
description: "arcsub – ARC Submission"
---

<p>arcsub – ARC Submission</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcsub [OPTION...] [filename ...]</dd>
</dl>
<p>The arcsub command is used for submitting jobs to Grid enabled computing resources.</p> <h3>Target endpoint selection:</h3>
<dl> 
<dt><b>-C</b>, <b>--computing-element</b>=<i>ce</i></dt> 
<dd>computing element hostname or a complete endpoint URL</dd> 
<dt><b>-Y</b>, <b>--registry</b>=<i>registry</i></dt> 
<dd>registry service URL with optional specification of protocol</dd> 
<dt><b>-T</b>, <b>--submission-endpoint-type</b>=<i>type</i></dt> 
<dd>require the specified endpoint type for job submission.</dd>
<dd>Allowed values are: arcrest and internal.</dd></dl>
<dl> 
<dt><b>-Q</b>, <b>--info-endpoint-type</b>=<i>type</i></dt> 
<dd>require information query using the specified information endpoint type.</dd>
<dd>Special value 'NONE' will disable all resource information queries and the following brokering. Allowed values are: ldap.nordugrid, ldap.glue2, arcrest and internal.</dd></dl> <h3>Brokering and filtering:</h3>
<dl> 
<dt><b>-R</b>, <b>--rejectdiscovery</b>=<i>URL</i></dt> 
<dd>skip the service with the given URL during service discovery</dd> 
<dt><b>-b</b>, <b>--broker</b>=<i>broker</i></dt> 
<dd>select broker method (list available brokers with <b>--listplugins</b> flag)</dd>
</dl> <h3>Behaviour tuning:</h3>
<dl> 
<dt><b>-e</b>, <b>--jobdescrstring</b>=<i>string</i></dt> 
<dd>jobdescription string describing the job to be submitted</dd> 
<dt><b>-f</b>, <b>--jobdescrfile</b>=<i>string</i></dt> 
<dd>jobdescription file describing the job to be submitted</dd> 
<dt><b>-o</b>, <b>--jobids-to-file</b>=<i>filename</i></dt> 
<dd>the IDs of the submitted jobs will be appended to this file</dd> 
<dt><b>-n</b>, <b>--no-delegation</b></dt> 
<dd>do not perform any delegation for submitted jobs</dd> 
<dt><b>-X</b>, <b>--x509-delegation</b></dt> 
<dd>perform X.509 delegation for submitted jobs</dd> 
<dt><b>-K</b>, <b>--token-delegation</b></dt> 
<dd>perform token delegation for submitted jobs</dd> 
<dt><b>--instances-max</b></dt> 
<dd>request at most this number of job instances submitted in single submit request</dd> 
<dt><b>--instances-min</b></dt> 
<dd>request at least this number of job instances submitted in single submit request</dd> 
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
<dt><b>-D</b>, <b>--dryrun</b></dt> 
<dd>submit jobs as dry run (no submission to batch system)</dd> 
<dt><b>-x</b>, <b>--dumpdescription</b></dt> 
<dd>do not submit - dump job description in the language accepted by the target</dd> 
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
<p><b>arcsub</b> is the key command when submitting jobs to distributed computing resources with the ARC client.</p>
<p>Job submission can be accomplished by specifying a job description file to submit as an argument. <b>arcsub</b> will then by default perform resource discovery and then the discovered resources will be matched to the job description and ranked according to the chosen broker (<b>--broker</b> option). The brokers available can be seen using <b>arcsub -P.</b></p>
<p>Please refer to ARC Documentation at http://www.nordugrid.org/arc for more information about job submission and management.</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.  </dd> 
<dt><b>~/.arc/jobs.dat</b></dt> 
<dd>This a local database of the user's active jobs. When a job is successfully submitted it is added to database and when it is removed from the remote CE it is removed from this list. This database is used as the list of all active jobs when the user specifies the <b>--all</b> option to the various NorduGrid ARC user interface commands. By using the <b>--joblist</b> option a different file can be used than the default.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Submission of a job description file &quot;helloworld.xrsl&quot; to specified compute element: <br/> <b>arcsub -C ce.example.com helloworld.xrsl</b></p>
<p>Submission of a job description file &quot;helloworld.xrsl&quot; to compute elements discovered via the global NorduGrid registry: <br/> <b>arcsub -Y nordugrid.org helloworld.xrsl</b></p>
<p>Direct submission to a CE without querying the information: <br/> <b>arcsub -Q NONE -T arcrest -C ce.example.com helloworld.xrsl</b></p> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arcinfo/">arcinfo</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcproxy/">arcproxy</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1), <b><a href="/docs/linux/man/1-arcsync/">arcsync</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
