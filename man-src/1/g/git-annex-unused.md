---
title: "git-annex-unused(1)"
name: "git-annex-unused"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-unused/"
description: "git-annex-unused – look for unused file content"
---

<p>git-annex-unused – look for unused file content</p> <h2>SYNOPSIS</h2>
<pre><code>git annex unused</code></pre><h2>DESCRIPTION</h2>
<p>Checks the annex for data that does not correspond to any files present in any tag or branch, or in the git index, and prints a numbered list of the data.</p>
<p>After running this command, you can use the <b>--unused</b> option with many other git-annex commands to operate on all the unused data that was found.</p>
<p>For example, to move all unused data to origin:</p>
<p> <br/> git annex unused; git annex move --unused --to origin</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fast</b></dt> 
 
 
<dd>Only show unused temp and bad files.</dd> 
<dt><b>--from=repository</b></dt> 
<dd>Check for unused data that is located in a repository.</dd> 
 
<dd>The repository should be specified using the name of a configured remote, or the UUID or description of a repository.</dd> 
<dt><b>--used-refspec=+ref:-ref</b></dt> 
<dd>By default, any data that the git index uses, or that any refs in the git repository point to is considered to be used. If you only want to use some refs, you can use this option to specify the ones to use. Data that is not in the specified refs (and not used by the index) will then be considered unused.</dd> 
 
<dd>See REFSPEC FORMAT below for details of the format of this setting.</dd> 
 
<dd>The git configuration annex.used-refspec can be used to configure this in a more permanent fashion.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>REFSPEC FORMAT</h2>
<p>The refspec format for --used-refspec and annex.used-refspec is a colon-separated list of additions and removals of refs. A somewhat contrived example:</p>
<p> <br/> +refs/heads/*:+HEAD^:+refs/tags/*:-refs/tags/old-tag:reflog</p>
<p>This adds all refs/heads/ refs, as well as the previous version of HEAD. It also adds all tags, except for old-tag. And it adds all refs from the reflog.</p>
<p>The default behavior is equivilant to <b>--used-refspec=+refs/*:+HEAD</b></p>
<p>The refspec is processed by starting with an empty set of refs, and walking the list in order from left to right.</p>
<p>Each + using a glob is matched against all relevant refs (a subset of <b>git show-ref</b>) and all matching refs are added to the set. For example, &quot;+refs/remotes/*&quot; adds all remote refs.</p>
<p>Each + without a glob adds the literal value to the set. For example, &quot;+HEAD^&quot; adds &quot;HEAD^&quot;.</p>
<p>Each - is matched against the set of refs accumulated so far. Any refs with names that match are removed from the set.</p>
<p>&quot;reflog&quot; adds all the refs from the reflog. This will make past versions of files not be considered to be unused until the ref expires from the reflog (by default for 90 days). Note that this may make git-annex unused take some time to complete, it if needs to check every ref from the reflog.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-dropunused(1)</p>
<p>git-annex-addunused(1)</p>
<p>git-annex-whereused(1)</p>
<p>git-annex-oldkeys(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
