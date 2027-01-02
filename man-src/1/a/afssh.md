---
title: "afssh(1)"
name: "afssh"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afssh/"
description: "afssh – wrapper around ssh-agent-filter and ssh"
---

<p>afssh – wrapper around ssh-agent-filter and ssh</p> <h2>SYNOPSIS</h2>
<p>afssh [ssh-agent-filter options] – [ssh arguments]</p><p>afssh – [ssh arguments]</p><h2>DESCRIPTION</h2>
<p>afssh (agent filtered ssh) start ssh-agent-filter(1), passing it the arguments given to afssh before the separator --. If there are no arguments before --, <a href="/docs/linux/man/1-whiptail/">whiptail</a>(1) or <a href="/docs/linux/man/1-dialog/">dialog</a>(1) is used to ask the user which keys to forward.</p>
<p>After setting up the ssh-agent-filter(1) <a href="/docs/linux/man/1-ssh/">ssh</a>(1) is started with -A and the rest of the arguments (after --).</p>
<p>When <a href="/docs/linux/man/1-ssh/">ssh</a>(1) exits, the ssh-agent-filter(1) is killed to not leave tons of them idling.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>prints a short usage description, then runs ssh-agent-filter(1) with --help and <a href="/docs/linux/man/1-ssh/">ssh</a>(1) with --help</dd> 
<dt>--</dt> 
<dd>mandatory separator between the options passed to ssh-agent-filter(1) and those passed to <a href="/docs/linux/man/1-ssh/">ssh</a>(1)</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Returns the return value of <a href="/docs/linux/man/1-ssh/">ssh</a>(1) unless setting up the ssh-agent-filter failed, in which case the return value might be any non-zero value.</p> <h2>SEE ALSO</h2>
<p>ssh-agent-filter(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-add/">ssh-add</a>(1), <a href="/docs/linux/man/1-whiptail/">whiptail</a>(1), <a href="/docs/linux/man/1-dialog/">dialog</a>(1)</p> <h2>AUTHORS</h2>
<p>Timo Weingärtner <a href="mailto:timo@tiwe.de">timo@tiwe.de</a>.</p>
