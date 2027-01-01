---
title: "git-annex-expire(1)"
name: "git-annex-expire"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-expire/"
description: "git-annex-expire – expire inactive repositories"
---

<p>git-annex-expire – expire inactive repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git annex expire [repository:]time ...</code></pre><h2>DESCRIPTION</h2>
<p>This command expires repositories that have not performed some activity within a specified time period. A repository is expired by marking it as dead. De-expiration is also done; if a dead repository performed some activity recently, it is marked as semitrusted again.</p>
<p>This can be useful when it's not possible to keep track of the state of repositories manually. For example, a distributed network of repositories where nobody can directly access all the repositories to check their status.</p>
<p>The repository can be specified using the name of a remote, or the description or uuid of the repository.</p>
<p>The time is in the form &quot;60d&quot; or &quot;1y&quot;. A time of &quot;never&quot; will disable expiration.</p>
<p>If a time is specified without a repository, it is used as the default value for all repositories. Note that the current repository is never expired.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-act</b></dt> 
 
 
<dd>Print out what would be done, but not not actually expire or unexpire any repositories.</dd> 
<dt><b>--activity=Name</b></dt> 
<dd>Specify the activity that a repository must have performed to avoid being expired. The default is any activity.</dd> 
 
<dd>Currently, the only activity that can be performed to avoid expiration is --activity=Fsck which corresponds to <b>git annex fsck</b>. Note that fscking a remote updates the expiration of the remote repository, not the local repository.</dd> 
 
<dd>The first version of git-annex that recorded fsck activity was 5.20150405.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-fsck(1)</p>
<p>git-annex-schedule(1)</p>
<p>git-annex-dead(1)</p>
<p>git-annex-semitrust(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
