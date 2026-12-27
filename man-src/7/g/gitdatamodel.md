---
title: "gitdatamodel(7)"
name: "gitdatamodel"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gitdatamodel/"
description: "gitdatamodel – Git's core data model"
---

<p>gitdatamodel – Git's core data model</p> <h2>SYNOPSIS</h2>
<pre><code>gitdatamodel</code></pre><h2>DESCRIPTION</h2>
<p>It’s not necessary to understand Git’s data model to use Git, but it’s very helpful when reading Git’s documentation so that you know what it means when the documentation says &quot;object&quot;, &quot;reference&quot; or &quot;index&quot;.</p>
<p>Git’s core operations use 4 kinds of data:</p>

<p>1.Objects: commits, trees, blobs, and tag objects</p>

<p>2.References: branches, tags, remote-tracking branches, etc</p>

<p>3.The index, also known as the staging area</p>

<p>4.Reflogs: logs of changes to references (&quot;ref log&quot;)</p> <h2>OBJECTS</h2>
<p>All of the commits and files in a Git repository are stored as &quot;Git objects&quot;. Git objects never change after they’re created, and every object has an ID, like <b>1b61de420a21a2f1aaef93e38ecd0e45e8bc9f0a</b>.</p>
<p>This means that if you have an object’s ID, you can always recover its exact contents as long as the object hasn’t been deleted.</p>
<p>Every object has:</p>

<p>1.an <b>ID</b> (aka &quot;object name&quot;), which is a cryptographic hash of its type and contents. It’s fast to look up a Git object using its ID. This is usually represented in hexadecimal, like <b>1b61de420a21a2f1aaef93e38ecd0e45e8bc9f0a</b>.</p>

<p>2.a <b>type</b>. There are 4 types of objects: commits, trees, blobs, and tag objects.</p>

<p>3.<b>contents</b>. The structure of the contents depends on the type.</p>
<p>Here’s how each type of object is structured:</p>
<p>commit</p>
<p>A commit contains these required fields (though there are other optional fields):</p>
<p>1.The full directory structure of all the files in that version of the repository and each file’s contents, stored as the <b>tree</b> ID of the commit’s top-level directory</p>

<p>2.Its <b>parent commit ID(s)</b>. The first commit in a repository has 0 parents, regular commits have 1 parent, merge commits have 2 or more parents</p>

<p>3.An <b>author</b> and the time the commit was authored</p>

<p>4.A <b>committer</b> and the time the commit was committed</p>

<p>5.A <b>commit message</b></p><p>Here’s how an example commit is stored:</p>
 <pre>tree 1b61de420a21a2f1aaef93e38ecd0e45e8bc9f0a
parent 4ccb6d7b8869a86aae2e84c56523f8705b50c647
author Maya &lt;maya@example.com&gt; 1759173425 -0400
committer Maya &lt;maya@example.com&gt; 1759173425 -0400
Add README</pre> <p>Like all other objects, commits can never be changed after they’re created. For example, &quot;amending&quot; a commit with <b>git</b> <b>commit</b> <b>--amend</b> creates a new commit with the same parent.</p>
<p>Git does not store the diff for a commit: when you ask Git to show the commit with <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), it calculates the diff from its parent on the fly.</p> <p>tree</p>
<p>A tree is how Git represents a directory. It can contain files or other trees (which are subdirectories). It lists, for each item in the tree:</p>
<p>1.The <b>filename</b>, for example <b>hello.py</b></p>

<p>2.The <b>file type</b>, which must be one of these five types:</p>
<p>•<b>regular file</b></p>

<p>•<b>executable file</b></p>

<p>•<b>symbolic link</b></p>

<p>•<b>directory</b></p>

<p>•<b>gitlink</b> (for use with submodules)</p> 
<p>3.The <b>object ID</b> with the contents of the file, directory, or gitlink.</p><p>For example, this is how a tree containing one directory (<b>src</b>) and one file (<b>README.md</b>) is stored:</p>
 <pre>100644 blob 8728a858d9d21a8c78488c8b4e70e531b659141f README.md
