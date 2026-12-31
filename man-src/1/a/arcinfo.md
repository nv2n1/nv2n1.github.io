---

title: "arcinfo(1)"
name: "arcinfo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcinfo/"
description: "arcinfo – ARC Info"
---

<p>arcinfo – ARC Info</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcinfo [OPTION...] [resource ...]</dd>
</dl>
<p>The arcinfo command is used for obtaining the status of computing resources on the Grid.</p> <h3>Target endpoint selection:</h3>
<dl> 
<dt><b>-C</b>, <b>--computing-element</b>=<i>ce</i></dt> 
<dd>computing element hostname or a complete endpoint URL</dd> 
<dt><b>-Y</b>, <b>--registry</b>=<i>registry</i></dt> 
<dd>registry service URL with optional specification of protocol</dd> 
<dt><b>-Q</b>, <b>--info-endpoint-type</b>=<i>type</i></dt> 
<dd>require information query using the specified information endpoint type.</dd>
<dd>Special value 'NONE' will disable all resource information queries and the following brokering. Allowed values are: ldap.nordugrid, ldap.glue2, arcrest and internal.</dd></dl>
<dl> 
<dt><b>-T</b>, <b>--submission-endpoint-type</b>=<i>type</i></dt> 
<dd>only get information about executon targets that support this job submission endpoint type.</dd>
<dd>Allowed values are: arcrest and internal.</dd></dl> <h3>Brokering and filtering:</h3>
<dl> 
<dt><b>-R</b>, <b>--rejectdiscovery</b>=<i>URL</i></dt> 
<dd>skip the service with the given URL during service discovery</dd>
</dl> <h3>Output format modifiers:</h3>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>long format (more information)</dd>
</dl> <h3>Behaviour tuning:</h3>
<dl> 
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
<p>The <b>arcinfo</b> command is used to get the status and information about computing elements. You can specify the URLs of CE endpoint with the <b>--computing-element</b> option, or by just listing them as arguments. The <b>--registry</b> flag can be used to specify an registry server which should be queried for CEs endpoints.</p>
<p>Detailed information about queried computing services can be obtained by specifying the <b>--long</b> flag.</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcproxy/">arcproxy</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1), <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1), <b><a href="/docs/linux/man/1-arcsync/">arcsync</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
