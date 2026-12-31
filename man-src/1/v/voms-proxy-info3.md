---

title: "voms-proxy-info3(1)"
name: "voms-proxy-info3"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voms-proxy-info3/"
description: "voms-proxy-info – prints information about a proxy with VOMS extensions"
---

<p>voms-proxy-info – prints information about a proxy with VOMS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>voms-proxy-info [options]</code></pre><h2>DESCRIPTION</h2>
<p>The voms-proxy-info command prints information about a proxy, including information about the VOMS extension.</p>
<p>The default location of the proxy is</p>
 <pre> /tmp/x509up_u&lt;user_id&gt;</pre> <p>where user_id is the effective user id of the user running the command. A non-standard location for the proxy can be specified using the <b>-file</b> option.</p> <h2>OPTIONS</h2>
<p>Options may be specified indifferently with either a &quot;-&quot; or &quot;--&quot; prefix.</p>
<p><b>--acexists &lt;voname&gt;</b></p>
 <pre>Returns 0 if AC exists corresponding to voname, 1 otherwise</pre> <p><b>--acissuer</b></p>
 <pre>Prints the DN of AC issuer (certificate signer)</pre> <p><b>--acsubject</b></p>
 <pre>Prints the distinguished name (DN) of AC subject</pre> <p><b>--actimeleft</b></p>
 <pre>Prints time (in seconds) until AC expires</pre> <p><b>--all</b></p>
 <pre>All proxy options in a human readable format</pre> <p><b>-b,--bits &lt;B&gt;</b></p>
 <pre>[option to -exists] strength requirement for proxy to be valid</pre> <p><b>--chain</b></p>
 <pre>Prints information about the whole proxy certificate chain (CA excluded)</pre> <p><b>--conf &lt;file&gt;</b></p>
 <pre>Read options from &lt;file&gt;</pre> <p><b>--debug</b></p>
 <pre>Enables extra debug output</pre> <p><b>-e,--exists</b></p>
 <pre>Returns 0 if valid proxy exists, 1 otherwise</pre> <p><b>--file &lt;proxyfile&gt;</b></p>
 <pre>Reads information from file &lt;proxyfile&gt;</pre> <p><b>--fqan</b></p>
 <pre>Prints VOMS fully qualified attribute names (FQANs)</pre> <p><b>--help</b></p>
 <pre>Displays helps and exits</pre> <p><b>--hours &lt;H&gt;</b></p>
 <pre>[option to -exists] time requirement for proxy to be valid (deprecated, use -valid instead)</pre> <p><b>--identity</b></p>
 <pre>Prints the DN of the identity represented by the proxy</pre> <p><b>--issuer</b></p>
 <pre>Prints the proxy issuer DN</pre> <p><b>-k,--keyusage</b></p>
 <pre>Prints content of the KeyUsage extension</pre> <p><b>-p,--path</b></p>
 <pre>Prints the proxy file pathname</pre> <p><b>--serial</b></p>
 <pre>Prints the AC serial number</pre> <p><b>--strength</b></p>
 <pre>Prints the proxy key size (in bits)</pre> <p><b>--subject</b></p>
 <pre>Prints the proxy subject Distinguished name (DN)</pre> <p><b>--text</b></p>
 <pre>Prints all information regarding the certificate</pre> <p><b>--timeleft</b></p>
 <pre>Prints time (in seconds) until proxy expires</pre> <p><b>--type</b></p>
 <pre>Prints the proxy type (full or limited)</pre> <p><b>--uri</b></p>
 <pre>Prints the URI of the VOMS server that issued the attributes</pre> <p><b>--usage</b></p>
 <pre>Displays helps and exits</pre> <p><b>--valid &lt;H:M&gt;</b></p>
 <pre>[option to -exists] time requirement for proxy to be valid</pre> <p><b>--version</b></p>
 <pre>Displays version</pre> <p><b>--vo</b></p>
 <pre>Prints the vo name</pre> <h2>BUGS</h2>
<p>To report bugs or ask for support, use GGUS: <i></i> &lt;https://ggus.eu/pages/home.php&gt;</p> <h2>AUTHORS</h2>
<p>Enrico Vianello <i></i> &lt;enrico.vianello@cnaf.infn.it&gt;</p>
<p>Francesco Giacomini <i></i> &lt;francesco.giacomini@cnaf.infn.it&gt;</p> <h2>SEE ALSO</h2>
<p>voms-proxy-destroy(1), voms-proxy-info(1), <a href="/docs/linux/man/5-vomses/">vomses</a>(5), <a href="/docs/linux/man/5-vomsdir/">vomsdir</a>(5)</p>
