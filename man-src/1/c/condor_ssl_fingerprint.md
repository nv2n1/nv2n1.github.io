---
title: "condor_ssl_fingerprint(1)"
name: "condor_ssl_fingerprint"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_ssl_fingerprint/"
description: "condor_ssl_fingerprint – HTCondor Manual"
---

<p>condor_ssl_fingerprint – HTCondor Manual</p>
<p>list the fingerprint of X.509 certificates for use with SSL authentication</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_ssl_fingerprint [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_ssl_fingerprint</i> parses provided file for X.509 certificcates and prints prints them to <b>stdout</b>. If no file is provided, then it defaults to printing out the user's <b>known_hosts</b> file (typically, in <b>~/.condor/known_hosts</b>).</p>
<p>If a single PEM-formatted X.509 certificate is found, then its fingerprint is printed.</p>
<p>The X.509 fingerprints can be used to verify the authenticity of an SSL authentication with a remote daemon.</p> <h2>EXAMPLES</h2>
<p>To print the fingerprint of a host certificate</p> 
<pre>$ condor_token_list
Header: {&quot;alg&quot;:&quot;HS256&quot;,&quot;kid&quot;:&quot;POOL&quot;} Payload: {&quot;exp&quot;:1565576872,&quot;iat&quot;:1565543872,&quot;iss&quot;:&quot;htcondor.cs.wisc.edu&quot;,&quot;scope&quot;:&quot;condor:\/DAEMON&quot;,&quot;sub&quot;:&quot;k8sworker@wisc.edu&quot;} File: /home/bucky/.condor/tokens.d/token1
Header: {&quot;alg&quot;:&quot;HS256&quot;,&quot;kid&quot;:&quot;POOL&quot;} Payload: {&quot;iat&quot;:1572414350,&quot;iss&quot;:&quot;htcondor.cs.wisc.edu&quot;,&quot;scope&quot;:&quot;condor:\/WRITE&quot;,&quot;sub&quot;:&quot;bucky@wisc.edu&quot;} File: /home/bucky/.condor/tokens.d/token2
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_token_list</i> will exit with a non-zero status value if it fails to read the token directory, tokens are improperly formatted, or if it experiences some other error. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_create(1)</b>, <b>condor_token_fetch(1)</b>, <b>condor_token_request(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
