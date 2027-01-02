---
title: "msva-query-agent(1)"
name: "msva-query-agent"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msva-query-agent/"
description: "msva-query-agent – query a Monkeysphere Validation Agent"
---

<p>msva-query-agent – query a Monkeysphere Validation Agent</p> <h2>SYNOPSIS</h2>
<p>msva-query-agent CONTEXT PEER PKC_TYPE [PEER_TYPE] &lt; /path/to/public_key_carrier</p><p>msva-query-agent CONTEXT PEER PKC_TYPE PEER_TYPE PKC_DATA</p><p>msva-query-agent --version</p><h2>ABSTRACT</h2>
<p>msva-query-agent validates certificates for a given use by querying a running Monkeysphere Validation Agent.</p> <h2>USAGE</h2>
<p>msva-query-agent reads a certificate from standard input, and posts it to the running Monkeysphere Validation Agent. The return code indicates the validity (as determined by the agent) of the certificate for the specified purpose. The agent's return message (if any) is emitted on stdout.</p>
<p>The various arguments are:</p>
<dl> 
<dt>CONTEXT</dt> 
<dd>Context in which the certificate is being validated (e.g. 'https', 'ssh', 'ike')</dd> 
<dt>PEER</dt> 
<dd>The name of the intended peer. When validating a certificate for a service, supply the host's full DNS name (e.g. 'foo.example.net')</dd> 
<dt>PKC_TYPE</dt> 
<dd>The format of public key carrier data provided on standard input (e.g. 'x509der', 'x509pem', 'opensshpubkey', 'rfc4716', 'openpgp4fpr')</dd> 
<dt>PEER_TYPE</dt> 
<dd>The type of peer we are inquiring about (e.g. 'client', 'server', 'peer'). This argument is optional and defaults will be used (based on CONTEXT) if it is not supplied.</dd> 
<dt>PKC_DATA</dt> 
<dd>This is the actual public key carrier data itself. If less than five arguments are given, then the PKC_DATA is expected on stdin. If five arguments are given, the fifth argument is interpreted as the PKC_DATA. This is likely only useful for supplying an OpenPGP fingerprint with the 'openpgp4fpr' type.</dd>
</dl> <h2>RETURN CODE</h2>
<p>If the certificate is valid for the requested peer in the given context, the return code is 0. Otherwise, the return code is 1.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>msva-query-agent's behavior is controlled by environment variables:</p>
<dl> 
<dt>MONKEYSPHERE_VALIDATION_AGENT_SOCKET</dt> 
<dd>Socket over which to query the validation agent. If unset, the default value is 'http://127.0.0.1:8901'.</dd> 
<dt>MSVA_LOG_LEVEL</dt> 
<dd>Log messages about its operation to stderr. MSVA_LOG_LEVEL controls its verbosity, and should be one of (in increasing verbosity): silent, quiet, fatal, error, info, verbose, debug, debug1, debug2, debug3. Default is 'error'.</dd>
</dl> <h2>COMMUNICATION PROTOCOL DETAILS</h2>
<p>Communications with the Monkeysphere Validation Agent are in the form of JSON requests over plain HTTP. Responses from the agent are also JSON objects. For details on the structure of the requests and responses, please see http://web.monkeysphere.info/validation-agent/protocol</p> <h2>SEE ALSO</h2>
<p><b>msva-perl</b>(1), <b><a href="/docs/linux/man/1-monkeysphere/">monkeysphere</a></b>(1), <b><a href="/docs/linux/man/7-monkeysphere/">monkeysphere</a></b>(7)</p> <h2>BUGS AND FEEDBACK</h2>
<p>Bugs or feature requests for msva-perl and associated tools should be filed with the Monkeysphere project's bug tracker at https://labs.riseup.net/code/projects/monkeysphere/issues/</p> <h2>AUTHORS AND CONTRIBUTORS</h2>
<p>Jameson Graef Rollins &lt;jrollins@finestructure.net&lt;gt&gt; Daniel Kahn Gillmor &lt;dkg@fifthhorseman.net&lt;gt&gt;</p>
<p>The Monkeysphere Team http://web.monkeysphere.info/</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2010, Jameson Graef Rollins and others from the Monkeysphere team. msva-query-agent is free software, distributed under the GNU Public License, version 3 or later.</p>
