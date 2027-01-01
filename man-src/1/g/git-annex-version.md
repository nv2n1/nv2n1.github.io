---
title: "git-annex-version(1)"
name: "git-annex-version"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-version/"
description: "git-annex-version – show version info"
---

<p>git-annex-version – show version info</p> <h2>SYNOPSIS</h2>
<pre><code>git annex version</code></pre><h2>DESCRIPTION</h2>
<p>Shows the version of git-annex, as well as repository version information.</p>
<p>git-annex's version is in the form MAJOR.DATE, where MAJOR is a number like 5, which corresponds to the current repository version, and DATE is the date of the last release, like 20150320.</p>
<p>Daily builds of git-annex will append a &quot;-gREF&quot; to the version, which corresponds to the git ref from git-annex's source repository that was built. Therefore, &quot;5.20150320-gdd35cf3&quot; is a daily build, and &quot;5.20150401&quot; is an April 1st release made a bit later.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--raw</b></dt> 
 
 
<dd>Causes only git-annex's version to be output, and nothing else.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
