---
title: "runq.sendmail(8)"
name: "runq-sendmail"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runq-sendmail/"
description: "runq – run the sendmail queue"
---

<p>runq – run the sendmail queue</p> <h2>SYNOPSIS</h2>
<pre><code>runq
runq sendmail options
runq { --help, --version }</code></pre><h2>DESCRIPTION</h2>
<p>This <b>runq</b> command is a wrapper around sendmail which tells it to run the mail queue in the background.</p> <h2>OPTIONS</h2>
<p>When called with exactly one argument, the following options are handled internally:</p>
<dl> 
<dt><i>--help</i></dt> 
<dd>Print a usage message on standard output and exit successfully.</dd> 
<dt><i>--version</i></dt> 
<dd>Print version information on standard output then exit successfully.</dd>
</dl>
<p>In other cases, the options are simply passed on to <b>sendmail -q.</b></p> <h2>SEE ALSO</h2>
<p><b>sendmail</b>(8).</p>
