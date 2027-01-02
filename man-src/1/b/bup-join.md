---
title: "bup-join(1)"
name: "bup-join"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-join/"
description: "bup-join – concatenate files from a bup repository"
---

<p>bup-join – concatenate files from a bup repository</p> <h2>SYNOPSIS</h2>
<pre><code>bup join [-r host:path] [refs or hashes...]</code></pre><h2>DESCRIPTION</h2>
<p>bup join is roughly the opposite operation to bup-split(1). You can use it to retrieve the contents of a file from a local or remote bup repository.</p>
<p>The supplied list of refs or hashes can be in any format accepted by <a href="/docs/linux/man/1-git/">git</a>(1), including branch names, commit ids, tree ids, or blob ids.</p>
<p>If no refs or hashes are given on the command line, bup join reads them from stdin instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-r, --remote=<i>host</i>:<i>path</i></dt> 
<dd>Retrieves objects from the given remote repository instead of the local one. <i>path</i> may be blank, in which case the default remote repository is used. The connection to the remote server is made with SSH. If you’d like to specify which port, user or private key to use for the SSH connection, we recommend you use the ~/.ssh/config file. Even though the data source is remote, a local bup repository is still required.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># split and then rejoin a file using its tree id
TREE=$(tar -cvf - /etc | bup split -t)
bup join $TREE | tar -tf -
# make two backups, then get the second-most-recent.
# mybackup~1 is git(1) notation for the second most
# recent commit on the branch named mybackup.
tar -cvf - /etc | bup split -n mybackup
tar -cvf - /etc | bup split -n mybackup
bup join mybackup~1 | tar -tf -
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-split(1), bup-save(1), bup-cat-file, <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
