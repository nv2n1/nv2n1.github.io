---
title: "condor_token_fetch(1)"
name: "condor_token_fetch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_fetch/"
description: "condor_token_fetch – HTCondor Manual"
---

<p>condor_token_fetch – HTCondor Manual</p>
<p>obtain a token from a remote daemon for the IDTOKENS authentication method</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_fetch [-authz authz ...] [-lifetime value] [-pool pool_name] [-name hostname] [-type type] [-token filename | -file filename] [-key signing_key]</p><p>condor_token_fetch [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_fetch</i> will attempt to fetch an authentication token from a remote daemon. If successful, the identity embedded in the token will be the same as client's identity at the remote daemon.</p>
<p>Authentication tokens are a useful mechanism to limit an identity's authorization or to establish an alternate authentication method. For example, an administrator may utilize <i>condor_token_fetch</i> to create a token for a monitoring host that is limited to only the <b>READ</b> authorization. A user may use <i>condor_token_fetch</i> while they are logged in to a submit host then use the resulting token to submit remotely from their personal laptop.</p>
<p>If the <b>-lifetime</b> or (one or more) <b>-authz</b> options are specified, the token will contain additional restrictions that limit what the client will be authorized to do.</p>
<p>By default, <i>condor_token_fetch</i> will query the local <i>condor_schedd</i>; by specifying a combination of <b>-pool</b>, <b>-name</b>, or <b>-type</b>, the tool can request tokens in other pools, on other hosts, or different daemon types.</p>
<p>If successful, the resulting token will be sent to <b>stdout</b>. With the <b>-token</b> option, the token will instead be written to the user's token directory (the value may not have any path information). With the <b>-file</b> option, the token will be written to the given file (the value may be an arbitrary filename).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-authz</b> <i>authz</i></dt> 
<dd>Adds a restriction to the token so it is only valid to be used for a given authorization level (such as <b>READ</b>, <b>WRITE</b>, <b>DAEMON</b>, <b>ADVERTISE_STARTD</b>). If multiple authorizations are needed, then <b>-authz</b> must be specified multiple times. If <b>-authz</b> is not specified, no authorization restrictions are added and authorization will be solely based on the token's identity. <b>NOTE</b> that <b>-authz</b> cannot be used to give an identity additional permissions at the remote host. If the server's admin only permits the user <b>READ</b> authorization, then specifying <b>-authz WRITE</b> in a token will not allow the user to perform writes.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-lifetime</b> <i>value</i></dt> 
<dd>Specify the lifetime, in seconds, for the token to be valid (the token validity will start when the token is signed). After the lifetime expires, the token cannot be used for authentication. If not specified, the token will contain no lifetime restrictions.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Request a token from the daemon named <i>hostname</i> in the pool. If not specified, the locally-running daemons will be used.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Request a token from a daemon in a non-default pool <i>pool_name</i>.</dd> 
<dt><b>-token</b> <i>filename</i></dt> 
<dd>Specifies a filename, relative to the directory in the <i>SEC_TOKEN_DIRECTORY</i> configuration variable (defaulting to <b>~/.condor/tokens.d</b>), where the resulting token is stored. If not specified, the token will be sent to <b>stdout</b>.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>Request a token from a specific daemon type <i>type</i>. If not given, a <i>condor_schedd</i> is used.</dd> 
<dt><b>-key</b> <i>signing_key</i></dt> 
<dd>Request a token signed by the signing key named <i>signing_key</i>. If not given, the daemon's default key will be used.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To obtain a token with a lifetime of 10 minutes from the default <i>condor_schedd</i>:</p> 
<pre>$ condor_token_fetch -lifetime 600
eyJhbGciOiJIUzI1NiIsImtpZCI6IlBPT0wifQ.eyJpYX...ii7lAfCA
</pre>
<p>To request a token from <b>bird.cs.wisc.edu</b> which is limited to <b>READ</b> and <b>WRITE</b>:</p> 
<pre>$ condor_token_fetch -name bird.cs.wisc.edu \
                      -authz READ -authz WRITE
eyJhbGciOiJIUzI1NiIsImtpZCI6IlBPT0wifQ.eyJpYX...lJTj54
</pre>
<p>To create a token from the collector in the <b>htcondor.cs.wisc.edu</b> pool and then to save it to <b>~/.condor/tokens.d/friend</b>:</p> 
<pre>$ condor_token_fetch -identity friend@cs.wisc.edu -lifetime 600 -token friend
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_token_fetch</i> will exit with a non-zero status value if it fails to request or read the token. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_create(1)</b>, <b>condor_token_request(1)</b>, <b>condor_token_list(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
