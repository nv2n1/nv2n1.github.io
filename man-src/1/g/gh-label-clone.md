---
title: "gh-label-clone(1)"
name: "gh-label-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-label-clone/"
description: "gh-label-clone – Clones labels from one repository to another"
---

<p>gh-label-clone – Clones labels from one repository to another</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh label clone &lt;source-repository&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Clones labels from a source repository to a destination repository on GitHub. By default, the destination repository is the current repository.</p>

<p>All labels from the source repository will be copied to the destination repository. Labels in the destination repository that are not in the source repository will not be deleted or modified.</p>

<p>Labels from the source repository that already exist in the destination repository will be skipped. You can overwrite existing labels in the destination repository using the <b>--force</b> flag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite labels in the destination repository   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># clone and overwrite labels from cli/cli repository into the current repository
$ gh label clone cli/cli --force
# clone labels from cli/cli repository into a octocat/cli repository
$ gh label clone cli/cli --repo octocat/cli
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-label(1)</b></p>
