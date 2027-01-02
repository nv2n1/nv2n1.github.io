---
title: "git-repository(5)"
name: "git-repository"
section: "5"
letter: "g"
url: "/docs/linux/man/5-git-repository/"
description: "git-repository – Git repository format"
---

<p><code>git-repository</code> – Git repository format</p> <h2>DESCRIPTION</h2>
<p>A Git repository stores a series of versioned snapshots of a file hierarchy. Conceptually, the repository's data model is a directed acyclic graph which contains four types of objects as nodes:</p>
<dl> 
<dt>Blobs</dt> 
<dd>The content of tracked files is stored in objects of type <i>blob</i>.</dd> 
<dt>Trees</dt> 
<dd>A <i>tree</i> object points to any number of such blobs, and also to other trees in order to represent a hierarchy of files and directories.</dd> 
<dt>Commits</dt> 
<dd>A <i>commit</i> object points to the root element of one tree, and thus records the state of this entire tree as a snapshot. Commit objects are chained together to form lines of version control history. Most commits have just one successor commit, but commits may be succeeded by an arbitrary number of subsequent commits so that diverging lines of version control history, known as <i>branches</i>, can be represented. A commit which precedes another commit is referred to as that other commit's <i>parent commit</i>. A commit with multiple parents unites disparate lines of history and is known as a <i>merge commit</i>.</dd> 
<dt>Tags</dt> 
<dd>A <i>tag</i> object associates a user-defined label with another object, which is typically a commit object. Tag objects also contain a tag message, as well as author and timestamp information.</dd>
</dl>
<p>Each object is identified by a hash calculated over both the object's header and the data stored in the object. The hashing algorithm used is specified in the repository config file for newer repositories while older ones use SHA1 implicitly.</p> <h2>OBJECT STORAGE</h2>
<p>Loose objects are stored as individual files beneath the directory objects, spread across 256 sub-directories named after the 256 possible hexadecimal values of the first byte of an object identifier. The name of the loose object file corresponds to the remaining hexadecimal byte values of the object's identifier.</p>
<p>A loose object file begins with a header which specifies the type of object as an ASCII string, followed by an ASCII space character, followed by the object data's size encoded as an ASCII number string. The header is terminated by a <b>NUL</b> character, and the remainder of the file contains object data. Loose objects files are compressed with deflate(3).</p>
<p>Multiple objects can be bundled in a <i>pack file</i> for better disk space efficiency and increased run-time performance. The pack file format introduces two additional types of objects:</p>
<dl> 
<dt>Offset Delta Objects</dt> 
<dd>This object is represented as a delta against another object in the same pack file. This other object is referred to by its offset in the pack file.</dd> 
<dt>Reference Delta Objects</dt> 
<dd>This object is represented as a delta against another object in the same pack file. The other object is referred to by its object identifier.</dd>
</dl>
<p>Pack files are self-contained and may not refer to loose objects or objects stored in other pack files. Deltified objects may refer to other deltified objects as their delta base, forming chains of deltas. The ultimate base of a delta chain must be an object of the same type as the original object which is stored in deltified form.</p>
<p>Each pack file is accompanied by a corresponding <i>pack index</i> file, which lists the IDs and offsets of all objects contained in the pack file.</p> <h2>REFERENCES</h2>
<p>A reference associates a name with an object ID. A prominent use of references is providing names to branches in the repository by pointing at commit objects which represent the current tip commit of a branch. Because references may point to arbitrary object IDs, their use is not limited to branches.</p>
<p>The name is a non-empty UTF-8 string with the following disallowed characters: ‘ ’ (space), ~ (tilde), ^ (caret), : (colon), ? (question mark), * (asterisk), [ (opening square bracket), \ (backslash). The name may not be the string “@”, may not begin with a / (slash), and may not begin or end with a . (period). Additionally, the name may not contain the two-character sequences //, .. , and @{.</p>
<p>Reference names may optionally have multiple components separated by the / (slash) character, forming a hierarchy of reference namespaces. Got reserves the refs/got/ reference namespace for internal use.</p>
<p>A symbolic reference associates a name with the name of another reference. The most prominent example is the HEAD reference which points at the name of the repository's default branch reference.</p>
<p>References are stored either as a plain file within the repository, typically under the refs/ directory, or in the packed-refs file which contains one reference definition per line.</p>
<p>Any object which is not directly or indirectly reachable via a reference is subject to deletion by Git's garbage collector or <code>gotadmin cleanup</code>.</p> <h2>FILES</h2>
<dl> 
<dt>HEAD</dt> 
<dd>A reference to the current head commit of the Git work tree. In bare repositories, this file serves as a default reference.</dd> 
<dt>ORIG_HEAD</dt> 
<dd>Reference to original head commit. Set by some Git operations.</dd> 
<dt>FETCH_HEAD</dt> 
<dd>Reference to a branch tip commit most recently fetched from another repository.</dd> 
<dt>branches/</dt> 
<dd>Legacy directory used by the deprecated Gogito Git interface.</dd> 
<dt>config</dt> 
<dd>Git configuration file. See <a href="/docs/linux/man/1-git-config/">git-config</a>(1).</dd> 
<dt>description</dt> 
<dd>A human-readable description of the repository.</dd> 
<dt>got.conf</dt> 
<dd>Configuration file for got(1). See got.conf(5).</dd> 
<dt>hooks/</dt> 
<dd>This directory contains hook scripts to run when certain events occur.</dd> 
<dt>index</dt> 
<dd>The file index used by <a href="/docs/linux/man/1-git/">git</a>(1). This file is not used by got(1), which uses the got-worktree(5) file index instead.</dd> 
<dt>info</dt> 
<dd>Various configuration items.</dd> 
<dt>logs/</dt> 
<dd>Directory where reflogs are stored.</dd> 
<dt>objects/</dt> 
<dd>Loose and packed objects are stored in this directory.</dd> 
<dt>packed-refs</dt> 
<dd>A file which stores references. Corresponding on-disk references take precedence over those stored here.</dd> 
<dt>refs/</dt> 
<dd>The default directory to store references in.</dd>
</dl>
<p>A typical Git repository exposes a work tree which allows the user to make changes to versioned files and create new commits. When a Git work tree is present, the actual repository data is stored in a .git subfolder of the repository's root directory. A Git repository without a work tree is known as a “bare” repository. got(1) does not make use of Git's work tree and treats every repository as if it was bare.</p> <h2>SEE ALSO</h2>
<p>got(1), gotadmin(1), deflate(3), <a href="/docs/linux/man/3-sha1/">SHA1</a>(3), got-worktree(5), got.conf(5)</p> <h2>HISTORY</h2>
<p>The Git repository format was initially designed by Linus Torvalds in 2005 and has since been extended by various people involved in the development of the Git version control system.</p> <h2>CAVEATS</h2>
<p>The particular set of disallowed characters in reference names is a consequence of design choices made for the command-line interface of <a href="/docs/linux/man/1-git/">git</a>(1). The same characters are disallowed by Got for compatibility purposes. Got additionally prevents users from creating reference names with a leading - (dash) character, because this is rarely intended and not considered useful.</p>