040000 tree 89b1d2e0495f66d6929f4ff76ff1bb07fc41947d src</pre>  
<p><br/>
<b>Note</b></p><p>In the output above, Git displays the file type of each tree entry using a format that’s loosely modelled on Unix file modes (<b>100644</b> is &quot;regular file&quot;, <b>100755</b> is &quot;executable file&quot;, <b>120000</b> is &quot;symbolic link&quot;, <b>040000</b> is &quot;directory&quot;, and <b>160000</b> is &quot;gitlink&quot;). It also displays the object’s type: <b>blob</b> for files and symlinks, <b>tree</b> for directories, and <b>commit</b> for gitlinks.</p>
 <p>blob</p>
<p>A blob object contains a file’s contents.</p><p>When you make a commit, Git stores the full contents of each file that you changed as a blob. For example, if you have a commit that changes 2 files in a repository with 1000 files, that commit will create 2 new blobs, and use the previous blob ID for the other 998 files. This means that commits can use relatively little disk space even in a very large repository.</p> <p>tag object</p>
<p>Tag objects contain these required fields (though there are other optional fields):</p>
<p>1.The <b>ID</b> of the object it references</p>

<p>2.The <b>type</b> of the object it references</p>

<p>3.The <b>tagger</b> and tag date</p>

<p>4.A <b>tag message</b>, similar to a commit message</p> <p>Here’s how an example tag object is stored:</p>
 <pre>object 750b4ead9c87ceb3ddb7a390e6c7074521797fb3
type commit
tag v1.0.0
tagger Maya &lt;maya@example.com&gt; 1759927359 -0400
Release version 1.0.0</pre> 

<p><br/>
<b>Note</b></p><p>All of the examples in this section were generated with <b>git</b> <b>cat-file</b> <b>-p</b> <i>&lt;object-id&gt;</i>.</p>
 <h2>REFERENCES</h2>
<p>References are a way to give a name to a commit. It’s easier to remember &quot;the changes I’m working on are on the <b>turtle</b> branch&quot; than &quot;the changes are in commit bb69721404348e&quot;. Git often uses &quot;ref&quot; as shorthand for &quot;reference&quot;.</p>
<p>References can either refer to:</p>

<p>1.An object ID, usually a commit ID</p>

<p>2.Another reference. This is called a &quot;symbolic reference&quot;</p>
<p>References are stored in a hierarchy, and Git handles references differently based on where they are in the hierarchy. Most references are under <b>refs/</b>. Here are the main types:</p>
<p>branches: <b>refs/heads/</b><i>&lt;name&gt;</i></p>
<p>A branch refers to a commit ID. That commit is the latest commit on the branch.</p><p>To get the history of commits on a branch, Git will start at the commit ID the branch references, and then look at the commit’s parent(s), the parent’s parent, etc.</p> <p>tags: <b>refs/tags/</b><i>&lt;name&gt;</i></p>
<p>A tag refers to a commit ID, tag object ID, or other object ID. There are two types of tags:</p>
<p>1.&quot;Annotated tags&quot;, which reference a tag object ID which contains a tag message</p>

<p>2.&quot;Lightweight tags&quot;, which reference a commit, blob, or tree ID directly</p><p>Even though branches and tags both refer to a commit ID, Git treats them very differently. Branches are expected to change over time: when you make a commit, Git will update your current branch to point to the new commit. Tags are usually not changed after they’re created.</p> <p>HEAD: <b>HEAD</b></p>
<p><b>HEAD</b> is where Git stores your current branch, if there is a current branch. <b>HEAD</b> can either be:</p>
<p>1.A symbolic reference to your current branch, for example <b>ref:</b> <b>refs/heads/main</b> if your current branch is <b>main</b>.</p>

