---
title: "condor_token_request_list(1)"
name: "condor_token_request_list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_request_list/"
description: "condor_token_request_list – HTCondor Manual"
---

<p>condor_token_request_list – HTCondor Manual</p>
<p>list all token requests at a remote daemon</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_request_list [-pool pool_name] [-name hostname] [-type type] [-json] [-debug]</p><p>condor_token_request_list [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_request_list</i> will list all requests for tokens currently queued at a remote daemon. This allows the administrator to review token requests; these requests may be subsequently approved with an invocation of <i>condor_token_request_approve</i>.</p>
<p>An individual with <b>ADMINISTRATOR</b> authorization may see all queued token requests; otherwise, users can only see token requests for their own identity.</p>
<p>By default, <i>condor_token_request_list</i> will query the local <i>condor_collector</i>; by specifying a combination of <b>-pool</b>, <b>-name</b>, or <b>-type</b>, the tool can request tokens in other pools, on other hosts, or different daemon types.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Request a token from the daemon named <i>hostname</i> in the pool. If not specified, the locally-running daemons will be used.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Request a token from a daemon in a non-default pool <i>pool_name</i>.</dd> 
<dt><b>-json</b></dt> 
<dd>Causes all pending requests to be printed as JSON objects.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>Request a token from a specific daemon type <i>type</i>. If not given, a <i>condor_collector</i> is used.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To list the tokens at the default <i>condor_collector</i>:</p> 
<pre>$ condor_token_request_list
RequestId = &quot;4303687&quot;
ClientId = &quot;worker0000.wisc.edu-960&quot;
PeerLocation = &quot;192.0.2.13&quot;
AuthenticatedIdentity = &quot;anonymous@ssl&quot;
RequestedIdentity = &quot;condor@cs.wisc.edu&quot;
LimitAuthorization = &quot;ADVERTISE_STARTD&quot;
RequestedIdentity = &quot;bucky@cs.wisc.edu&quot;
AuthenticatedIdentity = &quot;bucky@cs.wisc.edu&quot;
PeerLocation = &quot;192.0.2.211&quot;
ClientId = &quot;desktop0001.wisc.edu-712&quot;
RequestId = &quot;4413973&quot;
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_token_request_list</i> will exit with a non-zero status value if it fails to communicate with the remote daemon or fails to authenticate. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_request(1)</b>, <b>condor_token_request_approve(1)</b>, <b>condor_token_list(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
