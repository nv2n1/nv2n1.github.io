---
title: "condor_token_list(1)"
name: "condor_token_list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_list/"
description: "condor_token_list – HTCondor Manual"
---

<p>condor_token_list – HTCondor Manual</p>
<p>list all available tokens for IDTOKENS auth</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_list [-dir directory]</p><p>condor_token_list -help</p><h2>DESCRIPTION</h2>
<p><i>condor_token_list</i> parses the tokens available to the current user and prints them to <b>stdout</b>.</p>
<p>The tokens are stored in files in the directory referenced by <i>SEC_TOKEN_DIRECTORY</i>; multiple tokens may be saved in each file (one per line).</p>
<p>The output format is a list of the deserialized contents of each token, along with the file name containing the token, one per line. It should not be considered machine readable and will be subject to change in future release of HTCondor.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-dir</b></dt> 
<dd>Read tokens from an alternate directory.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To list all tokens as the current user:</p> 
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
