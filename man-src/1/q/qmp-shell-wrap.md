---
title: "qmp-shell-wrap(1)"
name: "qmp-shell-wrap"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmp-shell-wrap/"
description: "qmp-shell-wrap – QEMU + qmp-shell launcher utility"
---

<p>qmp-shell-wrap – QEMU + qmp-shell launcher utility</p> <h2>SYNOPSIS</h2>
<pre><code>qmp-shell-wrap [-h] [-H] [-v] [-p] [-l LOGFILE] ...</code></pre><h2>DESCRIPTION</h2>
<p>Launch QEMU and connect to it with qmp-shell in a single command. CLI arguments will be forwarded to qemu, with additional arguments added to allow qmp-shell to then connect to the recently launched QEMU instance.</p> <dl> 
<dt><b>positional arguments:</b></dt> 
<dd>command QEMU command line to invoke</dd> 
<dt><b>optional arguments:</b></dt> 

</dl> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-H<b>,</b><b> --hmp</b></b></dt> 
<dd>Use HMP interface</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Verbose (echo commands sent and received)</dd> 
<dt><b>-p<b>,</b><b> --pretty</b></b></dt> 
<dd>Pretty-print JSON</dd> 
<dt><b>-l</b><i> LOGFILE,<b></b></i><b><b> --logfile</b></b><i><b> LOGFILE</b></i></dt> 
<dd>Save log of all QMP messages to PATH</dd>
</dl>
<h3>Usage</h3>
<p>Prepend &quot;qmp-shell-wrap&quot; to your usual QEMU command line:</p> 
<pre>&gt; qmp-shell-wrap qemu-system-x86_64 -M q35 -m 4096 -display none
Welcome to the QMP low-level shell!
Connected
(QEMU)
</pre>
<h2>SEE ALSO</h2>
<p>Refer to qmp-shell(1) for information on syntax and operation of the qmp-shell utility itself.</p> <h2>Author</h2>
<p>The QEMU Project authors</p> <h2>Copyright</h2>
<p>2009-2022, QEMU Project</p>
