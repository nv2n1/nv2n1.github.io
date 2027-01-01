---
title: "condor_token_create(1)"
name: "condor_token_create"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_create/"
description: "condor_token_create – HTCondor Manual"
---

<p>condor_token_create – HTCondor Manual</p>
<p>given a password file, create an authentication token for the IDTOKENS authentication method</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_create -identity user@domain [-key keyid] [-authz authz ...] [-lifetime value] [-token filename | -file filename] [-debug]</p><p>condor_token_create [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_create</i> will read an HTCondor password file inside the <i>SEC_PASSWORD_DIRECTORY</i> (by default, this is the pool password) and use it to create an authentication token. The authentication token may be subsequently used by clients to authenticate against a remote HTCondor server. Tokens allow fine-grained authentication as individual HTCondor users as opposed to pool password, where anything in possession of the pool password will authenticate as the same user.</p>
<p>An identity must be specified for the token; this will be the client's resulting identity at the remote HTCondor server. If the <b>-lifetime</b> or (one or more) <b>-authz</b> options are specified, the token will contain additional restrictions that limit what the client will be authorized to do. If an attacker is able to access the token, they will be able to authenticate with the identity listed in the token (subject to the restrictions above).</p>
<p>If successful, the resulting token will be sent to <b>stdout</b>. With the <b>-token</b> option, the token will instead be written to the user's token directory (the value may not have any path information). With the <b>-file</b> option, the token will be written to the given file (the value may be an arbitrary filename). If written to <i>SEC_TOKEN_SYSTEM_DIRECTORY</i> (default <b>/etc/condor/tokens.d</b>), then the token can be used for daemon-to-daemon authentication.</p>
<p><i>condor_token_create</i> is only currently supported on Unix platforms.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-authz</b> <i>authz</i></dt> 
<dd>Adds a restriction to the token so it is only valid to be used for a given authorization level (such as <b>READ</b>, <b>WRITE</b>, <b>DAEMON</b>, <b>ADVERTISE_STARTD</b>). If multiple authorizations are needed, then <b>-authz</b> must be specified multiple times. If <b>-authz</b> is not specified, no authorization restrictions are added and authorization will be solely based on the token's identity. <b>NOTE</b> that <b>-authz</b> cannot be used to give an identity additional permissions at the remote host. If the server's admin only permits the user <b>READ</b> authorization, then specifying <b>-authz WRITE</b> in a token will not allow the user to perform writes.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-identity</b> <i>user@domain</i></dt> 
<dd>Set a specific client identity to be written into the token; a client will authenticate as this identity with a remote server.</dd> 
<dt><b>-key</b> <i>keyid</i></dt> 
<dd>Specify a key file to use under the directory specified by the <i>SEC_PASSWORD_DIRECTORY</i> configuration variable. The key name must match a file in the password directory and will be used to sign the resulting token. The file's contents should be randomly generated and must be owned by and readable only by root. If <b>-key</b> is not set, then the default pool password will be used.</dd> 
<dt><b>-lifetime</b> <i>value</i></dt> 
<dd>Specify the lifetime, in seconds, for the token to be valid (the token validity will start when the token is signed). After the lifetime expires, the token cannot be used for authentication. If not specified, the token will contain no lifetime restrictions.</dd> 
<dt><b>-token</b> <i>filename</i></dt> 
<dd>Specifies a filename, relative to the directory in the <i>SEC_TOKEN_DIRECTORY</i> configuration variable (for example, on Linux this defaults to <b>~/.condor/tokens.d</b>), where the resulting token is stored. If not specified, the token will be sent to <b>stdout</b>.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To create a token for <b>jane@cs.wisc.edu</b> with no additional restrictions:</p> 
<pre>$ condor_token_create -identity jane@cs.wisc.edu
eyJhbGciOiJIUzI1NiIsImtpZCI6Il....bnu3NoO9BGM
</pre>
<p>To create a token for <b>worker-node@cs.wisc.edu</b> that may advertise either a <i>condor_startd</i> or a <i>condor_master</i>:</p> 
<pre>$ condor_token_create -identity worker-node@cs.wisc.edu \
                      -authz ADVERTISE_STARTD \
                      -authz ADVERTISE_MASTER
eyJhbGciOiJIUzI1NiIsImtpZC.....8wkstyj_OnM0SHsOdw
</pre>
<p>To create a token for <b>friend@cs.wisc.edu</b> that is only valid for 10 minutes, and then to save it to <b>~/.condor/tokens.d/friend</b>:</p> 
<pre>$ condor_token_create -identity friend@cs.wisc.edu -lifetime 600 -token friend
</pre>
<p>If the administrator would like to create a specific key for signing tokens, <b>token_key</b>, distinct from the default pool password, they would first use <i>condor_store_cred</i> to create the key:</p> 
<pre>$ openssl rand -base64 32 | condor_store_cred -f /etc/condor/passwords.d/token_key
</pre>
<p>Note, in this case, we created a random 32 character key using SSL instead of providing a human-friendly password.</p>
<p>Next, the administrator would run <i>condor_token_create</i>:</p> 
<pre>$ condor_token_create -identity frida@cs.wisc.edu -key token_key
eyJhbGciOiJIUzI1NiIsImtpZCI6I.....eyJpYXQiOUzlN6QA
</pre>
<p>If the <b>token_key</b> file is deleted from the <i>SEC_PASSWORD_DIRECTORY</i>, then all of the tokens issued with that key will be invalidated.</p> <h2>EXIT STATUS</h2>
<p><i>condor_token_create</i> will exit with a non-zero status value if it fails to read the password file, sign the token, write the output, or experiences some other error. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-condor_store_cred/">condor_store_cred</a>(1)</b>, <b>condor_token_fetch(1)</b>, <b>condor_token_request(1)</b>, <b>condor_token_list(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
