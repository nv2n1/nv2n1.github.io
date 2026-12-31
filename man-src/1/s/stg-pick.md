---

title: "stg-pick(1)"
name: "stg-pick"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-pick/"
description: "stg-pick – Import a patch from another branch or a commit object"
---

<p>stg-pick – Import a patch from another branch or a commit object</p> <h2>SYNOPSIS</h2>
<pre><code>stg pick [OPTIONS] &lt;source&gt;...
stg pick [OPTIONS] [--name NAME] [--parent COMMITTISH] &lt;source&gt;
stg pick [OPTIONS] --fold [--file PATH]... &lt;source&gt;...
stg pick [OPTIONS] --update &lt;source&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Import one or more patches from another branch or commit object into the current series.</p>
<p>By default, the imported patch’s name is reused, but may be overridden with the <i>--name</i> option. A commit object can be reverted with the <i>--revert</i> option.</p>
<p>When using the <i>--expose</i> option, the format of the commit message is determined by the <i>stgit.pick.expose-format</i> configuration option. This option is a format string as may be supplied to the <i>--pretty</i> option of <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1). The default is &quot;format:%B%n(imported from commit %H)&quot;, which appends the commit hash of the picked commit to the patch’s commit message.</p> <h2>OPTIONS</h2>
<p>-B &lt;branch&gt;, --ref-branch=&lt;branch&gt;</p>
<p>Pick patches from &lt;branch&gt;</p>
<p>-r, --revert</p>
<p>Revert the given commit object</p>
<p>-x, --expose</p>
<p>Append the imported commit id to the patch log</p>
<p>--noapply</p>
<p>Keep the imported patch unapplied</p>
<p>-n &lt;name&gt;, --name=&lt;name&gt;</p>
<p>Use &lt;name&gt; for the patch name</p>
<p>-p &lt;committish&gt;, --parent=&lt;committish&gt;</p>
<p>Use &lt;committish&gt; as parent</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--fold</p>
<p>Fold the commit object into the current patch</p>
<p>--update</p>
<p>Like fold but only update the current patch’s files</p>
<p>-f &lt;path&gt;, --file=&lt;path&gt;</p>
<p>Only fold the given file (may be used multiple times)</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
