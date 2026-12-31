---

title: "arcproxy(1)"
name: "arcproxy"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcproxy/"
description: "arcproxy – ARC Credentials Proxy generation utility"
---

<p>arcproxy – ARC Credentials Proxy generation utility</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arcproxy [OPTION...]</dd>
</dl>
<p>The arcproxy command creates a proxy from a key/certificate pair which can then be used to access grid resources.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-P</b>, <b>--proxy</b>=<i>path</i></dt> 
<dd>path to the proxy file</dd> 
<dt><b>-C</b>, <b>--cert</b>=<i>path</i></dt> 
<dd>path to the certificate file, it can be either PEM, DER, or PKCS12 formatted</dd> 
<dt><b>-K</b>, <b>--key</b>=<i>path</i></dt> 
<dd>path to the private key file, if the certificate is in PKCS12 format, then no need to give private key</dd> 
<dt><b>-T</b>, <b>--cadir</b>=<i>path</i></dt> 
<dd>path to the trusted certificate directory, only needed for the VOMS client functionality</dd> 
<dt><b>-s</b>, <b>--vomsdir</b>=<i>path</i></dt> 
<dd>path to the top directory of VOMS *.lsc files, only needed for the VOMS client functionality</dd> 
<dt><b>-V</b>, <b>--vomses</b>=<i>path</i></dt> 
<dd>path to the VOMS server configuration file</dd> 
<dt><b>-S</b>, <b>--voms</b>=<i>string</i></dt> 
<dd>voms&lt;:command&gt;. Specify VOMS server</dd>
<dd>More than one VOMS server can be specified like this: <b>--voms</b> VOa:command1 <b>--voms</b> VOb:command2. :command is optional, and is used to ask for specific attributes (e.g: roles)</dd> 
 
<dd>command options are:</dd> 
 
<dd>all <b>---</b> put all of this DN's attributes into AC;</dd> 
 
<dd>list <b>---</b> list all of the DN's attribute, will not create AC extension;</dd> 
 
<dd>/Role=yourRole <b>---</b> specify the role, if this DN has such a role, the role will be put into AC;</dd> 
 
<dd>/voname/groupname/Role=yourRole <b>---</b> specify the VO, group and role; if this DN has such a role, the role will be put into AC.</dd> 
 
<dd>If this option is not specified values from configuration files are used. To avoid anything to be used specify <b>-S</b> with empty value.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--order</b>=<i>string</i></dt> 
<dd>group&lt;:role&gt;. Specify ordering of attributes</dd>
<dd>Example: <b>--order</b> <i>/knowarc</i>.eu/coredev:Developer,/knowarc.eu/testers:Tester or: <b>--order</b> <i>/knowarc</i>.eu/coredev:Developer <b>--order</b> <i>/knowarc</i>.eu/testers:Tester</dd> 
 
<dd>Note that it does not make sense to specify the order if you have two or more different VOMS servers specified</dd></dl>
<dl> 
<dt><b>-G</b>, <b>--gsicom</b></dt> 
<dd>use GSI communication protocol for contacting VOMS services</dd> 
<dt><b>-H</b>, <b>--httpcom</b></dt> 
<dd>use HTTP communication protocol for contacting VOMS services that provide RESTful access</dd>
<dd>Note for RESTful access, 'list' command and multiple VOMS servers are not supported</dd></dl>
<dl> 
<dt><b>-B</b>, <b>--oldcom</b></dt> 
<dd>use old communication protocol for contacting VOMS services instead of RESTful access</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>this option is not functional (old GSI proxies are not supported anymore)</dd> 
<dt><b>-I</b>, <b>--info</b></dt> 
<dd>print all information about this proxy.</dd> 
<dt><b>-i</b>, <b>--infoitem</b>=<i>string</i></dt> 
<dd>print selected information about this proxy.</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>remove proxy</dd> 
<dt><b>-U</b>, <b>--user</b>=<i>string</i></dt> 
<dd>username to MyProxy server (if missing subject of user certificate is used)</dd> 
<dt><b>-N</b>, <b>--nopassphrase</b></dt> 
<dd>don't prompt for a credential passphrase, when retrieving a credential from a MyProxy server.</dd>
<dd>The precondition of this choice is that the credential was PUT onto the MyProxy server without a passphrase by using the <b>-R</b> (<b>--retrievable_by_cert</b>) option. This option is specific to the GET command when contacting a Myproxy server.</dd></dl>
<dl> 
<dt><b>-R</b>, <b>--retrievable_by_cert</b>=<i>string</i></dt> 
<dd>Allow specified entity to retrieve credential without passphrase.</dd>
<dd>This option is specific to the PUT command when contacting a Myproxy server.</dd></dl>
<dl> 
<dt><b>-L</b>, <b>--myproxysrv</b>=<i>string</i></dt> 
<dd>hostname[:port] of MyProxy server</dd> 
<dt><b>-M</b>, <b>--myproxycmd</b>=<i>string</i></dt> 
<dd>command to MyProxy server. The command can be PUT, GET, INFO, NEWPASS or DESTROY.</dd>
<dd>PUT <b>--</b> put a delegated credentials to the MyProxy server;</dd> 
 
