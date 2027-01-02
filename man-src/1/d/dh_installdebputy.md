---
title: "dh_installdebputy(1)"
name: "dh_installdebputy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installdebputy/"
description: "dh_installdebputy – install debputy plugins for debhelper packages"
---

<p>dh_installdebputy – install debputy plugins for debhelper packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installdebputy [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installdebputy</b> is a tool for installing <b>debputy</b> plugins from a package built using <b>debhelper</b></p> <h2>OPTIONS</h2>
<p>Standard debhelper options (such as <b>-p</b>). Please see <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>DIRECTORIES</h2>
<dl> 
<dt><i>debian/debputy-plugins/</i>, <i>debian/PACKAGE.debputy-plugins/</i></dt> 
<dd>These directories will contain the plugin(s) and related support files. Unlike most debhelper like tools, these must be directories (not files). <p>Inside each directory, place the JSON descriptor file and (if relevant) related Python code and tests. For a plugin named <i>my-plugin</i> installed into <i>package</i>, you might see:</p>  <pre>    debian/package.debputy-plugins/my-plugin.json
        debian/package.debputy-plugins/my_plugin.py
        debian/package.debputy-plugins/my_plugin_check.py
    </pre> <p>If any tests are provided, they will be run when the plugin is installed provided that <b>py.test</b> is available. Consider adding <b>python3-pytest &lt;!nocheck&gt;</b> to <b>Build-Depends</b> for this purpose. Additionally, the tests can be picked up by the <b>autopkgtests</b> framework if you add <b>autopkgtest-pkg-debputy</b> to the <b>Testsuite</b> field in <i>debian/control</i>.</p> <p>It is possible to have multiple test files:</p>  <pre>    debian/package.debputy-plugins/my-plugin.json
        debian/package.debputy-plugins/my_plugin.py
        debian/package.debputy-plugins/my_plugin_check_foo.py
        debian/package.debputy-plugins/my_plugin_check_bar.py
    </pre> <p>If you find yourself fighting with upstream's Python test runner picking up the <b>debputy</b> test, then please review the &quot;DEALING WITH UPSTREAM'S PYTHON TEST RUNNER&quot; sections for ways to deal with it.</p> </dd>
</dl> <h2>DEALING WITH UPSTREAM'S PYTHON TEST RUNNER</h2>
<p>There are multiple ways to deal with upstream's python test runner picking up the <b>debputy</b> test. This section is written assuming upstream is using <b>py.test</b> (sometimes invoked as <b>python3 -m pytest</b>). While the concepts should carry over to other test runners, the examples and configuration names will probably not be directly reusable.</p>
<p>The &quot;least&quot; effort option is to use <b>_check</b> instead <b>_test</b> in the naming of the <b>debputy</b> tests. This will work for clean builds as long as the <b>py.test</b> run can still <i>load</i> the modules (which often assumes that <b>debputy</b> is installed). However, on unclean (<b>dpkg-buildpackage -nc</b>) builds, <b>py.test</b> can get confused because the module implementation file is both in <b>debian/</b><b><i>pkg</i></b><b>.debputy-plugins</b> and in <b>debian/</b><b><i>pkg</i></b>. You can `rm` the version under <b>debian/</b><b><i>pkg</i></b><b></b> manually, but it gets tedious.</p>
<p>A more involved fix is to tell <b>py.test</b> to either stay away from the <i>debian</i> directory via <b>norecursedirs</b> OR explicitly tell it where to find the source and tests (<b>pythonpath</b> + <b>testpaths</b>). If upstream uses <b>pyproject.toml</b>, this could look something like:</p>

<pre>        [tool.pytest.ini_options]
        # Option A: Stay out of the &quot;debian&quot; dir.
        norecursedirs = [
                &quot;debian&quot;,
        ]
        # Option B: Explicitly lists where the source and tests are.
        # In this case, `py.test` will work out of the box (without resorting
        # to &quot;python3 -m pytest&quot; or similar tricks). This approach may have
        # value for upstream for that particular reason.
        pythonpath = [
                &quot;src&quot;,
        ]
        testpaths = [
                &quot;tests&quot;,
                # You may need &quot;src&quot; here if upstream uses --doctest-modules
        ]
</pre>
<p>The upstream fix will also prevent <b>py.test</b> from picking up the plugin inside <b>debian/</b><b><i>package</i></b> directory, which makes it more robust for <b>dpkg-buildpackage -nc</b> builds.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program integrates into the debhelper suite.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
