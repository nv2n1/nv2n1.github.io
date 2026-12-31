---

title: "arcmkdir(1)"
name: "arcmkdir"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcmkdir/"
description: "arcmkdir – create directories"
---

<p>arcmkdir – create directories</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcmkdir [OPTION...] url</dd>
</dl>
<p>The arcmkdir command creates directories on grid storage elements and catalogs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-p</b>, <b>--parents</b></dt> 
<dd>make parent directories as needed</dd> 
<dt><b>-P</b>, <b>--listplugins</b></dt> 
<dd>list the available plugins (protocols supported)</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>timeout in seconds (default 20)</dd> 
<dt><b>-z</b>, <b>--conffile</b>=<i>filename</i></dt> 
<dd>configuration file (default ~/.arc/client.conf)</dd> 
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
<dd>force using both CA certificates configuration for Grid services (typically IGTF) and those provided by OpenSSL</dd> 
<dt><b>--allowinsecureconnection</b></dt> 
<dd>allow TLS connection which failed verification</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>debuglevel</i></dt> 
<dd>FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information</dd>
</dl> <h2>EXTENDED DESCRIPTION</h2>
<p>The <b>arcmkdir</b> command creates directories on grid storage elements and indexing services. If the parent directory does not exist and <b>-p</b> is not specified, then arcmkdir will probably fail, but it depends on the protocol. The permissions on the new directory are the default of the server, or if the protocol requires them to be specified then the directory is only readable/writable/searchable by the user (the equivalent of 700 on a file system).</p>
<p>If <b>url</b> starts from '@', the remaining argument is assumed to be a path to a local file containing a list of URLs, one per line. In this case <b>arcmkdir</b> performs like it were called multiple times - once for every URL.</p>
<p>Depending on the installed libraries (check with <b>-P</b> ), the following protocols may be used: file (file:// prefix may be omitted), http, https, httpg, ftp, gsiftp, srm, root.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>The location of the user's Grid proxy file. Shouldn't be set unless the proxy is in a non-standard location.  </dd> 
<dt><b>ARC_LOCATION</b></dt> 
<dd>The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.  </dd> 
<dt><b>ARC_PLUGIN_PATH</b></dt> 
<dd>The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is <b>$ARC_LOCATION</b>/lib/arc (\ in Windows).</dd>
</dl> <h2>EXAMPLE</h2>
<p>arcmkdir gsiftp://example.com/grid/newdir</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcrename/">arcrename</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1)</p>
