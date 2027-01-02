---
title: "borg2-with-lock(1)"
name: "borg2-with-lock"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-with-lock/"
description: "borg-with-lock – Runs a user-specified command with the repository lock held."
---

<p>borg-with-lock - Runs a user-specified command with the repository lock held.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] with-lock [options] COMMAND [ARGS...]</code></pre><h2>DESCRIPTION</h2>
<p>This command runs a user-specified command while locking the repository. For example:</p> 
<pre>$ BORG_REPO=/mnt/borgrepo borg with-lock rsync -av /mnt/borgrepo /somewhere/else/borgrepo
</pre>
<p>It first tries to acquire the lock (make sure that no other operation is running in the repository), then executes the given command as a subprocess and waits for its termination, releases the lock, and returns the user command's return code as Borg's return code.</p>
<p><b>Note:</b></p> <p>If you copy a repository with the lock held, the lock will be present in the copy. Borg removes such a leftover lock automatically, but only after a safety period of about half an hour, so to use Borg on the copy right away, first run <b>borg break-lock</b> on the copied repository.</p><h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>COMMAND</b></dt> 
<dd>command to run</dd> 
<dt><b>ARGS</b></dt> 
<dd>command arguments</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
