---
title: "got-worktree(5)"
name: "got-worktree"
section: "5"
letter: "g"
url: "/docs/linux/man/5-got-worktree/"
description: "got-worktree – Game of Trees work tree format"
---

<p><code>got-worktree</code> – Game of Trees work tree format</p> <h2>DESCRIPTION</h2>
<p>A Got <i>work tree</i> stores a file hierarchy which corresponds to a versioned snapshot stored in a Git repository. The work tree's meta data is stored in the .got directory. A work tree is created with <code>got checkout</code> and is required to make changes to a Git repository with got(1).</p>
<p>A work tree stores the path to its Git repository, the name of a reference to the branch which files were checked out from, and the ID of a commit on this branch known as the <i>base commit</i>.</p>
<p>File meta-data is stored in a structured file called the <i>file index</i> which tracks the status of file modifications, additions, and deletions, relative to the base commit in the repository. The file index contains a series of records, and each such record contains the following status information for a particular file:</p>
<dl> 
<dt>Copy of filesystem meta-data</dt> 
<dd>Timestamp, file size, and file ownership information from <a href="/docs/linux/man/2-stat/">stat</a>(2). This is only used to detect file modifications and is never applied back to the filesystem. File permissions are not tracked, except for the executable bit. When versioned files are checked out into the work tree, the current <a href="/docs/linux/man/2-umask/">umask</a>(2) is heeded.</dd> 
<dt>Blob object ID</dt> 
<dd>The hash of the blob object which corresponds to the contents of this file in the repository. The hash is stored as binary data. The size of the hash depends on the hashing algorithm used in the repository.</dd> 
<dt>Commit object ID</dt> 
<dd>The hash of the commit object the file was checked out from. The hash is stored as binary data. This data is used to detect past incomplete update operations. Entries which do not match the work tree's base commit may still need to be updated to match file content stored in the base commit.</dd> 
<dt>Flags</dt> 
<dd>This field contains the length, according to <a href="/docs/linux/man/3-strlen/">strlen</a>(3), of path data which follows, and the following flags: <dl> 
<dt>STAGE</dt> 
<dd>Reflects the added, modified, or deleted staged state of a path staged with <code>got stage</code>.</dd> 
<dt>NOT_FLUSHED</dt> 
<dd>The entry was added to the file index in memory and does not exist in file index data read from disk. This happens to files which are added to the work tree while operations such as <code>got checkout</code>, <code>got update</code>, <code>got cherrypick</code>, <code>got backout</code>, <code>got rebase</code>, and <code>got histedit</code> are in progress. This flag is always cleared before the entry is written to disk.</dd> 
<dt>NO_BLOB</dt> 
<dd>The entry's on-disk file content in the work tree is not based on a blob in the repository. The blob object ID of this entry must be considered invalid. This happens when unversioned files are added with <code>got add</code> and when files are added to the work tree by operations such as <code>got cherrypick</code>, <code>got backout</code>, <code>got rebase</code>, and <code>got histedit</code>.</dd> 
<dt>NO_COMMIT</dt> 
<dd>The entry is not based on a commit in the repository. The commit object ID of this entry must be considered invalid. This happens when unversioned files are added with <code>got add</code> and when files are added to the work tree by operations such as <code>got cherrypick</code>, <code>got backout</code>, <code>got rebase</code>, and <code>got histedit</code>.</dd> 
<dt>NO_FILE_ON_DISK</dt> 
<dd>The entry has no corresponding on-disk file in the work tree. This happens when files are removed with <code>got remove</code>.</dd> </dl> </dd> 
<dt>Path data</dt> 
<dd>The path of the entry, relative to the work tree root. Path data is of variable length and NUL-padded to a multiple of 8 bytes.</dd> 
<dt>Staged blob object ID</dt> 
<dd>The hash of a blob object containing file content which has been staged for commit. The hash is stored as binary data. Only present if a file addition or modification has been staged with <code>got stage</code>.</dd>
</dl>
<p>A corrupt or missing file index can be recreated on demand as follows:</p>

<p><code>$ mv .got/file-index .got/file-index.bad</code></p>
<p><code>$ got update # re-create .got/file-index</code></p>
<p><code>$ find . -type f -exec touch {} + # update timestamp of all files</code></p>
<p><code>$ got update # sync timestamps</code></p>
<p>When the file index is modified, it is read into memory in its entirety, modified in place, and written to a temporary file. This temporary file is then moved on top of the old file index with <a href="/docs/linux/man/2-rename/">rename</a>(2). This ensures that no other processes see an inconsistent file index which is in the process of being written.</p>
<p>Work tree meta data must only be modified while the work tree's lock file has been exclusively locked with <a href="/docs/linux/man/3-lockf/">lockf</a>(3).</p>
<p>Each work tree has a universal unique identifier. When a work tree is checked out or updated, this identifier is used to create a reference to the current base commit in the Git repository. The presence of this reference prevents the Git garbage collector and <code>gotadmin cleanup</code> from discarding the base commit and any objects it refers to. When a work tree is no longer needed, its reference can be deleted from the Git repository with <code>got ref -d</code>.</p> <h2>FILES</h2>
<dl> 
<dt>.got</dt> 
<dd>Meta-data directory where all files listed below reside.</dd> 
<dt>base-commit</dt> 
<dd>hash digest hex-string representation of the current base commit.</dd> 
<dt>file-index</dt> 
<dd>File status information.</dd> 
<dt>format</dt> 
<dd>Work tree format number.</dd> 
<dt>got.conf</dt> 
<dd>Configuration file for got(1). See got.conf(5).</dd> 
<dt>head-ref</dt> 
<dd>Name of the reference to the current branch.</dd> 
<dt>lock</dt> 
<dd>Lock file to obtain exclusive write access to meta data.</dd> 
<dt>path-prefix</dt> 
<dd>Path inside repository the work tree was checked out from.</dd> 
<dt>repository</dt> 
<dd>Path to the repository the work tree was checked out from.</dd> 
<dt>uuid</dt> 
<dd>A universal unique identifier for the work tree.</dd>
</dl> <h2>SEE ALSO</h2>
<p>got(1), <a href="/docs/linux/man/2-rename/">rename</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-umask/">umask</a>(2), <a href="/docs/linux/man/3-flock/">flock</a>(3), git-repository(5), got.conf(5)</p>
