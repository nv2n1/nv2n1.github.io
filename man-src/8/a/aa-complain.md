---
title: "aa-complain(8)"
name: "aa-complain"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-complain/"
description: "aa-complain – set an AppArmor security profile to complain mode."
---

<p>aa-complain – set an AppArmor security profile to complain mode.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-complain &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [--no-reload] [--force]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>--no-reload</b> <br/> Do not reload the profile after modifying it.</p>
<p><b>--force</b> <br/> Force the profile to be set to complain mode even if it is currently in unconfined mode.</p> <h2>DESCRIPTION</h2>
<p><b>aa-complain</b> is used to set the enforcement mode for one or more profiles to <i>complain</i> mode. In this mode security policy is not enforced but rather access violations are logged to the system log.</p>
<p>Note that 'deny' rules will be enforced even in complain mode.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
