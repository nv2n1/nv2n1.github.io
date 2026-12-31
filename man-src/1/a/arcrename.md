---

title: "arcrename(1)"
name: "arcrename"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcrename/"
description: "arcrename – rename file or directory"
---

<p>arcrename – rename file or directory</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcrename [OPTION...] old_url new_url</dd>
</dl>
<p>The arcrename command renames files on grid storage elements.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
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
<p>The <b>arcrename</b> command renames files or directories on grid storage elements and indexing services. The path component of <b>oldurl</b> and <b>newurl</b> must differ and it must be the only component of both URLs which is different. <b>arcrename</b> will exit with an error if the paths are equivalent or other components of the URLs are different. Renaming a URL to an existing URL will either fail or overwrite the existing URL, depending on the protocol. <b>arcrename</b> works purely at the namespace level and does not perform data transfer.</p>
<p>For more information on ARC URL syntax please read &quot;Protocols, Uniform Resource Locators (URL) and Extensions Supported in ARC&quot; [NORDUGRID-TECH-7]</p>
<p>Depending on the installed libraries (check with <b>-P</b> ), the following protocols may be used: file (file:// prefix may be omitted), http, https, httpg, ftp, gsiftp, srm, root. However renaming is not supported or implemented for some of those protocols.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>The location of the user's Grid proxy file. Shouldn't be set unless the proxy is in a non-standard location.  </dd> 
<dt><b>ARC_LOCATION</b></dt> 
<dd>The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.  </dd> 
<dt><b>ARC_PLUGIN_PATH</b></dt> 
<dd>The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is <b>$ARC_LOCATION</b>/lib/arc (\ in Windows).</dd>
</dl> <h2>EXAMPLE</h2>
<p>arcrename gsiftp://example.com/grid/file.dat gsiftp://example.com/grid/new.file.dat</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a>(1),</b> <b><a href="/docs/linux/man/1-arcrm/">arcrm</a>(1)</b></p>
