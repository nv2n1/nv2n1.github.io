---

title: "arcls(1)"
name: "arcls"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcls/"
description: "arcls – list files or directories"
---

<p>arcls – list files or directories</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcls [OPTION...] url</dd>
</dl>
<p>The arcls command is used for listing files in grid storage elements and file index catalogues.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>long format (more information)</dd> 
<dt><b>-L</b>, <b>--locations</b></dt> 
<dd>show URLs of file locations</dd> 
<dt><b>-m</b>, <b>--metadata</b></dt> 
<dd>display all available metadata</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>operate recursively</dd> 
<dt><b>-D</b>, <b>--depth</b>=<i>level</i></dt> 
<dd>operate recursively up to specified level</dd> 
<dt><b>-n</b>, <b>--nolist</b></dt> 
<dd>show only description of requested object, do not list content of directories</dd> 
<dt><b>-f</b>, <b>--forcelist</b></dt> 
<dd>treat requested object as directory and always try to list content</dd> 
<dt><b>-c</b>, <b>--checkaccess</b></dt> 
<dd>check readability of object, does not show any information about object</dd> 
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
<p>The <b>arcls</b> command lists files and directories on grid storage elements and in file index catalogues. Depending on the installed libraries (check with <b>-P</b> ), the following protocols may be used: file (file:// prefix may be omitted), http, https, httpg, ftp, gsiftp, srm, root.</p>
<p>In the case of a directory/fileset, attributes of objects belonging to it will be retrieved, unless <b>--nolist</b> is specified.</p>
<p>If url starts from '@', the remainder should be a path to a local file containing list of URLs, one per line. Then arcls acts as if it was called multiple times, once for each URL. For more information on ARC URL syntax please read &quot;Protocols, Uniform Resource Locators (URL) and Extensions Supported in ARC&quot; [NORDUGRID-TECH-7]</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>The location of the user's Grid proxy file. Shouldn't be set unless the proxy is in a non-standard location.  </dd> 
<dt><b>ARC_LOCATION</b></dt> 
<dd>The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.  </dd> 
<dt><b>ARC_PLUGIN_PATH</b></dt> 
<dd>The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is <b>$ARC_LOCATION</b>/lib/arc (\ in Windows).</dd>
</dl> <h2>EXAMPLE</h2>
<p>arcls -l gsiftp://example.com/grid/file.dat</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcrename/">arcrename</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1)</p>
