---
title: "git-lfs(1)"
name: "git-lfs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs/"
description: "git-lfs – Work with large files in Git repositories"
---

<p>git-lfs – Work with large files in Git repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Git LFS is a system for managing and versioning large files in association with a Git repository. Instead of storing the large files within the Git repository as blobs, Git LFS stores special &quot;pointer files&quot; in the repository, while storing the actual file contents on a Git LFS server. The contents of the large file are downloaded automatically when needed, for example when a Git branch containing the large file is checked out.</p>
<p>Git LFS works by using a &quot;smudge&quot; filter to look up the large file contents based on the pointer file, and a &quot;clean&quot; filter to create a new version of the pointer file when the large file’s contents change. It also uses a pre-push hook to upload the large file contents to the Git LFS server whenever a commit containing a new large file version is about to be pushed to the corresponding Git server.</p> <h2>COMMANDS</h2>
<p>Like Git, Git LFS commands are separated into high level (&quot;porcelain&quot;) commands and low level (&quot;plumbing&quot;) commands.</p> <h3>High level porcelain commands</h3>
<p>git-lfs-checkout(1)</p>
<p>Populate working copy with real content from Git LFS files.</p>
<p>git-lfs-completion(1)</p>
<p>Generate shell scripts for command-line tab-completion of Git LFS commands.</p>
<p>git-lfs-dedup(1)</p>
<p>De-duplicate Git LFS files.</p>
<p>git-lfs-env(1)</p>
<p>Display the Git LFS environment.</p>
<p>git-lfs-ext(1)</p>
<p>Display Git LFS extension details.</p>
<p>git-lfs-fetch(1)</p>
<p>Download Git LFS files from a remote.</p>
<p>git-lfs-fsck(1)</p>
<p>Check Git LFS files for consistency.</p>
<p>git-lfs-install(1)</p>
<p>Install Git LFS configuration.</p>
<p>git-lfs-lock(1)</p>
<p>Set a file as &quot;locked&quot; on the Git LFS server.</p>
<p>git-lfs-locks(1)</p>
<p>List currently &quot;locked&quot; files from the Git LFS server.</p>
<p>git-lfs-logs(1)</p>
<p>Show errors from the Git LFS command.</p>
<p>git-lfs-ls-files(1)</p>
<p>Show information about Git LFS files in the index and working tree.</p>
<p>git-lfs-migrate(1)</p>
<p>Migrate history to or from Git LFS</p>
<p>git-lfs-prune(1)</p>
<p>Delete old Git LFS files from local storage</p>
<p>git-lfs-pull(1)</p>
<p>Fetch Git LFS changes from the remote &amp; checkout any required working tree files.</p>
<p>git-lfs-push(1)</p>
<p>Push queued large files to the Git LFS endpoint.</p>
<p>git-lfs-status(1)</p>
<p>Show the status of Git LFS files in the working tree.</p>
<p>git-lfs-track(1)</p>
<p>View or add Git LFS paths to Git attributes.</p>
<p>git-lfs-uninstall(1)</p>
<p>Uninstall Git LFS by removing hooks and smudge/clean filter configuration.</p>
<p>git-lfs-unlock(1)</p>
<p>Remove &quot;locked&quot; setting for a file on the Git LFS server.</p>
<p>git-lfs-untrack(1)</p>
<p>Remove Git LFS paths from Git Attributes.</p>
<p>git-lfs-update(1)</p>
<p>Update Git hooks for the current Git repository.</p>
<p>git-lfs-version(1)</p>
<p>Report the version number.</p> <h3>Low level plumbing commands</h3>
<p>git-lfs-clean(1)</p>
<p>Git clean filter that converts large files to pointers.</p>
<p>git-lfs-filter-process(1)</p>
<p>Git process filter that converts between large files and pointers.</p>
<p>git-lfs-merge-driver(1)</p>
<p>Merge text-based LFS files</p>
<p>git-lfs-pointer(1)</p>
<p>Build and compare pointers.</p>
<p>git-lfs-post-checkout(1)</p>
<p>Git post-checkout hook implementation.</p>
<p>git-lfs-post-commit(1)</p>
<p>Git post-commit hook implementation.</p>
<p>git-lfs-post-merge(1)</p>
<p>Git post-merge hook implementation.</p>
<p>git-lfs-pre-push(1)</p>
<p>Git pre-push hook implementation.</p>
<p>git-lfs-smudge(1)</p>
<p>Git smudge filter that converts pointer in blobs to the actual content.</p>
<p>git-lfs-standalone-file(1)</p>
<p>Git LFS standalone transfer adapter for file URLs (local paths).</p> <h2>EXAMPLES</h2>
<p>To get started with Git LFS, the following commands can be used.</p>

<p>1.Setup Git LFS on your system. You only have to do this once per user account:</p> <pre>git lfs install</pre> 
<p>2.Choose the type of files you want to track, for examples all ISO images, with git-lfs-track(1):</p> <pre>git lfs track &quot;*.iso&quot;</pre> 
<p>3.The above stores this information in <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5) files, so that file needs to be added to the repository:</p> <pre>git add .gitattributes</pre> 
<p>4.Commit, push and work with the files normally:</p> <pre>git add file.iso
git commit -m &quot;Add disk image&quot;
git push</pre>
