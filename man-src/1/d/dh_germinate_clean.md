---
title: "dh_germinate_clean(1)"
name: "dh_germinate_clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_germinate_clean/"
description: "dh_germinate_clean – clean up files left by germinate-update-metapackage"
---

<p>dh_germinate_clean – clean up files left by germinate-update-metapackage</p> <h2>SYNOPSIS</h2>
<pre><code>dh_germinate_clean [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_germinate_clean is a debhelper program that cleans up some files created by &quot;germinate-update-metapackage&quot; that are useful for debugging but that should not appear in source packages. It removes any &quot;*.old&quot; files that match defined seeds (as listed in the &quot;metapackage-map&quot; file by a previous run of &quot;germinate-update-metapackage&quot;), and the &quot;debootstrap-dir&quot; file.</p> <h2>EXAMPLES</h2>
<p>dh_germinate_clean is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh $@ --with germinate
</pre>
<p>You must build-depend on at least debhelper (&gt;= 7.0.8) to use this form, and in any case you must build-depend on at least germinate (&gt;= 1.18) to use this program at all.</p>
<p>It can also be called directly in the clean target at any time before dh_clean.</p>

<pre>        clean:
                dh_testdir
                dh_germinate_clean
                dh_clean
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>germinate-update-metapackage</b>(1)</p>
<p>This program is a part of germinate.</p> <h2>AUTHOR</h2>
<p>Colin Watson &lt;cjwatson@ubuntu.com&gt;</p>
<p>Copyright (C) 2009 Canonical Ltd., licensed under the GNU GPL v2 or later.</p>
