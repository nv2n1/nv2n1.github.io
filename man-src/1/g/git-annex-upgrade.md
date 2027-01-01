---
title: "git-annex-upgrade(1)"
name: "git-annex-upgrade"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-upgrade/"
description: "git-annex-upgrade – upgrade repository"
---

<p>git-annex-upgrade – upgrade repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex upgrade</code></pre><h2>DESCRIPTION</h2>
<p>Upgrades the repository to the latest version.</p>
<p>Each git-annex repository has an annex.version in its git configuration, that indicates the repository version. When an old repository version becomes deprecated, git-annex will automatically upgrade it (unless annex.autoupgraderepository is set to false). To manually upgrade, you can use this command.</p>
<p>Sometimes there's a newer repository version that is not the default yet, and then you can use this command to upgrade to it.</p>
<p>Currently, git-annex supports upgrades all the way back to version 0, which was only used by its author. It's expected that git-annex will always support upgrading from all past repository versions -- this is necessary to allow archives to be taken offline for years and later used.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--autoonly</dt> 
 
 
<dd>Only do whatever automatic upgrade can be done, don't necessarily upgrade to the latest version. This is used internally by git-annex.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-migrate(1)</p>
<p>Upgrades procedures and history: &lt;http://git-annex.branchable.com/upgrades&gt;</p>
<p>News and release notes: &lt;http://git-annex.branchable.com/news/&gt;</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
