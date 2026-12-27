---
title: "aa-disable(8)"
name: "aa-disable"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-disable/"
description: "aa-disable – disable an AppArmor security profile"
---

<p>aa-disable – disable an AppArmor security profile</p> <h2>SYNOPSIS</h2>
<pre><code>aa-disable &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [--no-reload] [-r]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>--no-reload</b> <br/> Do not unreload the profile after modifying it.</p> <h2>DESCRIPTION</h2>
<p><b>aa-disable</b> is used to <i>disable</i> one or more profiles. This command will unload the profile from the kernel and prevent the profile from being loaded on AppArmor startup. The <i>aa-enforce</i> and <i>aa-complain</i> utilities may be used to to change this behavior.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