<dd>GET <b>--</b> get a delegated credentials from the MyProxy server;</dd> 
 
<dd>INFO <b>--</b> get and present information about credentials stored at the MyProxy server;</dd> 
 
<dd>NEWPASS <b>--</b> change password protecting credentials stored at the MyProxy server;</dd> 
 
<dd>DESTROY <b>--</b> wipe off credentials stored at the MyProxy server;</dd> 
 
<dd>Local credentials (certificate and key) are not necessary except in case of PUT. MyProxy functionality can be used together with VOMS functionality. <b>--voms</b> and <b>--vomses</b> can be used for Get command if VOMS attributes is required to be included in the proxy.</dd></dl>
<dl> 
<dt><b>-F</b>, <b>--nssdb</b></dt> 
<dd>use NSS credential database in default Mozilla profiles, including Firefox, Seamonkey and Thunderbird.</dd> 
<dt><b>-c</b>, <b>--constraint</b>=<i>string</i></dt> 
<dd>proxy constraints</dd> 
<dt><b>-p</b>, <b>--passwordsource</b>=<i>string</i></dt> 
<dd>password destination=password source</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>timeout in seconds (default 20)</dd> 
<dt><b>-z</b>, <b>--conffile</b>=<i>filename</i></dt> 
<dd>configuration file (default ~/.arc/client.conf)</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>debuglevel</i></dt> 
<dd>FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG</dd> 
<dt><b>--systemca</b></dt> 
<dd>force using CA certificates configuration provided by OpenSSL</dd> 
<dt><b>--gridca</b></dt> 
<dd>force using CA certificates configuration for Grid services (typically IGTF)</dd> 
<dt><b>--anyca</b></dt> 
<dd>force using CA certificates configuration for Grid services (typically IGTF) and one provided by OpenSSL</dd> 
<dt><b>--allowinsecureconnection</b></dt> 
<dd>allow TLS connection which failed verification</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information</dd>
</dl> <h3>Supported constraints are:</h3>
<dl> 
 
<dd>validityStart=time (e.g. 2008-05-29T10:20:30Z; if not specified, start from now)</dd> 
 
<dd>validityEnd=time</dd> 
 
<dd>validityPeriod=time (e.g. 43200 or 12h or 12H; if both validityPeriod and validityEnd not specified, the default is 12 hours for local proxy, and 168 hours for delegated proxy on myproxy server)</dd> 
 
<dd>vomsACvalidityPeriod=time (e.g. 43200 or 12h or 12H; if not specified, the default is the minimum value of 12 hours and validityPeriod)</dd> 
 
<dd>myproxyvalidityPeriod=time (lifetime of proxies delegated by myproxy server, e.g. 43200 or 12h or 12H; if not specified, the default is the minimum value of 12 hours and validityPeriod (which is lifetime of the delegated proxy on myproxy server))</dd> 
 
<dd>proxyPolicy=policy content</dd> 
 
<dd>proxyPolicyFile=policy file</dd> 
 
<dd>keybits=number - length of the key to generate. Default is 2048 bits. Special value 'inherit' is to use key length of signing certificate.</dd> 
 
<dd>signingAlgorithm=name - signing algorithm to use for signing public key of proxy. Possible values are sha1, sha2 (alias for sha256), sha224, sha256, sha384, sha512 and inherit (use algorithm of signing certificate). Default is inherit. With old systems, only sha1 is acceptable.</dd>
</dl> <h3>Supported information item names are:</h3>
<dl> 
 
<dd>subject - subject name of proxy certificate.</dd> 
 
<dd>identity - identity subject name of proxy certificate.</dd> 
 
<dd>issuer - issuer subject name of proxy certificate.</dd> 
 
<dd>ca - subject name of CA which issued initial certificate.</dd> 
 
<dd>path - file system path to file containing proxy.</dd> 
 
<dd>type - type of proxy certificate.</dd> 
 
<dd>validityStart - timestamp when proxy validity starts.</dd> 
 
<dd>validityEnd - timestamp when proxy validity ends.</dd> 
 
<dd>validityPeriod - duration of proxy validity in seconds.</dd> 
 
<dd>validityLeft - duration of proxy validity left in seconds.</dd> 
 
<dd>vomsVO - VO name represented by VOMS attribute</dd> 
 
<dd>vomsSubject - subject of certificate for which VOMS attribute is issued</dd> 
 
<dd>vomsIssuer - subject of service which issued VOMS certificate</dd> 
 
