---

title: "voms-proxy-destroy2(1)"
name: "voms-proxy-destroy2"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-destroy2/"
description: "voms-proxy-destroy – destroys a VOMS proxy"
---

<p>voms-proxy-destroy – destroys a VOMS proxy</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-destroy [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-destroy is intended to be used after a proxy is no longer useful, to destroy it</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix. The options from -help to -out are present for compatibility with grid-proxy-init, and have the exact same meaning. The meaning of the other ones is the following.</p>
<p><b>-help</b> Displays usage</p>
<p><b>-version</b> Displays version</p>
<p><b>-debug</b> Enables extra debug output</p>
<p><b>-q</b> Quiet mode, minimal output</p>
<p><b>-file</b> <i>proxyfile</i> The name of the file containing the proxy, in case it is in a non-standard place.</p>
<p><b>-dry</b> Doesn't actually destroy the proxy.</p>
<p><b>-conf</b> <i>file</i> Read options from <i>file</i>.</p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p>voms-proxy-init(1), voms-proxy-info(1)</p>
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
