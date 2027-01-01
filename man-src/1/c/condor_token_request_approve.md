---
title: "condor_token_request_approve(1)"
name: "condor_token_request_approve"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_request_approve/"
description: "condor_token_request_approve – HTCondor Manual"
---

<p>condor_token_request_approve – HTCondor Manual</p>
<p>approve a token request at a remote daemon</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_request_approve [-reqid val] [-pool pool_name] [-name hostname] [-type type] [-debug]</p><p>condor_token_request_approve [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_request_approve</i> will approve an request for an authentication token queued at a remote daemon. Once approved, the requester will be able to fetch a fully signed token from the daemon and use it to authenticate with the IDTOKENS method.</p>
<p><b>NOTE</b> that any user can request a very powerful token, even allowing them to be the HTCondor administrator; such requests can only be approved by an administrator. Review token requests carefully to ensure you understand what identity you are approving. The only safe way to approve a request is to have the request ID communicated out-of-band and verify it matches the expected, request contents, ensuring the request's authenticity.</p>
<p>By default, users can only approve requests for their own identity (that is, a user authenticating as <b>bucky@cs.wisc.edu</b> can only approve token requests for the identity <b>bucky@cs.wisc.edu</b>). Users with <b>ADMINISTRATOR</b> authorization can approve any request.</p>
<p>If you want to approve multiple requests at once, do not provide the <b>-reqid</b> flag; in that case, the utility will iterate through all known requests.</p>
<p>By default, <i>condor_token_request_approve</i> will query the local <i>condor_collector</i>; by specifying a combination of <b>-pool</b>, <b>-name</b>, or <b>-type</b>, the tool can request tokens in other pools, on other hosts, or different daemon types.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Request a token from the daemon named <i>hostname</i> in the pool. If not specified, the locally-running daemons will be used.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Request a token from a daemon in a non-default pool <i>pool_name</i>.</dd> 
<dt><b>-reqid</b> <i>val</i></dt> 
<dd>Provides the specific request ID to approve. Request IDs should be communicated out of band to the administrator through a trusted channel.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>Request a token from a specific daemon type <i>type</i>. If not given, a <i>condor_collector</i> is used.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To approve the tokens at the default <i>condor_collector</i>, one-by-one:</p> 
<pre>$ condor_token_request_approve
RequestedIdentity = &quot;bucky@cs.wisc.edu&quot;
AuthenticatedIdentity = &quot;anonymous@ssl&quot;
PeerLocation = &quot;192.0.2.42&quot;
ClientId = &quot;bird.cs.wisc.edu-516&quot;
RequestId = &quot;8414912&quot;
To approve, please type 'yes'
yes
Request 8414912 approved successfully.
</pre>
<p>When a token is approved, the corresponding <i>condor_token_request</i> process will complete. Note the printed request includes both the requested identity (which will be written into the issued token) and the authenticated identity of the token requester. In this case, <b>anonymous@ssl</b> indicates the connection was established successfully over SSL but the remote side is anonymous (did not contain a client SSL certificate).</p> <h2>EXIT STATUS</h2>
<p><i>condor_token_request_approve</i> will exit with a non-zero status value if it fails to communicate with the remote daemon. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_request(1)</b>, <b>condor_token_fetch(1)</b>, <b>condor_token_request_auto_approve(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