<dd>vomsACvalidityStart - timestamp when VOMS attribute validity starts.</dd> 
 
<dd>vomsACvalidityEnd - timestamp when VOMS attribute validity ends.</dd> 
 
<dd>vomsACvalidityPeriod - duration of VOMS attribute validity in seconds.</dd> 
 
<dd>vomsACvalidityLeft - duration of VOMS attribute validity left in seconds.</dd> 
 
<dd>proxyPolicy</dd> 
 
<dd>keybits - size of proxy certificate key in bits.</dd> 
 
<dd>signingAlgorithm - algorithm used to sign proxy certificate.</dd>
</dl>
<p>Items are printed in requested order and are separated by newline. If item has multiple values they are printed in same line separated by |.</p> <h3>Supported password destinations are:</h3>
<dl> 
 
<dd>key - for reading private key</dd> 
 
<dd>myproxy - for accessing credentials at MyProxy service</dd> 
 
<dd>myproxynew - for creating credentials at MyProxy service</dd> 
 
<dd>all - for any purspose.</dd>
</dl> <h3>Supported password sources are:</h3>
<dl> 
 
<dd>quoted string (&quot;password&quot;) - explicitly specified password</dd> 
 
<dd>int - interactively request password from console</dd> 
 
<dd>stdin - read password from standard input delimited by newline</dd> 
 
<dd>file:filename - read password from file named filename</dd> 
 
<dd>stream:# - read password from input stream number #. Currently only 0 (standard input) is supported.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>ARC_LOCATION</b></dt> 
<dd>The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.  </dd> 
<dt><b>ARC_PLUGIN_PATH</b></dt> 
<dd>The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is <b>$ARC_LOCATION</b>/lib/arc (\ in Windows).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/vomses</b></dt> 
<dd>Common file containing a list of selected VO contact point, one VO per line, for example:</dd>
</dl> <dl> 
<dt>&quot;gin&quot; &quot;kuiken.nikhef.nl&quot; &quot;15050&quot; &quot;/O=dutchgrid/O=hosts/OU=nikhef.nl/CN=kuiken.nikhef.nl&quot; &quot;gin.ggf.org&quot;</dt> 
 
<dt>&quot;nordugrid.org&quot; &quot;voms.uninett.no&quot; &quot;15015&quot; &quot;/O=Grid/O=NorduGrid/CN=host/voms.ndgf.org&quot; &quot;nordugrid.org&quot;</dt> 

</dl> 
<dl> 
<dt><b>~/.voms/vomses</b></dt> 
<dd>Same as <b>/etc/vomses</b> but located in user's home area. If exists, has precedence over <b>/etc/vomses</b>  </dd>
</dl>
<p>The order of the parsing of vomses location is:</p>
<p>1. command line options</p>
<p>2. client configuration file ~/.arc/client.conf</p>
<p>3. $X509_VOMSES or $X509_VOMS_FILE</p>
<p>4. ~/.arc/vomses</p>
<p>5. ~/.voms/vomses</p>
<p>6. $ARC_LOCATION/etc/vomses (this is for Windows environment)</p>
<p>7. $ARC_LOCATION/etc/grid-security/vomses (this is for Windows environment)</p>
<p>8. $PWD/vomses</p>
<p>9. /etc/vomses</p>
<p>10. /etc/grid-security/vomses</p> 
<dl> 
<dt><b>~/.arc/client.conf</b></dt> 
<dd>Some options can be given default values by specifying them in the ARC client configuration file. By using the <b>--conffile</b> option a different configuration file can be used than the default.</dd>
</dl> <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugzilla.nordugrid.org/</p> <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-arccat/">arccat</a></b>(1), <b><a href="/docs/linux/man/1-arcclean/">arcclean</a></b>(1), <b><a href="/docs/linux/man/1-arccp/">arccp</a></b>(1), <b><a href="/docs/linux/man/1-arcget/">arcget</a></b>(1), <b><a href="/docs/linux/man/1-arcinfo/">arcinfo</a></b>(1), <b><a href="/docs/linux/man/1-arckill/">arckill</a></b>(1), <b><a href="/docs/linux/man/1-arcls/">arcls</a></b>(1), <b><a href="/docs/linux/man/1-arcmkdir/">arcmkdir</a></b>(1), <b><a href="/docs/linux/man/1-arcrenew/">arcrenew</a></b>(1), <b><a href="/docs/linux/man/1-arcresume/">arcresume</a></b>(1), <b><a href="/docs/linux/man/1-arcrm/">arcrm</a></b>(1), <b><a href="/docs/linux/man/1-arcstat/">arcstat</a></b>(1), <b><a href="/docs/linux/man/1-arcsub/">arcsub</a></b>(1), <b><a href="/docs/linux/man/1-arcsync/">arcsync</a></b>(1), <b><a href="/docs/linux/man/1-arctest/">arctest</a></b>(1)</p>
