---
title: "winpr-hash3(1)"
name: "winpr-hash3"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winpr-hash3/"
description: "winpr-hash – NTLM hashing tool"
---

<p>winpr-hash – NTLM hashing tool</p> <h2>SYNOPSIS</h2>
<pre><code>winpr-hash -u username -p password [-d domain] [-f { default | sam }] [-v { 1 | 2 }]</code></pre><h2>DESCRIPTION</h2>
<p><b>winpr-hash</b> is a small utility that can be used to create a NTLM hash from a username and password pair. The created hash can be outputted as plain hash or in SAM format.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-u username</dt> 
<dd>The username to use.</dd> 
<dt>-p password</dt> 
<dd>Password to use.</dd> 
<dt>-d domain</dt> 
<dd>A optional parameter to specify the domain of the user.</dd> 
<dt>-f format</dt> 
<dd>Specify the output format. The <i>default</i> outputs only the plain NTLM hash. The second output format available is <i>sam</i> which outputs the created hash in a format that it can be used in SAM file: <p>user:domain::hash:::</p> </dd> 
<dt>-v version</dt> 
<dd>Version allows it to specify the NTLM version to use. The default is to use version 1. In case version 2 is used a domain needs to be specified.</dd>
</dl> <h2>EXAMPLES</h2>
<p>winpr-hash -u <i>user</i> -p <i>password</i> -d <i>domain</i> -f <i>sam</i> -v <i>2</i></p>
<p>Create a version <i>2</i> NTLM hash for <i>user</i> with <i>domain</i> and <i>password</i> and output it in <i>sam</i> format.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing or invalid arguments.</dd>
</dl> <h2>AUTHOR</h2>
<p>FreeRDP &lt;team@freerdp.com&gt;</p>
