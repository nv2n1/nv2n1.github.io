---
title: "aa-cleanprof(8)"
name: "aa-cleanprof"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-cleanprof/"
description: "aa-cleanprof – clean an existing AppArmor security profile."
---

<p>aa-cleanprof – clean an existing AppArmor security profile.</p> <h2>SYNOPSIS</h2>
<pre><code>aa-cleanprof &lt;executable&gt; [&lt;executable&gt; ...] [-d /path/to/profiles] [--no-reload] [-s]</code></pre><h2>OPTIONS</h2>
<p><b>-d --dir /path/to/profiles</b></p>

<pre>   Specifies where to look for the AppArmor security profile set.
   Defaults to /etc/apparmor.d.
</pre>
<p><b>--no-reload</b> <br/> Do not reload the profile after modifying it.</p>
<p><b>-s --silent</b></p>

<pre>   Silently overwrites the profile without user prompt.
</pre> <h2>DESCRIPTION</h2>
<p><b>aa-cleanprof</b> is used to perform a cleanup on one or more profiles. The tool removes any existing superfluous rules (rules that are covered under an include or another rule), reorders the rules to group similar rules together and removes all comments from the file.</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b>aa-enforce</b>(1), <b>aa-complain</b>(1), <b>aa-disable</b>(1), <b>aa_change_hat</b>(2), and &lt;https://wiki.apparmor.net&gt;.</p>
