---
title: "hpct-ssh(1)"
name: "hpct-ssh"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpct-ssh/"
description: "hpct-ssh – HiPerConTracer SSH via Reverse Tunnel"
---

<p><code>hpct-ssh</code> – HiPerConTracer SSH via Reverse Tunnel</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hpct-ssh <var>USER@NODE_ID</var></code></td> <td> <br/> [<code>-c</code> | <code>--copy-id</code>] <br/> [<code>-q</code> | <code>--quiet</code>] [<code>-w</code> | <code>--verbose</code>] <br/> [<code>-</code><code>-</code>] SSH_ARGUMENTS ...</td> </tr>
</table><table> <tr> <td><code>hpct-ssh</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>hpct-ssh</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>hpct-ssh</code> is the HiPerConTracer SSH script. It is to be run on the Collector and provides SSH login via reverse tunnel to a given node.</p> <h2>ARGUMENTS</h2>
<p>The following arguments can be provided:</p>
<dl> 
<dt><var>USER@NODE_ID</var></dt> 
<dd>SSH user name, and node ID of the node to establish a SSH connection to.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Turns off status output.</dd> 
<dt><code>-w</code> | <code>--verbose</code></dt> 
<dd>Turns on status output.</dd> 
<dt><code>-c</code> | <code>--copy-id</code></dt> 
<dd>Calls ssh-copy-id first, in order to configure public/private key-based authentication to the remote node. If successful, SSH is tried. This should provide a password-less login.</dd> 
<dt><code>-</code><code>-</code></dt> 
<dd>All arguments after -- are provided to the SSH call.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command help.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>hpct-ssh</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hpct-ssh user@1000</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-ssh user@1000 --verbose</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-ssh user@1000 --copy-id --verbose</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-ssh user@1000 --quiet -- 'hostname; pactl list sources'</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-ssh --version</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-ssh -h</dt> <dd style="width: auto;"> </dd>
</dl> <h2>NOTES</h2>
<p>This program is part of HiPerConTracer. The latest version of HiPerConTracer can be found on the HiPerConTracer Homepage at <a href="https://www.nntb.no/~dreibh/hipercontracer/">HiPerConTracer Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
