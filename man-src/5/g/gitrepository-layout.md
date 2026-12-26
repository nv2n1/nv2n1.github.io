---
title: "gitrepository-layout(5)"
name: "gitrepository-layout"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitrepository-layout/"
description: "gitrepository-layout – Git Repository Layout"
---

<p>gitrepository-layout – Git Repository Layout</p> <h2>SYNOPSIS</h2>
<pre><code>$GIT_DIR/*</code></pre><h2>DESCRIPTION</h2>
<p>A Git repository comes in two different flavours:</p>

<p>•a <b>.git</b> directory at the root of the working tree;</p>

<p>•a <i>&lt;project&gt;</i><b>.git</b> directory that is a <i>bare</i> repository (i.e. without its own working tree), that is typically used for exchanging histories with others by pushing into it and fetching from it.</p>
<p><b>Note</b>: Also you can have a plain text file <b>.git</b> at the root of your working tree, containing <b>gitdir:</b> <i>&lt;path&gt;</i> to point at the real directory that has the repository. This mechanism is called a <i>gitfile</i> and is usually managed via the <b>git</b> <b>submodule</b> and <b>git</b> <b>worktree</b> commands. It is often used for a working tree of a submodule checkout, to allow you in the containing superproject to <b>git</b> <b>checkout</b> a branch that does not have the submodule. The <b>checkout</b> has to remove the entire submodule working tree, without losing the submodule repository.</p>
<p>These things may exist in a Git repository.</p>
<p>objects</p>
<p>Object store associated with this repository. Usually an object store is self sufficient (i.e. all the objects that are referred to by an object found in it are also found in it), but there are a few ways to violate it.</p>
<p>1.You could have an incomplete but locally usable repository by creating a shallow clone. See <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1).</p>

<p>2.You could be using the <b>objects/info/alternates</b> or <b>$GIT_ALTERNATE_OBJECT_DIRECTORIES</b> mechanisms to <i>borrow</i> objects from other object stores. A repository with this kind of incomplete object store is not suitable to be published for use with dumb transports but otherwise is OK as long as <b>objects/info/alternates</b> points at the object stores it borrows from.</p><p>This directory is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/objects&quot; will be used instead.</p> <p>objects/[0-9a-f][0-9a-f]</p>
<p>A newly created object is stored in its own file. The objects are splayed over 256 subdirectories using the first two characters of the sha1 object name to keep the number of directory entries in <b>objects</b> itself to a manageable number. Objects found here are often called <i>unpacked</i> (or <i>loose</i>) objects.</p>
<p>objects/pack</p>
<p>Packs (files that store many objects in compressed form, along with index files to allow them to be randomly accessed) are found in this directory.</p>
<p>objects/info</p>
<p>Additional information about the object store is recorded in this directory.</p>
<p>objects/info/packs</p>
<p>This file is to help dumb transports discover what packs are available in this object store. Whenever a pack is added or removed, <b>git</b> <b>update-server-info</b> should be run to keep this file up to date if the repository is published for dumb transports. <i>git repack</i> does this by default.</p>
<p>objects/info/alternates</p>
<p>This file records paths to alternate object stores that this object store borrows objects from, one pathname per line. Note that not only native Git tools use it locally, but the HTTP fetcher also tries to use it remotely; this will usually work if you have relative paths (relative to the object database, not to the repository!) in your alternates file, but it will not work if you use absolute paths unless the absolute path in filesystem and web URL is the same. See also <b>objects/info/http-alternates</b>.</p>
<p>objects/info/http-alternates</p>
<p>This file records URLs to alternate object stores that this object store borrows objects from, to be used when the repository is fetched over HTTP.</p>
<p>refs</p>
<p>References are stored in subdirectories of this directory. The <i>git prune</i> command knows to preserve objects reachable from refs found in this directory and its subdirectories. This directory is ignored (except refs/bisect, refs/rewritten and refs/worktree) if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/refs&quot; will be used instead.</p>
<p>refs/heads/<b>name</b></p>
<p>records tip-of-the-tree commit objects of branch <b>name</b></p>
<p>refs/tags/<b>name</b></p>
<p>records any object name (not necessarily a commit object, or a tag object that points at a commit object).</p>
<p>refs/remotes/<b>name</b></p>
<p>records tip-of-the-tree commit objects of branches copied from a remote repository.</p>
<p>refs/replace/<i>&lt;obj-sha1&gt;</i></p>
<p>records the SHA-1 of the object that replaces <i>&lt;obj-sha1&gt;</i>. This is similar to info/grafts and is internally used and maintained by <b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1). Such refs can be exchanged between repositories while grafts are not.</p>
<p>packed-refs</p>
<p>records the same information as refs/heads/, refs/tags/, and friends record in a more efficient way. See <b><a href="/docs/linux/man/1-git-pack-refs/">git-pack-refs</a></b>(1). This file is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/packed-refs&quot; will be used instead.</p>
<p>HEAD</p>
<p>A symref (see glossary) to the <b>refs/heads/</b> namespace describing the currently active branch. It does not mean much if the repository is not associated with any working tree (i.e. a <i>bare</i> repository), but a valid Git repository <b>must</b> have the HEAD file; some porcelains may use it to guess the designated &quot;default&quot; branch of the repository (usually <i>master</i>). It is legal if the named branch <i>name</i> does not (yet) exist. In some legacy setups, it is a symbolic link instead of a symref that points at the current branch.</p><p>HEAD can also record a specific commit directly, instead of being a symref to point at the current branch. Such a state is often called <i>detached HEAD.</i> See <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1) for details.</p> <p>config</p>
<p>Repository specific configuration file. This file is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/config&quot; will be used instead.</p>
<p>config.worktree</p>
<p>Working directory specific configuration file for the main working directory in multiple working directory setup (see <b><a href="/docs/linux/man/1-git-worktree/">git-worktree</a></b>(1)).</p>
<p>branches</p>
<p>A deprecated way to store shorthands to be used to specify a URL to <i>git fetch</i>, <i>git pull</i> and <i>git push</i>. A file can be stored as <b>branches/</b><i>&lt;name&gt;</i> and then <i>name</i> can be given to these commands in place of <i>repository</i> argument. See the REMOTES section in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for details. This mechanism is legacy and not likely to be found in modern repositories. This directory is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/branches&quot; will be used instead.</p><p>Git will stop reading remotes from this directory in Git 3.0.</p> <p>hooks</p>
<p>Hooks are customization scripts used by various Git commands. A handful of sample hooks are installed when <i>git init</i> is run, but all of them are disabled by default. To enable, the <b>.sample</b> suffix has to be removed from the filename by renaming. Read <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for more details about each hook. This directory is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/hooks&quot; will be used instead.</p>
<p>common</p>
<p>When multiple working trees are used, most of files in $GIT_DIR are per-worktree with a few known exceptions. All files under <i>common</i> however will be shared between all working trees.</p>
<p>index</p>
<p>The current index file for the repository. It is usually not found in a bare repository.</p>
<p>sharedindex.&lt;SHA-1&gt;</p>
<p>The shared index part, to be referenced by $GIT_DIR/index and other temporary index files. Only valid in split index mode.</p>
<p>info</p>
<p>Additional information about the repository is recorded in this directory. This directory is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/info&quot; will be used instead.</p>
<p>info/refs</p>
<p>This file helps dumb transports discover what refs are available in this repository. If the repository is published for dumb transports, this file should be regenerated by <i>git update-server-info</i> every time a tag or branch is created or modified. This is normally done from the <b>hooks/update</b> hook, which is run by the <i>git-receive-pack</i> command when you <i>git push</i> into the repository.</p>
<p>info/grafts</p>
<p>This file records fake commit ancestry information, to pretend the set of parents a commit has is different from how the commit was actually created. One record per line describes a commit and its fake parents by listing their 40-byte hexadecimal object names separated by a space and terminated by a newline.</p><p>Note that the grafts mechanism is outdated and can lead to problems transferring objects between repositories; see <b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1) for a more flexible and robust system to do the same thing.</p> <p>info/exclude</p>
<p>This file, by convention among Porcelains, stores the exclude pattern list. <b>.gitignore</b> is the per-directory ignore file. <i>git status</i>, <i>git add</i>, <i>git rm</i> and <i>git clean</i> look at it but the core Git commands do not look at it. See also: <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5).</p>
<p>info/attributes</p>
<p>Defines which attributes to assign to a path, similar to per-directory <b>.gitattributes</b> files. See also: <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5).</p>
<p>info/sparse-checkout</p>
<p>This file stores sparse checkout patterns. See also: <b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1).</p>
<p>remotes</p>
<p>Stores shorthands for URL and default refnames for use when interacting with remote repositories via <i>git fetch</i>, <i>git pull</i> and <i>git push</i> commands. See the REMOTES section in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for details. This mechanism is legacy and not likely to be found in modern repositories. This directory is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/remotes&quot; will be used instead.</p><p>Git will stop reading remotes from this directory in Git 3.0.</p> <p>logs</p>
<p>Records of changes made to refs are stored in this directory. See <b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1) for more information. This directory is ignored (except logs/HEAD) if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/logs&quot; will be used instead.</p>
<p>logs/refs/heads/<b>name</b></p>
<p>Records all changes made to the branch tip named <b>name</b>.</p>
<p>logs/refs/tags/<b>name</b></p>
<p>Records all changes made to the tag named <b>name</b>.</p>
<p>shallow</p>
<p>This is similar to <b>info/grafts</b> but is internally used and maintained by shallow clone mechanism. See <b>--depth</b> option to <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) and <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1). This file is ignored if $GIT_COMMON_DIR is set and &quot;$GIT_COMMON_DIR/shallow&quot; will be used instead.</p>
<p>commondir</p>
<p>If this file exists, $GIT_COMMON_DIR (see <b><a href="/docs/linux/man/1-git/">git</a></b>(1)) will be set to the path specified in this file if it is not explicitly set. If the specified path is relative, it is relative to $GIT_DIR. The repository with commondir is incomplete without the repository pointed by &quot;commondir&quot;.</p>
<p>modules</p>
<p>Contains the git-repositories of the submodules.</p>
<p>worktrees</p>
<p>Contains administrative data for linked working trees. Each subdirectory contains the working tree-related part of a linked working tree. This directory is ignored if $GIT_COMMON_DIR is set, in which case &quot;$GIT_COMMON_DIR/worktrees&quot; will be used instead.</p>
<p>worktrees/&lt;id&gt;/gitdir</p>
<p>A text file containing the absolute path back to the .git file that points to here. This is used to check if the linked repository has been manually removed and there is no need to keep this directory any more. The mtime of this file should be updated every time the linked repository is accessed.</p>
<p>worktrees/&lt;id&gt;/locked</p>
<p>If this file exists, the linked working tree may be on a portable device and not available. The presence of this file prevents <b>worktrees/</b><i>&lt;id&gt;</i> from being pruned either automatically or manually by <b>git</b> <b>worktree</b> <b>prune</b>. The file may contain a string explaining why the repository is locked.</p>
<p>worktrees/&lt;id&gt;/config.worktree</p>
<p>Working directory specific configuration file.</p> <h2>GIT REPOSITORY FORMAT VERSIONS</h2>
<p>Every git repository is marked with a numeric version in the <b>core.repositoryformatversion</b> key of its <b>config</b> file. This version specifies the rules for operating on the on-disk repository data. An implementation of git which does not understand a particular version advertised by an on-disk repository MUST NOT operate on that repository; doing so risks not only producing wrong results, but actually losing data.</p>
<p>Because of this rule, version bumps should be kept to an absolute minimum. Instead, we generally prefer these strategies:</p>

<p>•bumping format version numbers of individual data files (e.g., index, packfiles, etc). This restricts the incompatibilities only to those files.</p>

<p>•introducing new data that gracefully degrades when used by older clients (e.g., pack bitmap files are ignored by older clients, which simply do not take advantage of the optimization they provide).</p>
<p>A whole-repository format version bump should only be part of a change that cannot be independently versioned. For instance, if one were to change the reachability rules for objects, or the rules for locking refs, that would require a bump of the repository format version.</p>
<p>Note that this applies only to accessing the repository’s disk contents directly. An older client which understands only format <b>0</b> may still connect via <b>git://</b> to a repository using format <b>1</b>, as long as the server process understands format <b>1</b>.</p>
<p>The preferred strategy for rolling out a version bump (whether whole repository or for a single file) is to teach git to read the new format, and allow writing the new format with a config switch or command line option (for experimentation or for those who do not care about backwards compatibility with older gits). Then after a long period to allow the reading capability to become common, we may switch to writing the new format by default.</p>
<p>The currently defined format versions are:</p> <h3>Version <b>0</b></h3>
<p>This is the format defined by the initial version of git, including but not limited to the format of the repository directory, the repository configuration file, and the object and ref storage. Specifying the complete behavior of git is beyond the scope of this document.</p> <h3>Version <b>1</b></h3>
<p>This format is identical to version <b>0</b>, with the following exceptions:</p>

<p>1.When reading the <b>core.repositoryformatversion</b> variable, a git implementation which supports version 1 MUST also read any configuration keys found in the <b>extensions</b> section of the configuration file.</p>

<p>2.If a version-1 repository specifies any <b>extensions.*</b> keys that the running git has not implemented, the operation MUST NOT proceed. Similarly, if the value of any known key is not understood by the implementation, the operation MUST NOT proceed.</p>
<p>Note that if no extensions are specified in the config file, then <b>core.repositoryformatversion</b> SHOULD be set to <b>0</b> (setting it to <b>1</b> provides no benefit, and makes the repository incompatible with older implementations of git).</p>
<p>The defined extensions are given in the <b>extensions.*</b> section of <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). Any implementation wishing to define a new extension should make a note of it there, in order to claim the name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1), <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1), <b><a href="/docs/linux/man/1-git-pack-refs/">git-pack-refs</a></b>(1), <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1), <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7), <b>The Git User’s Manual</b>[1]</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The Git User’s Manual</dd>
</dl>
<p>file:///usr/share/doc/git/html/user-manual.html</p>
