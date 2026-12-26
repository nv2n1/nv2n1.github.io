---

title: "dh_testroot(1)"
name: "dh_testroot"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_testroot/"
description: "dh_testroot – ensure that a package is built with necessary level of root permissions"
---

<p>dh_testroot – ensure that a package is built with necessary level of root permissions</p> <h2>SYNOPSIS</h2>
<pre><code>dh_testroot [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_testroot</b> is used to determine if the target is being run with suffient access to root(-like) features.</p>
<p>The definition of sufficient access depends on whether the builder (the tool invoking the <i>debian/rules</i> target) supports the <i>Rules-Requires-Root</i> (R³) field. If the builder supports R³, then it will set the environment variable <i>DEB_RULES_REQUIRES_ROOT</i> and <b>dh_testroot</b> will validate that the builder followed the minimum requirements for the given value of <i>DEB_RULES_REQUIRES_ROOT</i>.</p>
<p>If the builder does not support <i>Rules-Requires-Root</i>, then it will not set the <i>DEB_RULES_REQUIRES_ROOT</i> environment variable. This will in turn make <b>dh_testroot</b> (and the rest of debhelper) fall back to assuming that (fake)root is implied.</p>
<p>The following is a summary of how <b>dh_testroot</b> behaves based on the <i>DEB_RULES_REQUIRES_ROOT</i> environment variable (leading and trailing whitespace in the variable is ignored).</p>
<ul> <li>If unset, or set to &quot;binary-targets&quot;, then <b>dh_testroot</b> asserts that it is run as root or under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1).</li> <li>If set to &quot;no&quot;, then <b>dh_testroot</b> returns successfully (without performing any additional checks).</li> <li>If set to any other value than the above, then <b>dh_testroot</b> asserts that it is either run as root (or under <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1)) or the builder has provided the <b>DEB_GAIN_ROOT_CMD</b> environment variable (e.g. via dpkg-buildpackage -r).</li>
</ul>
<p>Please note that <b>dh_testroot</b> does <i>not</i> read the <i>Rules-Requires-Root</i> field. Which implies that <b>dh_testroot</b> may produce incorrect result if the builder lies in <i>DEB_RULES_REQUIRES_ROOT</i>. On the flip side, it also enables things like testing for what will happen when <i>DEB_RULES_REQUIRES_ROOT</i> is set to a given value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
