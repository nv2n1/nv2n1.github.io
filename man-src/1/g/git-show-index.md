---

title: "git-show-index(1)"
name: "git-show-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-show-index/"
description: "git-show-index – Show packed archive index"
---

<p>git-show-index – Show packed archive index</p> <h2>SYNOPSIS</h2>
<pre><code>git show-index [--object-format=&lt;hash-algorithm&gt;] &lt; &lt;pack-idx-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Read the <b>.idx</b> file for a Git packfile (created with <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) or <b><a href="/docs/linux/man/1-git-index-pack/">git-index-pack</a></b>(1)) from the standard input, and dump its contents. The output consists of one object per line, with each line containing two or three space-separated columns:</p>

<p>•the first column is the offset in bytes of the object within the corresponding packfile</p>

<p>•the second column is the object id of the object</p>

<p>•if the index version is 2 or higher, the third column contains the CRC32 of the object data</p>
<p>The objects are output in the order in which they are found in the index file, which should be (in a correctly constructed file) sorted by object id.</p>
<p>Note that you can get more information on a packfile by calling <b><a href="/docs/linux/man/1-git-verify-pack/">git-verify-pack</a></b>(1). However, as this command considers only the index file itself, it’s both faster and more flexible.</p> <h2>OPTIONS</h2>
<p>--object-format=&lt;hash-algorithm&gt;</p>
<p>Specify the given object format (hash algorithm) for the index file. The valid values are <i>sha1</i> and (if enabled) <i>sha256</i>. The default is the algorithm for the current repository (set by <b>extensions.objectFormat</b>), or <i>sha1</i> if no value is set or outside a repository..</p><p>Note: At present, there is no interoperability between SHA-256 repositories and SHA-1 repositories.</p> <p>Historically, we warned that SHA-256 repositories may later need backward incompatible changes when we introduce such interoperability features. Today, we only expect compatible changes. Furthermore, if such changes prove to be necessary, it can be expected that SHA-256 repositories created with today’s Git will be usable by future versions of Git without data loss.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
