---

title: "voms-proxy-fake(1)"
name: "voms-proxy-fake"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-fake/"
description: "voms-proxy-fake – create a proxy with VOMS extensions"
---

<p>voms-proxy-fake – create a proxy with VOMS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-fake [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-fake generates a proxy containing arbitrary attributes without contacting the VOMS server.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix.</p>
<p><b>-help</b> Displays usage.</p>
<p><b>-version</b> Displays version.</p>
<p><b>-debug</b> Enables extra debug output.</p>
<p><b>-q</b> Quiet mode, minimal output.</p>
<p><b>-verify</b> Verifies certificate to make proxy for.</p>
<p><b>-pwstdin</b> Allows passphrase from stdin.</p>
<p><b>-limited</b> Creates a limited proxy.</p>
<p><b>-hours</b> <i>H</i> Proxy is valid for <i>H</i> hours (default:12).</p>
<p><b>-vomslife</b> <i>H</i> Tries to get an AC with information valid for <i>H</i> hours. The default is &quot;as long as the proxy certificate&quot;. The special value 0 means as long as the server will allow.</p>
<p><b>-bits</b> <i>B</i> Number of bits in key {0|512|1024|2048|4096}. 0 is a special value which means: same number of bits as in the issuing certificate.</p>
<p><b>-cert</b> <i>certfile</i> Non-standard location of user certificate</p>
<p><b>-key</b> <i>keyfile</i> Non-standard location of user key</p>
<p><b>-certdir</b> <i>certdir</i> Location of trusted certificates dir</p>
<p><b>-out</b> <i>proxyfile</i> Location of new proxy cert</p>
<p><b>-voms</b> <i>voms[:command]</i> Specifies the fake VOMS server that will appear in the attribute certificate. command is ignored and is present for compatibility with voms-proxy-init.</p>
<p><b>-include</b> <i>file</i> Includes <i>file</i> in the certificate (in a non critical extension)</p>
<p><b>-conf</b> <i>file</i> Read options from <i>file</i>.</p>
<p><b>-policy</b> The file containing the policy expression.</p>
<p><b>-policy-language</b><i> pl</i> The language in which the policy is expressed. Default is IMPERSONATION_PROXY.</p>
<p><b>-path-length</b> Maximum depth of proxy certfificate that can be signed from this.</p>
<p><b>-globus</b> <i>version</i> This option is obsolete and only present for backwards compatibility with old installations. Currently, its value is ignored.</p>
<p><b>-proxyver</b> Version of the proxy certificate to create. May be 2 or 3. Default value is decided upon underlying globus version.</p>
<p><b>-separate</b> <i>file</i> Saves the voms credential on file <i>file</i>.</p>
<p><b>-hostcert</b> <i>file</i> The cert that will be used to sign the AC.</p>
<p><b>-hostkey</b> <i>file</i> The key thet will be used to sign the AC.</p>
<p><b>-fqan</b> <i>file</i> The string that will be included in the AC as the granted FQAN.</p>
<p><b>-newformat</b></p>
<p>This forces the server to generate ACs in the new (correct) format. This is meant as a compatibility feature to ease migration while the servers upgrade to the new version.</p>
<p><b>-newsubject</b> <i>newdn</i></p>
<p>The created proxy will have <i>newdn</i> as subject rather than what is would normally have depending on the specific version of proxy created. Non-printable characters may be specified via the '\XX' encoding, where XX are two hexadecimal characters.</p>
<p><b>-newissuer</b> <i>newdn</i></p>
<p>The created proxy will have <i>newdn</i> as issuer rather than what is would normally have depending on the specific version of proxy created. Non-printable characters may be specified via the '\XX' encoding, where XX are two hexadecimal characters.</p>
<p><b>-newserial</b> <i>newserial</i></p>
<p>The created proxy will have the <i>newserial</i> as its serial number. The new serial number will have to be specified as an hex representation. Any length is possible. If this option is not specified, voms-proxy-fake will choose the serial number.</p>
<p><b>-pastac</b> <i>timespec</i></p>
<p>The created AC will have its validity start in the past, as specified by <i>timespec</i>.</p>
<p>The format of <i>timespec</i> is one of: <i>seconds</i>, <i>hours:minutes</i>, <i>hours:minutes:seconds</i></p>
<p><b>-pastproxy</b> <i>timespec</i></p>
<p>The created proxy will have its validity start in the past as specified by <i>timespec</i></p>
<p>The format of <i>timespec</i> is one of: <i>seconds</i>, <i>hours:minutes</i>, <i>hours:minutes:seconds</i></p>
<p><b>-nscert</b> <i>bit,...,bit</i></p>
<p>The created proxy will have the specified bits in the Netscape Certificate Extension. Acceptable values for <i>bit</i> are: client, server, email, objsign, sslCA, emailCA, objCA. The default value is not to have this extension.</p>
<p><b>-extkeyusage</b> <i>bit,...,bit</i></p>
<p>The created proxy will have the specified bits in the Extended Key Usage Extension. Acceptable values for <i>bit</i> are: serverAuth, clientAuth, codeSigning, emailProtection, timeStamping, msCodeInd, msCodeCom, msCTLSign, msSGC, msEFS, nsSGC, deltaCRL. The default value is not to have this extensions.</p>
<p><b>-keyusage</b> <i>bit,...,bit</i></p>
<p>The created proxy will have the specified bits in the Key Usage Extensions. Acceptable values for <i>bit</i> are: digitalSignature, nonRepudiation, keyEncipherment, dataEncipherment, keyAgreement, keyCertSign, cRLSign, encipherOnly, decipherOnly. The default value is to copy this extensions from the issuer certificate while removing the keyCertSign and nonRepudiation bits if present.</p>
<p><b>-selfsigned</b></p>
<p>The created certificate will be a self-signed certificate and have a CA=true bit in the Basic constraints Exception.</p>
<p><b>-extension</b> <i>oid[/criticality]value</i></p>
<p>This option allows one to specify additional extensions to be put in the created certificate.</p>
<p><i>oid</i> is the Object Identifier of the extensions. Any OID may be used even if it is not already known in advance. This must always be specified. There is no default.</p>
<p><i>criticality</i> specifies whether the extensions is critical or not, and it must be either <i>true</i> or <i>false</i>. If absent, it defaults to <i>false</i>.</p>
<p><i>value</i> is the value of the extensions. It is composed by two subfields, <i>type</i> and <i>content</i>. <i>type</i> is a single character, and specifies how the <i>content</i> is interpreted. ':' means that <i>content</i> is a text string to be included as is. '~' means that <i>content</i> is an hex representation of the string. '+' means that <i>content</i> is the name of a file which will contain the actual data.</p>
<p><b>-acextension</b> <i>oid[/criticality]value</i></p>
<p>This option allows one to specify additional extensions to be put in the created attribute certificate.</p>
<p><i>oid</i> is the Object Identifier of the extensions. Any OID may be used even if it is not already known in advance. This must always be specified. There is no default.</p>
<p><i>criticality</i> specifies whether the extensions is critical or not, and it must be either <i>true</i> or <i>false</i>. If absent, it defaults to <i>false</i>.</p>
<p><i>value</i> is the value of the extensions. It is composed by two subfields, <i>type</i> and <i>content</i>. <i>type</i> is a single character, and specifies how the <i>content</i> is interpreted. ':' means that <i>content</i> is a text string to be included as is. '~' means that <i>content</i> is an hex representation of the string. '+' means that <i>content</i> is the name of a file which will contain the actual data.</p>
<p><b>-ga</b> <i>id</i> = <i>value</i> <i>[(qualifier)]</i></p>
<p>This option adds the generic attribute specified to the AC generated. Please note that spaces before and after the '=' char are swallowed in the command line.</p>
<p><b>-voinfo</b> <i>file</i></p>
<p>The file <i>file</i> contains information for additional ACs that should be included in the created proxy. ACs specified via the -voinfo option shall be added before ACs specified via the command line options.</p>
<p>The format of the file is the following:</p>
<p>[<i>voname</i>]</p>
<p><i>parameter</i>=<i>value</i></p>
<p><i>parameter</i>=<i>value</i></p>
<p><i>...</i></p> <h2>BUGS</h2>
<p><b>EGEE Bug Tracking Tool</b>[1]</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-voms-proxy-fake/">voms-proxy-fake</a>(1), voms-proxy-init(1), voms-proxy-info(1), voms-proxy-destroy(1)</p>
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
