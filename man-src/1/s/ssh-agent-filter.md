---
title: "ssh-agent-filter(1)"
name: "ssh-agent-filter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-agent-filter/"
description: "ssh-agent-filter – filtering proxy for ssh-agent meant to be forwarded to untrusted servers"
---

<p>ssh-agent-filter – filtering proxy for ssh-agent meant to be forwarded to untrusted servers</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-agent-filter [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>ssh-agent-filter provides the unix domain socket interface of an ssh-agent. By default it forks and outputs shell code setting SSH_AUTH_SOCK and SSH_AGENT_PID, just like ssh-agent does.</p>
<p>It filters each request according to its command line options. No crypto operations are done by ssh-agent-filter; they are delegated to the upstream ssh-agent.</p>
<p>ssh-agent-filter is not meant to be used directly, but through afssh.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b> [ <b>--all-confirmed</b> ]</dt> 
<dd>allow all other keys with confirmation</dd> 
<dt><b>-c</b> [ <b>--comment</b> ] arg</dt> 
<dd>key specified by comment</dd> 
<dt><b>-C</b> [ <b>--comment-confirmed</b> ] arg</dt> 
<dd>key specified by comment, with confirmation</dd> 
<dt><b>-d</b> [ <b>--debug</b> ]</dt> 
<dd>show some debug info, don't fork</dd> 
<dt><b>-f</b> [ <b>--fingerprint</b> ] arg</dt> 
<dd>key specified by pubkey's hex-encoded md5 fingerprint</dd> 
<dt><b>-F</b> [ <b>--fingerprint-confirmed</b> ] arg key specified by pubkey's hex-encoded md5</dt> 
<dd>fingerprint, with confirmation</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>print this help message</dd> 
<dt><b>-k</b> [ <b>--key</b> ] arg</dt> 
<dd>key specified by base64-encoded pubkey</dd> 
<dt><b>-K</b> [ <b>--key-confirmed</b> ] arg</dt> 
<dd>key specified by base64-encoded pubkey, with confirmation</dd> 
<dt><b>-n</b> [ <b>--name</b> ] arg</dt> 
<dd>name for this instance of ssh-agent-filter, for confirmation purposes</dd> 
<dt><b>-V</b> [ <b>--version</b> ]</dt> 
<dd>print version information</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SSH_AUTH_SOCK</dt> 
<dd>socket of upstream ssh-agent</dd> 
<dt>SSH_ASKPASS</dt> 
<dd>command to run for confirmation questions</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Timo Weingärtner.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the Debian BTS at https://bugs.debian.org/ or by mail to timo@tiwe.de.</p> <h2>SEE ALSO</h2>
<p>afssh(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1)</p>
