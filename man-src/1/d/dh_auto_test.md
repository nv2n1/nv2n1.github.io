---

title: "dh_auto_test(1)"
name: "dh_auto_test"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_auto_test/"
description: "dh_auto_test – automatically runs a package's test suites"
---

<p>dh_auto_test – automatically runs a package's test suites</p> <h2>SYNOPSIS</h2>
<pre><code>dh_auto_test [build system options] [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_auto_test</b> is a debhelper program that tries to automatically run a package's test suite. It does so by running the appropriate command for the build system it detects the package uses. For example, if there's a Makefile and it contains a <b>test</b> or <b>check</b> target, then this is done by running <b>make</b> (or <b>MAKE</b>, if the environment variable is set). If the test suite fails, the command will exit nonzero. If there's no test suite, it will exit zero without doing anything.</p>
<p>This is intended to work for about 90% of packages with a test suite. If it doesn't work, you're encouraged to skip using <b>dh_auto_test</b> at all, and just run the test suite manually.</p> <h2>OPTIONS</h2>
<p>See &quot;BUILD SYSTEM OPTIONS&quot; in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) for a list of common build system selection and control options.</p>
<dl> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to the program that is run, after the parameters that <b>dh_auto_test</b> usually passes.</dd>
</dl> <h2>NOTES</h2>
<p>If the <b>DEB_BUILD_OPTIONS</b> environment variable contains <b>nocheck</b>, no tests will be performed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
