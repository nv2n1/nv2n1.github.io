---
title: "vlock-main(8)"
name: "vlock-main"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vlock-main/"
description: "vlock-main – lock current virtual console"
---

<p>vlock-main – lock current virtual console</p> <h2>SYNOPSIS</h2>
<pre><code>vlock-main [plugins...]</code></pre><h2>DESCRIPTION</h2>
<p><b>vlock-main</b> is part of <a href="/docs/linux/man/1-vlock/">vlock</a>(1), the Virtual Console locking program for Linux. It locks the current session and will only exit if the current user can authenticate themselves. The root user will also be able to unlock the session, unless disabled at compile time. The command line arguments specify plugins that should be loaded by vlock-main. See <a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a>(5) for more information.</p>
<p>If plugin support is disabled at compile time, the only supported argument is &quot;all&quot;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be used to change the behavior of vlock-main:</p>
<p><b>USER</b></p>
<dl> 
 
<dd>If this variable is when vlock-main is run as root (uid 0) vlock locks the screen as this user instead of root. The root password will still be able to unlock the session, unless disabled at compile time.</dd>
</dl>
<p><b>VLOCK_ALL_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set and all consoles are locked its contents will be used as the locking message instead of the default message.</dd>
</dl>
<p><b>VLOCK_CURRENT_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set and only the current consoles is locked its contents will be used as the locking message instead of the default message.</dd>
</dl>
<p><b>VLOCK_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set its contents will be used as the locking message instead of the default. This overrides the former two variables.</dd>
</dl>
<p><b>VLOCK_TIMEOUT</b></p>
<dl> 
 
<dd>Set this variable to specify the timeout (in seconds) after which the screen saver plugins (if any) will be invoked. If this variable is unset or set to an invalid value or 0 no timeout is used. See <a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a>(5) for more information about plugins.</dd>
</dl>
<p><b>VLOCK_PROMPT_TIMEOUT</b></p>
<dl> 
 
<dd>Set this variable to specify the amount of time (in seconds) you will have to enter your password at the password prompt. If this variable is unset or set to an invalid value or 0 no timeout is used. <b>Warning</b>: If this value is too low, you may not be able to unlock your session.</dd>
</dl> <h2>SIGNALS</h2>
<p>Several signals are ignored. <b>vlock-main</b> will try to exit cleanly if SIGTERM is received.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vlock/">vlock</a></b>(1), <b><a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Frank Benkstein &lt;frank-vlock@benkstein.net&gt;</p>
