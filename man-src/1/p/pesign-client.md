---
title: "pesign-client(1)"
name: "pesign-client"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pesign-client/"
description: "pesign-client – tool for signing UEFI applications with a pesign server"
---

<p><code>pesign-client</code> – tool for signing UEFI applications with a <b>pesign</b> server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pesign-client</code></td> <td>[<code>-i</code> <var>file</var>] [<code>-o</code> <var>file</var>] [<code>-e</code> <var>file</var>] [<code>-t</code> <var>token</var>] [<code>-c</code> <var>nickname</var>] ⟨[<code>-k</code> |] [<code>-q</code> |] [<code>-s</code> |] [<code>-u</code>]⟩ [<code>-f</code> <var>fd</var>] [<code>-F</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pesign-client</code> is a command line tool for manipulating signatures and cryptographic digests of UEFI applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code> <var>file</var> | <code>--infile</code> <var>file</var></dt> 
<dd>The input binary <var>file</var> to be signed with <code>--sign</code></dd> 
<dt><code>-o</code> <var>file</var> | <code>--outfile</code> <var>file</var></dt> 
<dd>The output binary <var>file</var> to be signed with <code>--sign</code></dd> 
<dt><code>-e</code> <var>file</var> | <code>--export</code> <var>file</var></dt> 
<dd>Export signature from <code>--sign</code> to <var>file</var></dd> 
<dt><code>-t</code> <var>token</var> | <code>--token</code> <var>token</var></dt> 
<dd>Sign using NSS token <var>token</var></dd> 
<dt><code>-c</code> <var>nickname</var> | <code>--certificate</code> <var>nickname</var></dt> 
<dd>Sign using NSS certificate <var>nickname</var></dd> 
<dt><code>-k</code> | <code>--kill</code></dt> 
<dd>Kill the <b>pesign</b> server</dd> 
<dt><code>-q</code> | <code>--is-unlocked</code></dt> 
<dd>Query the lock status of the token specified by <code>--token</code></dd> 
<dt><code>-s</code> | <code>--sign</code></dt> 
<dd>Sign the file specified by <code>--infile</code></dd> 
<dt><code>-u</code> | <code>--unlock</code></dt> 
<dd>Unlock the token specified with <code>--token</code> using the PIN read from <code>--pinfd</code> or <code>--pinfile</code>, or specified by <code>PESIGN_TOKEN_PIN</code></dd> 
<dt><code>-f</code> <var>fd</var> | <code>--pinfd</code> <var>fd</var></dt> 
<dd>File descriptor to read the PIN from for <code>--unlock</code></dd> 
<dt><code>-F</code> <var>file</var> | <code>--pinfile</code> <var>file</var></dt> 
<dd>File to read the PIN from for unlock</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>PESIGN_TOKEN_PIN</code></dt> 
<dd>PIN for use with <code>--unlock</code> for the token specified by <code>-fl</code> <code>-token</code></dd>
</dl> <h2>SEE ALSO</h2>
<p>pesign(1), <a href="/docs/linux/man/1-certutil/">certutil</a>(1)</p> <h2>AUTHORS</h2>
<p>Peter Jones</p>
