---

title: "arccp(1)"
name: "arccp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arccp/"
description: "arccp – copy files"
---

<p>arccp – copy files</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arccp [OPTION...] source destination</dd>
</dl>
<p>The arccp command copies files to, from and between grid storage elements.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-p</b>, <b>--passive</b></dt> 
<dd>use passive transfer (off by default if secure is on, on by default if secure is not requested)</dd> 
<dt><b>-n</b>, <b>--nopassive</b></dt> 
<dd>do not try to force passive transfer</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force overwrite of existing destination</dd> 
<dt><b>-i</b>, <b>--indicate</b></dt> 
<dd>show progress indicator</dd> 
<dt><b>-T</b>, <b>--notransfer</b></dt> 
<dd>do not transfer, but register source into destination. destination must be a meta-url.</dd> 
<dt><b>-u</b>, <b>--secure</b></dt> 
<dd>use secure transfer (insecure by default)</dd> 
<dt><b>-y</b>, <b>--cache</b>=<i>path</i></dt> 
<dd>path to local cache (use to put file into cache)</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>operate recursively</dd> 
<dt><b>-D</b>, <b>--depth</b>=<i>level</i></dt> 
<dd>operate recursively up to specified level</dd> 
<dt><b>-R</b>, <b>--retries</b>=<i>number</i></dt> 
<dd>number of retries before failing file transfer</dd> 
<dt><b>-L</b>, <b>--location</b>=<i>URL</i></dt> 
<dd>physical location to write to when destination is an indexing service. Must be specified for indexing services which do not automatically generate physical locations. Can be specified multiple times - locations will be tried in order until one succeeds.</dd> 
<dt><b>-3</b>, <b>--thirdparty</b></dt> 
<dd>perform third party transfer, where the destination pulls from the source (only available with GFAL plugin)</dd> 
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
<p>The <b>arccp</b> command copies files to, from and between grid storage elements. It can also be used to register files in file index catalogues, either automatically as the result of a file transfer, or by using the <b>--notransfer</b> option. For more information on ARC URL syntax please read &quot;Protocols, Uniform Resource Locators (URL) and Extensions Supported in ARC&quot; [NORDUGRID-TECH-7].</p>
<p>If <b>source</b> and/or <b>destination</b> start from '@', the remaining argument is assumed to be a path to a local file containing a list of URLs, one per line. In this case <b>arccp</b> performs like it were called multiple times - once for every URL.</p>
<p>When copying directories both the source and destination must end with the directory separator character and a recursion option <b>-r</b> or <b>-D</b> must be specified.</p>
<p>All data transfer goes through the machine of the caller of arccp, even in the case of two remote endpoints, unless the <b>--thirdparty</b> option is used. With this option credentials are delegated to the destination and it pulls the data directly from the source. The timeout option in this case applies to the entire transfer itself and default timeouts are used for connections to the remote endpoints. Note that third-party transfer is only possible if the GFAL2 plugin is installed.</p>
<p>Depending on the installed libraries (check with <b>-P</b> ), the following protocols may be used: file (file:// prefix may be omitted), http, https, httpg, ftp, gsiftp, srm, root. To connect source or destination to standard input/output use '-' instead of URL.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>X509_USER_PROXY</b></dt> 
<dd>The location of the user's Grid proxy file. Shouldn't be set unless the proxy is in a non-standard location.  </dd> 
<dt><b>ARC_LOCATION</b></dt> 
<dd>The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.  </dd> 
<dt><b>ARC_PLUGIN_PATH</b></dt> 
<dd>The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is <b>$ARC_LOCATION</b>/lib/arc (\ in Windows).</dd>
</dl> <h2>EXAMPLE</h2>
<p>arccp -i gsiftp://example.com/grid/file1.dat /tmp/file1.dat</p> <h2>FILES</h2>
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcrename/">arcrename</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1)</p>
