---
title: "git-annex-configremote(1)"
name: "git-annex-configremote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-configremote/"
description: "git-annex-configremote – changes special remote configuration"
---

<p>git-annex-configremote – changes special remote configuration</p> <h2>SYNOPSIS</h2>
<pre><code>git annex configemote name|uuid|desc [param=value ...]</code></pre><h2>DESCRIPTION</h2>
<p>Changes the configuration of a special remote that was set up earlier by <b>git-annex initremote</b>. The special remote does not need to be enabled for use in the current repository, and this command will not enable it.</p>
<p>This command can currently only be used to change the value of the <b>autoenable</b> parameter, eg &quot;autoenable=false&quot;.</p>
<p>To change other parameters, use <b>git-annex enableremote</b></p> <h2>OPTIONS</h2>
<p>Most options are not prefixed by a dash, and set parameters of the remote, as shown above.</p>
<p>Also, the git-annex-common-options(1) can be used.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-initremote(1)</p>
<p>git-annex-configremote(1)</p>
<p>git-annex-renameremote(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
