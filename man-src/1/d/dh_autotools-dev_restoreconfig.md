---

title: "dh_autotools-dev_restoreconfig(1)"
name: "dh_autotools-dev_restoreconfig"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_autotools-dev_restoreconfig/"
description: "dh_autotools-dev_restoreconfig – restore config.sub and config.guess"
---

<p>dh_autotools-dev_restoreconfig – restore config.sub and config.guess</p> <h2>SYNOPSIS</h2>
<pre><code>dh_autotools-dev_restoreconfig
    [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Deprecated</b>: dh_autotools-dev_updateconfig and dh_autotools-dev_restoreconfig are deprecated and replaced by <b><a href="/docs/linux/man/1-dh_update_autotools_config/">dh_update_autotools_config</a></b>(1) and <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1) from debhelper. Please replace all uses of dh_autotools-dev_updateconfig with dh_update_autotools_config and then remove any use of dh_autotools-dev_restoreconfig.</p>
<p>dh_autotools-dev_restoreconfig restores the original <b>config.sub</b> and <b>config.guess</b> files that have been backed up by dh_autotools-dev_updateconfig under the names <b>config.sub.dh-orig</b> and <b>config.guess.dh-orig</b>.</p> <h2>EXAMPLES</h2>
<p>dh_autotools-dev_restoreconfig is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh $@ --with autotools_dev
</pre>
<p>It can also be direcly called in the clean rule.</p>

<pre>        clean:
                dh_testdir
                dh_testroot
                [ ! -f Makefile ] || $(MAKE) clean
                dh_autotools-dev_restoreconfig
                dh_clean
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHOR</h2>
<p>Fabian Greffrath &lt;fabian+debian@greffrath.com&gt;</p>
