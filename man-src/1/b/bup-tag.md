---
title: "bup-tag(1)"
name: "bup-tag"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-tag/"
description: "bup-tag – tag a commit in the bup repository"
---

<p>bup-tag – tag a commit in the bup repository</p> <h2>SYNOPSIS</h2>
<p>bup tag</p><p>bup tag [-f] &lt;tag name&gt; &lt;committish&gt;</p><p>bup tag -d [-f] &lt;tag name&gt;</p><h2>DESCRIPTION</h2>
<p>bup tag lists, creates or deletes a tag in the bup repository.</p>
<p>A tag is an easy way to retrieve a specific commit. It can be used to mark a specific backup for easier retrieval later.</p>
<p>When called without any arguments, the command lists all tags that can be found in the repository. When called with a tag name and a commit ID or ref name, it creates a new tag with the given name, if it doesn’t already exist, that points to the commit given in the second argument. When called with `-d' and a tag name, it removes the given tag, if it exists.</p>
<p>bup exposes the contents of backups with current tags, via any command that lists or shows backups. They can be found under the /.tag directory. For example, the `ftp' command will show the tag named `tag1' under /.tag/tag1.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d, --delete</dt> 
<dd>delete a tag</dd> 
<dt>-f, --force</dt> 
<dd>Overwrite the named tag even if it already exists. With -f, don’t report a missing tag as an error.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup tag new-puppet-version hostx-backup
$ bup tag
new-puppet-version
$ bup ftp &quot;ls /.tag/new-puppet-version&quot;
files..
$ bup tag -d new-puppet-version
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-save(1), bup-split(1), bup-ftp(1), bup-fuse(1), bup-web(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Gabriel Filion <a href="mailto:lelutin@gmail.com">lelutin@gmail.com</a>.</p>
