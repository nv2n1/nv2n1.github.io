---

title: "voms-proxy-info2(1)"
name: "voms-proxy-info2"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-info2/"
description: "voms-proxy-info – prints information about a proxy with VOMS extensions"
---

<p>voms-proxy-info – prints information about a proxy with VOMS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-info [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-info command pritns information about a proxy, including information about the VOMS extension.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix. The options from -help to -out are present for compatibility with grid-proxy-init, and have the exact same meaning. The meaning of the other ones is the following.</p>
<p><b>-help</b></p>
<p><b>-usage</b> Displays usage.</p>
<p><b>-version</b> Displays version.</p>
<p><b>-debug</b> Enables extra debug output. This is for bug reports only. Users must not rely on the extra output printed by this option.</p>
<p><b>-file</b> <i>proxyfile</i> The name of the file containing the proxy, in case it is in a non-standard place.</p>
<p><b>-chain</b> Prints information about the proxy's certificate chain.</p>
<p><b>-subject</b> Prints the DN of the proxy's subject.</p>
<p><b>-issuer</b> Prints the DN of the proxy's issuer.</p>
<p><b>-identity</b> Prints the DN of the iodentity represented by the proxy. This is synonimous</p>
<p><b>-type</b> Print the proxy's type (limited or not)</p>
<p><b>-strength</b> Prints the proxy's strength. I.e. the number of bits in the key.</p>
<p><b>-valid</b> Print validity times.</p>
<p><b>-timeleft</b> Prints how much time is left (in seconds) instead of the end time of the proxy. This option implies -valid</p>
<p><b>-all</b> Prints everything.</p>
<p><b>-fqan</b> Prints the VOMS attributes in the FQAN format. Default</p>
<p><b>-exists</b> <i>-bits N</i> <i>-hours H</i> Verifies if the proxy is valid for at least other H hours and has a key of at least N bits.</p>
<p><b>-acexists</b> <i>voname</i> Verifies if an AC for the VO specified is present in the proxy.</p>
<p><b>-conf</b> <i>file</i> Read options from <i>file</i>.</p>
<p><b>-text</b> Prints the certificate to standard output.</p>
<p><b>-path</b> Prints the full path name of the proxy file.</p>
<p><b>-vo</b> Prints the names of the VOs whose AC are present in the proxy</p>
<p><b>-acsubject</b> Prints the subject of the owners of the ACs in the proxy.</p>
<p><b>-acissuer</b> Prints the issuer of the owners of the ACs in the proxy.</p>
<p><b>-actimeleft</b> Prints how much time is left (in seconds) instead of the end time of the AC.</p>
<p><b>-serial</b> Prints the serial number of each AC present in the proxy.</p>
<p><b>-dont-verify-ac</b> Skips the AC verification step. Warning! Data printed when this option is specified may not be reliable.</p>
<p><b>-targets</b> Prints the list of hosts to which the AC has been targeted.</p>
<p><b>-included-file</b> In case the proxy included a user-specified file, this option prints it to screen.</p>
<p><b>-uri</b> Prints the URI of the serve which issued this AC.</p>
<p><b>-keyusage</b> Print the content of the KeyUsage extension of the certificate.</p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p>voms-proxy-init(1), voms-proxy-destroy(1)</p>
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
