---
title: "rdiff-backup-delete(1)"
name: "rdiff-backup-delete"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdiff-backup-delete/"
description: "rdiff-backup-delete – deletes a file and its whole history from a repository"
---

<p>rdiff-backup-delete – deletes a file and its whole history from a repository</p> <h2>SYNOPSIS</h2>
<pre><code>rdiff-backup-delete [--dry-run] [--help] repository-sub-path</code></pre><h2>DESCRIPTION</h2>
<p><b>rdiff-backup-delete</b> removes a file or directory from a repository created by 'rdiff-backup', together with its complete history.</p>
<p>The required argument is the pathname of the sub-directory or file within an rdiff-backup repository.</p>
<p>For example, after a backup with 'rdiff-backup backup source repo', potentially called multiple times, you can remove a file and its whole history with 'rdiff-backup-delete repo/somefile'.</p>
<p>The utility is best used to remove too big or secret files erroneously backed-up. Beware that no trace of the file will remain in the repository after its deletion.</p> <h2>OPTIONS</h2>
<p>--dry-run</p>
<p>Only show what would happen but don’t actually delete anything.</p>
<p>-h, --help</p>
<p>Output a short usage description and exit.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Patrik Dufresne <i></i> &lt;info@patrikdufresne.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rdiff-backup/">rdiff-backup</a></b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1). The rdiff-backup web page is at <i></i> &lt;https://rdiff-backup.net/&gt;.</p>
