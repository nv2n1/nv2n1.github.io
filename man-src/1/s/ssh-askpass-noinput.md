---
title: "ssh-askpass-noinput(1)"
name: "ssh-askpass-noinput"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-askpass-noinput/"
description: "ssh-askpass-noinput – an ssh-askpass implementation for asking allow/deny questions"
---

<p>ssh-askpass-noinput – an ssh-askpass implementation for asking allow/deny questions</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-askpass-noinput text</code></pre><h2>DESCRIPTION</h2>
<p><i>ssh-askpass-noinput</i> is an implementation of <i>ssh-askpass</i>, which does not actually ask for a password; instead, it only asks a binary (allow/deny) question and exits with 0 for allow and 1 for deny.</p>
<p>It is not intended as a general replacement for <i>ssh-askpass</i>, but for special applications that don’t care about a passphrase.</p> <h2>OPTIONS</h2>
<p>As usual with <i>ssh-askpass</i> implementations, <i>ssh-askpass-noinput</i> only takes a single argument, which will be presented as the question.</p> <h2>BACKGROUND AND APPLICATIONS</h2>
<p>Some programs (<i>ssh-agent</i> and <i>ssh-agent-filter</i>) use <i>ssh-askpass</i> to have users confirm actions without entering a passphrase; <i>ssh-agent</i> does this when used via <i>ssh-add</i>’s -c option. They do not indicate that it is a binary question (because in the classical <i>ssh-agent</i> invocation, there is no option to do this), and expect the user to ignore the text input and click “OK” or “Cancel”, whereupon they read the askpass’s exit status.</p>
<p>With programs that are known to only ask those questions, setting SSH_ASKPASS=ssh-askpass-noinput in their environment will make them use this particular implementation for their questions. It should never be installed as /usr/bin/ssh-askpass.</p> <h2>FUTURE</h2>
<p>This solution is obviously a hack, which is needed until a way is established and implemented for <i>ssh-askpass</i> to be used more flexibly.</p> <h2>SEE ALSO</h2>
<p>ssh-agent-filter(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-askpass/">ssh-askpass</a>(1)</p> <h2>AUTHORS</h2>
<p>ssh-askpass-noinput was conceived by chrysn <a href="mailto:chrysn@fsfe.org">chrysn@fsfe.org</a>.</p>
<p>Both the program and this man page are free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>chrysn <a href="mailto:chrysn@fsfe.org">chrysn@fsfe.org</a>.</p>
