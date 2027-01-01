---
title: "condor_token_request(1)"
name: "condor_token_request"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_request/"
description: "condor_token_request – HTCondor Manual"
---

<p>condor_token_request – HTCondor Manual</p>
<p>interactively request a token from a remote daemon for the IDTOKENS authentication method</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_request [-identity user@domain] [-authz authz ...] [-lifetime value] [-pool pool_name] [-name hostname] [-type type] [-token filename | -file filename]</p><p>condor_token_request [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_request</i> will request an authentication token from a remote daemon. Token requests must be approved by the daemon's administrator using <i>condor_token_request_approve</i>. Unlike <i>condor_token_fetch</i>, the user doesn't need an existing identity with the remote daemon when using <i>condor_token_request</i> (an anonymous method, such as <b>SSL</b> without a client certificate will suffice).</p>
<p>If the request is successfully enqueued, the request ID will be printed to <b>stderr</b>; the administrator will need to know the ID to approve the request. <i>condor_token_request</i> will wait until the request is approved, timing out after an hour.</p>
<p>The token request mechanism provides a powerful way to bootstrap authentication in a HTCondor pool - a remote user can request an identity, verify the authenticity of the request out-of-band with the remote daemon's administrator, and then securely receive their authentication token.</p>
<p>By default, <i>condor_token_request</i> will query the local <i>condor_collector</i>; by specifying a combination of <b>-pool</b>, <b>-name</b>, or <b>-type</b>, the tool can request tokens in other pools, on other hosts, or different daemon types.</p>
<p>If successful, the resulting token will be sent to <b>stdout</b>. With the <b>-token</b> option, the token will instead be written to the user's token directory (the value may not have any path information). With the <b>-file</b> option, the token will be written to the given file (the value may be an arbitrary filename).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-authz</b> <i>authz</i></dt> 
<dd>Adds a restriction to the token so it is only valid to be used for a given authorization level (such as <b>READ</b>, <b>WRITE</b>, <b>DAEMON</b>, <b>ADVERTISE_STARTD</b>). If multiple authorizations are needed, then <b>-authz</b> must be specified multiple times. If <b>-authz</b> is not specified, no authorization restrictions are added and authorization will be solely based on the token's identity. <b>NOTE</b> that <b>-authz</b> cannot be used to give an identity additional permissions at the remote host. If the server's admin only permits the user <b>READ</b> authorization, then specifying <b>-authz WRITE</b> in a token will not allow the user to perform writes.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-identity</b> <i>user@domain</i></dt> 
<dd>Request a specific identity from the daemon; a client using the resulting token will authenticate as this identity with a remote server. If not specified, the token will be issued for the <b>condor</b> identity.</dd> 
<dt><b>-lifetime</b> <i>value</i></dt> 
<dd>Specify the lifetime, in seconds, for the token to be valid (the token validity will start when the token is signed). After the lifetime expires, the token cannot be used for authentication. If not specified, the token will contain no lifetime restrictions.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Request a token from the daemon named <i>hostname</i> in the pool. If not specified, the locally-running daemons will be used.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Request a token from a daemon in a non-default pool <i>pool_name</i>.</dd> 
<dt><b>-token</b> <i>filename</i></dt> 
<dd>Specifies a filename, relative to the directory in the <i>SEC_TOKEN_DIRECTORY</i> configuration variable (defaulting to <b>~/.condor/tokens.d</b>), where the resulting token is stored. If not specified, the token will be sent to <b>stdout</b>.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>Request a token from a specific daemon type <i>type</i>. If not given, a <i>condor_collector</i> is used.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To obtain a token with a lifetime of 10 minutes from the default <i>condor_collector</i> (the token is not returned until the daemon's administrator takes action):</p> 
<pre>$ condor_token_request -lifetime 600
Token request enqueued.  Ask an administrator to please approve request 6108900.
eyJhbGciOiJIUzI1NiIsImtpZCI6IlBPT0wifQ.eyJpYX...ii7lAfCA
</pre>
<p>To request a token from <b>bird.cs.wisc.edu</b> which is limited to <b>READ</b> and <b>WRITE</b>:</p> 
<pre>$ condor_token_request -name bird.cs.wisc.edu \
                       -identity bucky@cs.wisc.edu
                       -authz READ -authz WRITE
Token request enqueued.  Ask an administrator to please approve request 2578154
eyJhbGciOiJIUzI1NiIsImtpZCI6IlBPT0wifQ.eyJpYX...lJTj54
</pre>
<p>To create a token from the collector in the <b>htcondor.cs.wisc.edu</b> pool and then to save it to <b>~/.condor/tokens.d/friend</b>:</p> 
<pre>$ condor_token_request -pool htcondor.cs.wisc.edu \
                     -identity friend@cs.wisc.edu \
                     -lifetime 600 -token friend
Token request enqueued.  Ask an administrator to please approve request 2720841.
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_token_request</i> will exit with a non-zero status value if it fails to request or receive the token. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_create(1)</b>, <b>condor_token_fetch(1)</b>, <b>condor_token_request_approve(1)</b>, <b>condor_token_request_auto_approve(1)</b>, <b>condor_token_list(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
