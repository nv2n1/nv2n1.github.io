---
title: "aa-audit(8)"
name: "aa-audit"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-audit/"
description: "aa-audit – set an AppArmor security profile to audit mode."
---

<p>aa-audit – set an AppArmor security profile to audit mode.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-audit &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [--no-reload] [-r]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>--no-reload</b> <br/> Do not reload the profile after modifying it.</p>
<p><b>-r --remove</b></p>

<pre>   Removes the audit mode for the profile.
</pre> <h2>DESCRIPTION</h2>
<p><b>aa-audit</b> is used to set one or more profiles to audit mode. In this mode security policy is enforced and all access (successes and failures) are logged to the system log.</p>
<p>The <i>--remove</i> option can be used to remove the audit mode for the profile.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
