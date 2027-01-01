---
title: "git-annex-import(1)"
name: "git-annex-import"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-import/"
description: "git-annex-import – import files from a special remote"
---

<p>git-annex-import – import files from a special remote</p> <h2>SYNOPSIS</h2>
<pre><code>git annex import --from remote branch[:subdir] | [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a way to import a tree of files from elsewhere into your git-annex repository. It can import files from a git-annex special remote, or from a directory.</p> <h2>IMPORTING FROM A SPECIAL REMOTE</h2>
<p>Importing from a special remote first downloads or hashes all new content from it, and then constructs a git commit that reflects files that have changed on the special remote since the last time git-annex looked at it. Merging that commit into your repository will update it to reflect changes made on the special remote.</p>
<p>This way, something can be using the special remote for file storage, adding files, modifying files, and deleting files, and you can track those changes using git-annex.</p>
<p>You can combine using <b>git annex import</b> to fetch changes from a special remote with <b>git annex export</b> to send your local changes to the special remote.</p>
<p>You can only import from special remotes that were configured with <b>importtree=yes</b> when set up with git-annex-initremote(1). Only some kinds of special remotes will let you configure them this way. A perhaps non-exhaustive list is the directory, s3, and adb special remotes.</p>
<p>To import from a special remote, you must specify the name of a branch. A corresponding remote tracking branch will be updated by <b>git annex import</b>. After that point, it's the same as if you had run a <b>git fetch</b> from a regular git remote; you can merge the changes into your currently checked out branch.</p>
<p>For example:</p>
<p> <br/> git annex import master --from myremote <br/> git annex merge --allow-unrelated-histories myremote/master</p>
<p>You could just as well use <b>git merge --allow-unrelated-histories myremote/master</b> as the second step, but using <b>git-annex merge</b> avoids a couple of gotchas. When using adjusted branches, it adjusts the branch before merging from it.</p>
<p>The --allow-unrelated-histories option is needed for at least the first merge of an imported remote tracking branch, since the branch's history is not connected. Think of this as the remote being a separate git repository with its own files. If you first <b>git annex export</b> files to a remote, and then <b>git annex import</b> from it, you won't need that option.</p>
<p>You can import into a subdirectory, using the &quot;branch:subdir&quot; syntax. For example, if &quot;camera&quot; is a special remote that accesses a camera, and you want to import those into the photos directory, rather than to the root of your repository:</p>
<p> <br/> git annex import master:photos --from camera <br/> git merge camera/master</p>
<p>The <b>git annex sync --content</b> command (and the git-annex assistant) can also be used to import from a special remote. To do this, you need to configure &quot;remote.&lt;name&gt;.annex-tracking-branch&quot; to tell it what branch to track. For example:</p>
<p> <br/> git config remote.myremote.annex-tracking-branch master <br/> git annex sync --content</p>
<p>Any files that are gitignored will not be included in the import, but will be left on the remote.</p>
<p>When the special remote has a preferred content expression set by git-annex-wanted(1), that is used to pick which files to import from it. Files that are not preferred content of the remote will not be imported from it, but will be left on the remote.</p>
<p>So for example, a preferred content expression like <b>&quot;include=*.jpeg or largerthan=100mb&quot;</b> will make only jpegs and large files be imported.</p>
<p>Parts of a preferred content expression that relate to the key, such as &quot;copies=&quot; are ignored when importing, because the key is not known before importing.</p>
<p>Things in the expression like &quot;include=&quot; match relative to the top of the tree of files on the remote, even when importing into a subdirectory.</p> <h2>OPTIONS FOR IMPORTING FROM A SPECIAL REMOTE</h2>
<dl> 
<dt><b>--content</b>, <b>--no-content</b></dt> 
 
 
<dd>Controls whether annexed content is downloaded from the special remote.</dd> 
 
<dd>The default is to download content into the git-annex repository.</dd> 
 
<dd>With --no-content, git-annex keys are generated from information provided by the special remote, without downloading it. Commands like <b>git-annex get</b> can later be used to download files, as desired. The --no-content option is not supported by all special remotes.</dd> 
<dt><b>--message=msg</b> <b>-m msg</b></dt> 
<dd>Use this option to specify a commit message for the changes that have been made to the special remote since the last import from it.</dd> 
 
<dd>If multiple -m options are given, their values are concatenated as separate paragraphs.</dd>
</dl> <h2>IMPORTING FROM A DIRECTORY</h2>
<p>When run with a path, <b>git annex import</b> **moves** files from somewhere outside the git working copy, and adds them to the annex. In contrast to importing from a special directory remote, imported files are **deleted from the given path**.</p>
<p>This is a legacy interface. It is still supported, but please consider switching to importing from a directory special remote instead, using the interface documented above.</p>
<p>Individual files to import can be specified. If a directory is specified, the entire directory is imported. Please note that the following instruction will **delete all files from the source directory**.</p>
<p> <br/> git annex import /media/camera/DCIM/*</p>
<p>When importing files, there's a possibility of importing a duplicate of a file that is already known to git-annex -- its content is either present in the local repository already, or git-annex knows of another repository that contains it, or it was present in the annex before but has been removed now.</p>
<p>By default, importing a duplicate of a known file will result in a new filename being added to the repository, so the duplicate file is present in the repository twice. (With all checksumming backends, including the default SHA256E, only one copy of the data will be stored.)</p>
<p>Several options can be used to adjust handling of duplicate files, see <b>--duplicate</b>, <b>--deduplicate</b>, <b>--skip-duplicates</b>, <b>--clean-duplicates</b>, and <b>--reinject-duplicates</b> documentation below.</p>
<p>symbolic links in the directory being imported are skipped to avoid accidentially importing things outside the directory that import was ran on. The directory that import is run on can, however inself be a symbolic link, and that symbolic link will be followed.</p> <h2>OPTIONS FOR IMPORTING FROM A DIRECTORY</h2>
<dl> 
<dt><b>--duplicate</b></dt> 
 
 
<dd>Do not delete files from the import location.</dd> 
 
<dd>Running with this option repeatedly can import the same files into different git repositories, or branches, or different locations in a git repository.</dd> 
<dt><b>--deduplicate</b></dt> 
<dd>Only import files that are not duplicates; duplicate files will be deleted from the import location.</dd> 
<dt><b>--skip-duplicates</b></dt> 
<dd>Only import files that are not duplicates. Avoids deleting any files from the import location.</dd> 
<dt><b>--clean-duplicates</b></dt> 
<dd>Does not import any files, but any files found in the import location that are duplicates are deleted.</dd> 
<dt><b>--reinject-duplicates</b></dt> 
<dd>Imports files that are not duplicates. Files that are duplicates have their content reinjected into the annex (similar to git-annex-reinject(1)).</dd> 
<dt><b>--force</b></dt> 
<dd>Allow existing files to be overwritten by newly imported files.</dd> 
 
<dd>Also, causes .gitignore to not take effect when adding files.</dd> 
<dt>file matching options</dt> 
<dd>Many of the git-annex-matching-options(1) can be used to specify files to import.</dd> 
 
<dd>git annex import /dir --include='*.png'</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
 
 
<dd>Imports multiple files in parallel. This may be faster. For example: <b>-J4</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use for the imported files.</dd> 
<dt><b>--no-check-gitignore</b></dt> 
<dd>Add gitignored files.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>CAVEATS</h2>
<p>Note that using <b>--deduplicate</b> or <b>--clean-duplicates</b> with the WORM backend does not look at file content, but filename and mtime.</p>
<p>If annex.largefiles is configured, and does not match a file, git annex import will add the non-large file directly to the git repository, instead of to the annex.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-add(1)</p>
<p>git-annex-export(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
