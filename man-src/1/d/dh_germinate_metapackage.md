---
title: "dh_germinate_metapackage(1)"
name: "dh_germinate_metapackage"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_germinate_metapackage/"
description: "dh_germinate_metapackage – create metapackages based on seeds"
---

<p>dh_germinate_metapackage – create metapackages based on seeds</p> <h2>SYNOPSIS</h2>
<pre><code>dh_germinate_metapackage [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_germinate_metapackage is a debhelper program that generates ${germinate:Depends} substitutions and adds them to substvars files.</p>
<p>The program will read the &quot;metapackage-map&quot; file that should have been created by a previous run of &quot;germinate-update-metapackage&quot; for your package, and for each seed listed there it will generate dependencies and recommendations based on the previous results of &quot;germinate-update-metapackage&quot;. Dependencies will be substituted into your package's control file wherever you place the token &quot;${germinate:Depends}&quot;, and similarly recommendations will be substituted wherever you place the token &quot;${germinate:Recommends}&quot;.</p>
<p>You must run &quot;germinate-update-metapackage&quot; before building the source package. Normally, source packages that use this program will include an &quot;update&quot; script that will call it with appropriate arguments.</p> <h2>EXAMPLES</h2>
<p>dh_germinate_metapackage is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh $@ --with germinate
</pre>
<p>You must build-depend on at least debhelper (&gt;= 7.0.8) to use this form, and in any case you must build-depend on at least germinate (&gt;= 1.18) to use this program at all.</p>
<p>It can also be called directly at any time between &quot;dh_prep&quot; and &quot;dh_installdeb&quot;.</p>

<pre>        install: build
                dh_testdir
                dh_testroot
                dh_prep
                dh_installdirs
                dh_germinate_metapackage
        binary-arch: build install
                ...
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>germinate-update-metapackage</b>(1)</p>
<p>This program is a part of germinate.</p> <h2>AUTHOR</h2>
<p>Colin Watson &lt;cjwatson@ubuntu.com&gt;</p>
<p>Copyright (C) 2009 Canonical Ltd., licensed under the GNU GPL v2 or later.</p>
