---

title: "voms-proxy-init2(1)"
name: "voms-proxy-init2"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-init2/"
description: "voms-proxy-init – create a proxy with VOMS extensions"
---

<p>voms-proxy-init – create a proxy with VOMS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-init [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-init generates a proxy with the VOMS information included in a non critical extension.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix. The options from -help to -out are present for compatibility with grid-proxy-init, and have the exact same meaning. The meaning of the other ones is the following.</p>
<p><b>-help</b></p>
<p><b>-usage</b> Displays usage</p>
<p><b>-version</b></p>
<p>Displays version</p>
<p><b>-debug</b> Enables extra debug output</p>
<p><b>-quiet</b></p>
<p><b>-q</b> Quiet mode, minimal output</p>
<p><b>-verify</b> Verifies proxy</p>
<p><b>-pwstdin</b> Allows passphrase from stdin</p>
<p><b>-limited</b> Creates a limited proxy</p>
<p><b>-hours</b> <i>H</i> Proxy is valid for <i>H</i> hours (default:12) This option is deprecated and is only present for compatibility with grid-proxy-init, since this option does not set the validity of the credentials returned by VOMS. Use -valid instead.</p>
<p><b>-vomslife</b> <i>H</i> Tries to get a pseudo cert with information valid for <i>H</i> hours. The default is &quot;as long as the proxy certificate&quot;. The special value 0 means as long as the server will allow. This option is deprecated, since it does not set the validity of the generated proxy. Use -valid instead.</p>
<p><b>-valid</b> <i>HH:MM</i> This option attempts to set the validity for both the proxy and the credentials returned by the VOMS server. The latter validity may however be shortened due to server policy. This option obsoletes both -hours and -vomslife, and should be used in preference to both</p>
<p><b>-bits</b> <i>B</i> Number of bits in key {0|512|1024|2048|4096}. 0 is a special value which means: same number of bits as in the issuing certificate.</p>
<p><b>-cert</b> <i>certfile</i> Non-standard location of user certificate</p>
<p><b>-key</b> <i>keyfile</i> Non-standard location of user key</p>
<p><b>-certdir</b> <i>certdir</i> Non standard location where the trusted CAs certificates are kept.</p>
<p><b>-out</b> <i>proxyfile</i> Location of new proxy cert</p>
<p><b>-voms</b> <i>voms[:command]</i> Specifies the VOMS server to contact using the nickname <i>voms</i>. It also allows one to send a specific command to the server. The default command is <b>:all</b>, and it gets all group membership information. Other commands are <b>:/Role=rolename</b> which grants the <b>rolename</b> VO-wide role if the server allows it, and <b>:/group/Role=rolename</b> which grants the role <b>rolename</b> only in the group <b>/group</b>, again only if the server allows it.</p>
<p>Example : voms-proxy-init --voms myVO:/myVO/Role=VO-Admin</p>
<p><b>-order</b> <i>fqan</i> Specified fqans, if present, are put on top of the list of attributes returned by the server in the order in which they are passed (using more -order call). The order of the others is not specified. If some of the fqans are not returned no warning is given. Capability selection is not supported.</p>
<p><b>-include</b> <i>file</i> Includes <i>file</i> in the certificate (in a non critical extension)</p>
<p><b>-conf</b> <i>file</i> Read options from <i>file</i>.</p>
<p><b>-confile</b> <i>file</i></p>
<p><b>-userconf</b> <i>file</i></p>
<p><b>-vomses</b> <i>file</i> Specifies the name of a configuration file from which a list of nicknames is read. The format of the file is the following: <i>nick</i> <i>host</i> <i>port</i> <i>subject</i> <i>vo</i> where nick is the nickname, host and port are the hostname and port of the server to contact, subject is the subject of the server's certificate, while vo is the name of the VO that owns the server. The default filenames are $PREFIX/etc/vomses and $HOME/.voms/vomses.</p>
<p>Moreover, permissions must be 644 if a file is specified, and 755 if a directory is specified</p>
<p>The three options are synonyms. -confile and -userconf are deprecated. -vomses should be used instead.</p>
<p><b>-policy</b> The file containing the policy expression.</p>
<p><b>-policy-language</b><i> pl</i></p>
<p><b>-pl</b><i> pl</i> The language in which the policy is expressed. Default is IMPERSONATION_PROXY.</p>
<p><b>-path-length</b> Maximum depth of proxy certfificate that can be signed from this.</p>
<p><b>-globus</b> <i>version</i> This option is obsolete and only present for backwards compatibility with old installations. Currently, its value is ignored.</p>
<p><b>-proxyver</b> Version of the proxy certificate to create. May be 2, 3 or 4. Default value is decided upon underlying globus version.</p>
<p><b>-rfc</b> This option is a synonym of <b>-proxyver 4</b> and it generates a RFC-compliant proxy.</p>
<p><b>-old</b> This option is a synonym of <b>-proxyver 2</b> and it generates a legacy proxy.</p>
<p><b>-target</b> <i>hostname</i> This option targets the generated AC to a specific host. This option may be specified multiple times to allow for multiple hosts.</p>
<p><b>-timeout</b> <i>seconds</i> This option allows one to specify the maximum number of seconds that voms-proxy-init will wait while trying to establish a connection with the server. Its default value is -1 (unlimited).</p>
<p><b>-noregen</b> Use existing proxy to contact the server and to sing the new proxy.</p>
<p><b>-separate</b> <i>file</i> Saves the voms credential on file <i>file</i>.</p>
<p><b>-ignorewarn</b> Ignore all warnings. They are not shown to the user.</p>
<p><b>-failonwarn</b> Warnings become failures. The program will translates all warnings into errors and will react accordingly, by returning a failure itself.</p>
<p><b>-list</b> Instead of producing an attribute certificate, this optin will print on screen a list of all attributes available to the user.</p>
<p><b>-includeac</b> <i>file</i> Adds the VOMS AC in <i>file</i> to the proxy.</p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p>voms-proxy-info(1), voms-proxy-destroy(1)</p>
<p><b>EDT Auth Home page</b>[2]</p>
<p><b>CVSweb</b>[3]</p>
<p><b>RPM repository</b>[4]</p> <h2>AUTHORS</h2>
<p>Vincenzo Ciaschini &lt;Vincenzo.Ciaschini@cnaf.infn.it&gt;.</p>
<p>Valerio Venturi &lt;Valerio.Venturi@cnaf.infn.it&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Members of the EGEE Collaboration. 2004. See the beneficiaries list for details on the copyright holders.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p><b>www.apache.org/licenses/LICENSE-2.0</b>[5]</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>EGEE Bug Tracking Tool</dd>
</dl>
<p>https://savannah.cern.ch/projects/jra1mdw/</p>
<dl> 
<dt> 2.</dt> 
<dd>EDT Auth Home page</dd>
</dl>
<p>http://grid-auth.infn.it</p>
<dl> 
<dt> 3.</dt> 
<dd>CVSweb</dd>
</dl>
<p>http://datagrid.in2p3.fr/cgi-bin/cvsweb.cgi/Auth/voms</p>
<dl> 
<dt> 4.</dt> 
<dd>RPM repository</dd>
</dl>
<p>http://datagrid.in2p3.fr/distribution/autobuild/i386-rh7.3</p>
<dl> 
<dt> 5.</dt> 
<dd>www.apache.org/licenses/LICENSE-2.0</dd>
</dl>
<p>http://www.apache.org/licenses/LICENSE-2.0</p>
