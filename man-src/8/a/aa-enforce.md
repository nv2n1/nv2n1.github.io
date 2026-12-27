---
title: "aa-enforce(8)"
name: "aa-enforce"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-enforce/"
description: "aa-enforce – set an AppArmor security profile to enforce mode from being disabled or complain mode."
---

<p>aa-enforce – set an AppArmor security profile to enforce mode from being disabled or complain mode.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-enforce &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [--no-reload] [--force]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir / path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>--no-reload</b> <br/> Do not reload the profile after modifying it.</p>
<p><b>--force</b> <br/> Force the profile to be set to enforce mode even if it is currently in unconfined mode.</p> <h2>DESCRIPTION</h2>
<p><b>aa-enforce</b> is used to set one or more profiles to <i>enforce</i> mode. This command is only relevant in conjunction with the <i>aa-complain</i> utility which sets a profile to complain mode and the <i>aa-disable</i> utility which unloads and disables a profile. The default mode for a security policy is enforce and the <i>aa-complain</i> utility must be run to change this behavior.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-complain</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
