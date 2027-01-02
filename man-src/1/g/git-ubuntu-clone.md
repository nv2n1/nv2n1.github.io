---
title: "git-ubuntu-clone(1)"
name: "git-ubuntu-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-clone/"
description: "git-ubuntu-clone – Clone a Ubuntu source package repository into a new directory"
---

<p>git-ubuntu-clone – Clone a Ubuntu source package repository into a new directory</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu clone [--lp-user &lt;user&gt;] &lt;package&gt; [&lt;directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Clones a Ubuntu source package repository given just the source package name. A remote named &quot;pkg&quot; will be created to track branches from the importer repository (See <b>git-ubuntu-import</b> for details). A remote named after the derived Launchpad user will be created for tracking their personal branches. The resulting repository is a regular <b><a href="/docs/linux/man/1-git/">git</a></b>(1) repository and all normal <b><a href="/docs/linux/man/1-git/">git</a></b>(1) commands can be used. See <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) for common operations after cloning.</p> <h2>OPTIONS</h2>
<p>--lp-user &lt;user&gt;</p>
<p>The Launchpad user to authenticate as for push URLs as well as the default personal remote to create. If not specified, this value is obtained from &quot;git config --global gitubuntu.lpuser&quot;. If that config value is not set, a prompt is shown to obtain the value.</p>
<p>&lt;package&gt;</p>
<p>The name of the source package to clone.</p>
<p>&lt;directory&gt;</p>
<p>The name of the new directory to clone into. If not specified, a directory with the same name as <b>&lt;package&gt;</b> is used.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu clone</i> exits with status 0 if the clone completes successfully. <i>git ubuntu clone</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>SEE ALSO</h2>
<p><b>git-ubuntu</b>(1), <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1)</p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
