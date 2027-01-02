---
title: "solisten-bpfcc(8)"
name: "solisten-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-solisten-bpfcc/"
description: "solisten – Trace listening socket"
---

<p>solisten – Trace listening socket</p> <h2>SYNOPSIS</h2>
<pre><code>usage: solisten [-h] [--show-netns] [-p PID] [-n NETNS]</code></pre><h2>DESCRIPTION</h2>
<p>All IPv4 and IPv6 listen attempts are traced, even if they ultimately fail or the listening program is not willing to accept().</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--show-netns</b></dt> 
<dd>show network namespace</dd> 
<dt><b>-p</b> PID, <b>--pid</b> PID</dt> 
<dd>trace this PID only</dd> 
<dt><b>-n</b> NETNS, <b>--netns</b> NETNS</dt> 
<dd>trace this Network Namespace only</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Stream socket listen:</dt> 
<dd># <b>solisten</b></dd> 
<dt>Stream socket listen for specified PID only</dt> 
<dd># <b>solisten -p 1234</b></dd> 
<dt>Stream socket listen for the specified network namespace ID only</dt> 
<dd># <b>solisten --netns 4242</b></dd> 
<dt>Show network ns ID (useful for containers)</dt> 
<dd># <b>solisten --show-netns</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p>
