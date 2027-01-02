---
title: "caffeinate(1)"
name: "caffeinate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caffeinate/"
description: "caffeinate – inhibit desktop idleness while a command runs"
---

<p>caffeinate – inhibit desktop idleness while a command runs</p> <h2>SYNOPSIS</h2>
<pre><code>caffeinate COMMAND [ARGUMENT...]</code></pre><h2>DESCRIPTION</h2>
<p>Caffeinate runs the given command and prevents the desktop becoming idle while it is run, hence stops the screensaver, screen lock or automatic suspend activating even if the machine is not being used.</p>
<p>It is usually more convenient to use the fully-automatic caffeine(1); caffeinate may be useful when it is impractical or impossible to run a program in full-screen mode, or to prevent automatic suspend kicking in during a long-running unattended command, such as a system update.</p>
<p>Note, when using caffeinate with cron(1) or another task scheduler, it is important to ensure that the <b>DISPLAY</b> environment variable is correctly set for the task. For many setups, <b>DISPLAY=:0</b> (or whatever your current value of <b>DISPLAY</b> is) will work; for cron, simply prepend this setting to the command.</p> <h2>SEE ALSO</h2>
<p><b>caffeine</b>(1), <b>caffeine-indicator</b>(1)</p> <h2>AUTHORS</h2>
<p>Reuben Thomas &lt;rrt@sc3d.org&gt;</p>