<p>2.A direct reference to a commit ID. In this case there is no current branch. This is called &quot;detached HEAD state&quot;, see the DETACHED HEAD section of <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1) for more.</p> <p>remote-tracking branches: <b>refs/remotes/</b><i>&lt;remote&gt;</i><b>/</b><i>&lt;branch&gt;</i></p>
<p>A remote-tracking branch refers to a commit ID. It’s how Git stores the last-known state of a branch in a remote repository. <b>git</b> <b>fetch</b> updates remote-tracking branches. When <b>git</b> <b>status</b> says &quot;you’re up to date with origin/main&quot;, it’s looking at this.</p><p><b>refs/remotes/</b><i>&lt;remote&gt;</i><b>/HEAD</b> is a symbolic reference to the remote’s default branch. This is the branch that <b>git</b> <b>clone</b> checks out by default.</p> <p>Other references</p>
<p>Git tools may create references anywhere under <b>refs/</b>. For example, <b><a href="/docs/linux/man/1-git-stash/">git-stash</a></b>(1), <b><a href="/docs/linux/man/1-git-bisect/">git-bisect</a></b>(1), and <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1) all create their own references in <b>refs/stash</b>, <b>refs/bisect</b>, etc. Third-party Git tools may also create their own references.</p><p>Git may also create references other than <b>HEAD</b> at the base of the hierarchy, like <b>ORIG_HEAD</b>.</p> 
<p><br/>
<b>Note</b></p><p>Git may delete objects that aren’t &quot;reachable&quot; from any reference or reflog. An object is &quot;reachable&quot; if we can find it by following tags to whatever they tag, commits to their parents or trees, and trees to the trees or blobs that they contain. For example, if you amend a commit with <b>git</b> <b>commit</b> <b>--amend</b>, there will no longer be a branch that points at the old commit. The old commit is recorded in the current branch’s reflog, so it is still &quot;reachable&quot;, but when the reflog entry expires it may become unreachable and get deleted. Reachable objects will never be deleted.</p>
 <h2>THE INDEX</h2>
<p>The index, also known as the &quot;staging area&quot;, is a list of files and the contents of each file, stored as a blob. You can add files to the index or update the contents of a file in the index with <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1). This is called &quot;staging&quot; the file for commit.</p>
<p>Unlike a tree, the index is a flat list of files. When you commit, Git converts the list of files in the index to a directory tree and uses that tree in the new commit.</p>
<p>Each index entry has 4 fields:</p>

<p>1.The <b>file type</b>, which must be one of:</p>
<p>•<b>regular file</b></p>

<p>•<b>executable file</b></p>

<p>•<b>symbolic link</b></p>

<p>•<b>gitlink</b> (for use with submodules)</p> 
<p>2.The <b>blob</b> ID of the file, or (rarely) the <b>commit</b> ID of the submodule</p>

<p>3.The <b>stage number</b>, either 0, 1, 2, or 3. This is normally 0, but if there’s a merge conflict there can be multiple versions of the same filename in the index.</p>

<p>4.The <b>file path</b>, for example <b>src/hello.py</b></p>
<p>It’s extremely uncommon to look at the index directly: normally you’d run <b>git</b> <b>status</b> to see a list of changes between the index and HEAD. But you can use <b>git</b> <b>ls-files</b> <b>--stage</b> to see the index. Here’s the output of <b>git</b> <b>ls-files</b> <b>--stage</b> in a repository with 2 files:</p>
 <pre>100644 8728a858d9d21a8c78488c8b4e70e531b659141f 0 README.md
100644 665c637a360874ce43bf74018768a96d2d4d219a 0 src/hello.py</pre>  <h2>REFLOGS</h2>
<p>Every time a branch, remote-tracking branch, or HEAD is updated, Git updates a log called a &quot;reflog&quot; for that reference. This means that if you make a mistake and &quot;lose&quot; a commit, you can generally recover the commit ID by running <b>git</b> <b>reflog</b> <i>&lt;reference&gt;</i>.</p>
<p>A reflog is a list of log entries. Each entry has:</p>

<p>1.The <b>commit ID</b></p>

<p>2.<b>Timestamp</b> when the change was made</p>

<p>3.<b>Log message</b>, for example <b>pull:</b> <b>Fast-forward</b></p>
<p>Reflogs only log changes made in your local repository. They are not shared with remotes.</p>
<p>You can view a reflog with <b>git</b> <b>reflog</b> <i>&lt;reference&gt;</i>. For example, here’s the reflog for a <b>main</b> branch which has changed twice:</p>
 <pre>$ git reflog main --date=iso --no-decorate
750b4ea main@{2025-09-29 15:17:05 -0400}: commit: Add README
4ccb6d7 main@{2025-09-29 15:16:48 -0400}: commit (initial): Initial commit</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
