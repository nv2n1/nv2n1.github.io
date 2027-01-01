---
title: "git-annex-maxsize(1)"
name: "git-annex-maxsize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-maxsize/"
description: "git-annex-maxsize – configure maximum size of a repository"
---

<p>git-annex-maxsize – configure maximum size of a repository</p> <h2>SYNOPSIS</h2>
<p>git annex maxsize repository size</p><p>git annex maxsize repository</p><p>git annex maxsize</p><h2>DESCRIPTION</h2>
<p>This configures the maximum combined size of annexed files that can be stored in a repository. When run with a repository but without a size, it displays the currently configured maxsize. When run without any parameters, it displays an overview of the size and maxsize of all repositories.</p>
<p>The repository can be specified by git remote name or by uuid. For the current repository, use &quot;here&quot;.</p>
<p>The size can be specified using any units. For example &quot;100 gigabytes&quot; or &quot;0.8TB&quot;</p>
<p>This is advisory only, it does not prevent git-annex from trying to store more data in a repository. When a repository has a preferred content expression configured using &quot;balanced&quot; or &quot;sizebalanced&quot;, it will take the maxsize into account when checking preferred content. It is still possible for the maxsize to be exceeded, eg when there are multiple writers to the same repository.</p>
<p>A hard repository size limit has to be enforced in some other way, eg by putting the repository on a partition of the desired size. This command can then be used to tell git-annex about that size limit.</p>
<p>For example, if a git repository is on a 1 terabyte drive, and is the only thing stored on that drive, and <b>annex.diskreserve</b> is configured to 1 gigabyte, then it would make sense to run <b>git-annex maxsize here &quot;999 gigabytes&quot;</b></p>
<p>To stop checking maximum size of a repository, set the maxsize to 0.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bytes</b> </dt> 
 
 
<dd>Displays the maximum size in bytes, disabling the default nicer units.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output.</dd> 
<dt>The git-annex-common-options(1) can also be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
