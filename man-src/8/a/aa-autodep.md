---
title: "aa-autodep(8)"
name: "aa-autodep"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-autodep/"
description: "aa-autodep – guess basic AppArmor profile requirements"
---

<p>aa-autodep – guess basic AppArmor profile requirements</p> <h2>SYNOPSIS</h2>
<pre><code>aa-autodep &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [-f]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>-f --force</b></p>

<pre>   Overwrites any existing AppArmor profile for the executable with the generated minimal AppArmor profile.
</pre> <h2>DESCRIPTION</h2>
<p><b>aa-autodep</b> is used to generate a minimal AppArmor profile for a set of executables. This program will generate a profile for binary executable as well as interpreted script programs. At a minimum aa-autodep will provide a base profile containing a base include directive which includes basic profile entries needed by most programs.</p>
<p>The <i>--force</i> option will overwrite any existing profile for the executable with the newly generated minimal AppArmor profile.</p> <h2>BUGS</h2>
<p>This program does not perform full static analysis of executables, so the profiles generated are necessarily incomplete. If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-complain</b>(1), <b>aa-enforce</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
