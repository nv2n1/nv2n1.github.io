---
title: "borg-with-lock(1)"
name: "borg-with-lock"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-with-lock/"
description: "borg-with-lock – run a user specified command with the repository lock held"
---

<p>borg-with-lock - run a user specified command with the repository lock held</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] with-lock [options] REPOSITORY COMMAND
    [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p>This command runs a user-specified command while locking the repository. For example:</p> 
<pre>$ borg with-lock /mnt/borgrepo rsync -av /mnt/borgrepo /somewhere/else/borgrepo
</pre>
<p>It will first try to acquire the lock (make sure that no other operation is running in the repository), then execute the given command as a subprocess and wait for its termination, release the lock, and return the user command's return code as Borg's return code.</p>
<p><b>Note:</b></p> <p>If you copy a repository with the lock held, the lock will be present in the copy. Thus, before using Borg on the copy from a different host, you need to use &quot;borg break-lock&quot; on the copied repository, because Borg is cautious and does not automatically remove stale locks made by a different host.</p><h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository to lock</dd> 
<dt><b>COMMAND</b></dt> 
<dd>command to run</dd> 
<dt><b>ARGS</b></dt> 
<dd>command arguments</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
