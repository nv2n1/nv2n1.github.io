---
title: "git-annex-oldkeys(1)"
name: "git-annex-oldkeys"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-oldkeys/"
description: "git-annex-oldkeys – list keys used for old versions of files"
---

<p>git-annex-oldkeys – list keys used for old versions of files</p> <h2>SYNOPSIS</h2>
<pre><code>git annex oldkeys [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Lists keys used for old versions of the specified files or directories.</p>
<p>The output from this command can be piped into a command like <b>git-annex drop --batch-keys</b></p>
<p>The keys are listed in order from newest to oldest.</p>
<p>When listing old keys for a directory, it will include keys used by deleted files that were in that directory in past commits.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--unchecked</dt> 
 
 
<dd>By default this command does not list a key that is also used by any file in the currently checked out branch. This option makes it also list such keys.</dd> 
 
<dd>The default behavior avoids surprises when dropping listed keys. This option can be useful when eg copying all old versions of a file to a remote.</dd> 
<dt>--revision-range=value</dt> 
<dd>Only list old keys used in the specified range of revisions. This works the same as the revision range option of <b>git log</b>. See <a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a>(7) for documentation about the format of this option.</dd> 
 
<dd>For example, to list only keys used since the tag v1.0, use <b>--revision-range=v1.0..HEAD</b></dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-unused(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
