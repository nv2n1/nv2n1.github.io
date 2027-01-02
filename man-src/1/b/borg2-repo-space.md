---
title: "borg2-repo-space(1)"
name: "borg2-repo-space"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-space/"
description: "borg-repo-space – Manages reserved space in the repository."
---

<p>borg-repo-space - Manages reserved space in the repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-space [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command manages reserved space in a repository.</p>
<p>Borg cannot work in disk-full conditions (it cannot lock a repository and thus cannot run prune/delete or compact operations to free disk space).</p>
<p>To avoid running into such dead-end situations, you can put some objects into a repository that take up disk space. If you ever run into a disk-full situation, you can free that space, and then Borg will be able to run normally so you can free more disk space by using <b>borg prune</b>/<b>borg delete</b>/<b>borg compact</b>. After that, do not forget to reserve space again, in case you run into that situation again later.</p>
<p>Examples:</p> 
<pre># Create a new repository:
$ borg repo-create ...
# Reserve approx. 1 GiB of space for emergencies:
$ borg repo-space --reserve 1G
# Check the amount of reserved space in the repository:
$ borg repo-space
# EMERGENCY! Free all reserved space to get things back to normal:
$ borg repo-space --free
$ borg prune ...
$ borg delete ...
$ borg compact -v  # only this actually frees space of deleted archives
$ borg repo-space --reserve 1G  # reserve space again for next time
</pre>
<p>Reserved space is always rounded up to full reservation blocks of 64 MiB.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--reserve</b><i> SPACE</i></dt> 
<dd>Amount of space to reserve (e.g. 100M, 1G). Default: 0.</dd> 
<dt><b>--free</b></dt> 
<dd>Free all reserved space. Do not forget to reserve space again later.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
