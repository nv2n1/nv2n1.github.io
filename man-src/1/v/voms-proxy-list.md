---

title: "voms-proxy-list(1)"
name: "voms-proxy-list"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-list/"
description: "voms-proxy-list – Shows a list of all available attributes from a specified server"
---

<p>voms-proxy-list – Shows a list of all available attributes from a specified server</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-list [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-list prints on screen a list of all available attributes from a specified proxy server.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix. The options from -help to -out are present for compatibility with grid-proxy-init, and have the exact same meaning. The meaning of the other ones is the following.</p>
<p><b>-help</b> Displays usage</p>
<p><b>-version</b> Displays version</p>
<p><b>-debug</b> Enables extra debug output</p>
<p><b>-q</b> Quiet mode, minimal output</p>
<p><b>-verify</b> Verifies certificate to make proxy for</p>
<p><b>-pwstdin</b> Allows passphrase from stdin</p>
<p><b>-cert</b> <i>certfile</i> Non-standard location of user certificate</p>
<p><b>-key</b> <i>keyfile</i> Non-standard location of user key</p>
<p><b>-certdir</b> <i>certdir</i> Non standard location where the trusted CAs certificates are kept.</p>
<p><b>-out</b> <i>proxyfile</i> Location of new proxy cert</p>
<p><b>-voms</b> <i>voms</i> Specifies the VOMS server to contact using the nickname <i>voms</i>.</p>
<p>Example : voms-proxy-list --voms myVO</p>
<p><b>-conf</b> <i>file</i> Read options from <i>file</i>.</p>
<p><b>-confile</b> <i>file</i></p>
<p><b>-userconf</b> <i>file</i></p>
<p><b>-vomses</b> <i>file</i> Specifies the name of a configuration file from which a list of nicknames is read. The format of the file is the following: <i>nick</i> <i>host</i> <i>port</i> <i>subject</i> <i>vo</i> Where nick is the nickname, host and port are the hostname and port of the server to contact, subject is the subject of the server's certificate, while vo is the name of the VO that owns the server. The default filenames are $PREFIX/etc/vomses and $HOME/.glite/vomses.</p>
<p>Moreover, permissions must be 644 if a file is specified, and 755 if a directory is specified</p>
<p>The three options are synonyms. -confile and -userconf are deprecated. -vomses should be used instead.</p>
<p><b>-globus</b> <i>version</i> This option is obsolete and only present for backwards compatibility with old installations. Currently, its value is ignored.</p>
<p><b>-noregen</b> Use existing proxy to contact the server and to sing the new proxy.</p>
<p><b>-ignorewarn</b> Ignore all warnings. They are not shown to the user.</p>
<p><b>-failonwarn</b> Warnings become failures. The program will translates all warnings into errors and will react accordingly, by returning a failure itself.</p>
<p><b>-list</b> Instead of producing an attribute certificate, this optin will print on screen a list of all attributes available to the user. This is a no-op</p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-voms-proxy-list/">voms-proxy-list</a>(1), voms-proxy-init(1), voms-proxy-info(1), voms-proxy-destroy(1)</p>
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
