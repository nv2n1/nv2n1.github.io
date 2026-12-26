---

title: "git-symbolic-ref(1)"
name: "git-symbolic-ref"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-symbolic-ref/"
description: "git-symbolic-ref – Read, modify and delete symbolic refs"
---

<p>git-symbolic-ref – Read, modify and delete symbolic refs</p> <h2>SYNOPSIS</h2>
<pre><code>git symbolic-ref [-m &lt;reason&gt;] &lt;name&gt; &lt;ref&gt;
git symbolic-ref [-q] [--short] [--no-recurse] &lt;name&gt;
git symbolic-ref --delete [-q] &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Given one argument, reads which branch head the given symbolic ref refers to and outputs its path, relative to the <b>.git/</b> directory. Typically you would give <b>HEAD</b> as the &lt;name&gt; argument to see which branch your working tree is on.</p>
<p>Given two arguments, creates or updates a symbolic ref &lt;name&gt; to point at the given branch &lt;ref&gt;.</p>
<p>Given <b>--delete</b> and an additional argument, deletes the given symbolic ref.</p>
<p>A symbolic ref is a regular file that stores a string that begins with <b>ref:</b> <b>refs/</b>. For example, your <b>.git/HEAD</b> is a regular file whose content is <b>ref:</b> <b>refs/heads/master</b>.</p> <h2>OPTIONS</h2>
<p>-d, --delete</p>
<p>Delete the symbolic ref &lt;name&gt;.</p>
<p>-q, --quiet</p>
<p>Do not issue an error message if the &lt;name&gt; is not a symbolic ref but a detached HEAD; instead exit with non-zero status silently.</p>
<p>--short</p>
<p>When showing the value of &lt;name&gt; as a symbolic ref, try to shorten the value, e.g. from <b>refs/heads/master</b> to <b>master</b>.</p>
<p>--recurse, --no-recurse</p>
<p>When showing the value of &lt;name&gt; as a symbolic ref, if &lt;name&gt; refers to another symbolic ref, follow such a chain of symbolic refs until the result no longer points at a symbolic ref (<b>--recurse</b>, which is the default). <b>--no-recurse</b> stops after dereferencing only a single level of symbolic ref.</p>
<p>-m</p>
<p>Update the reflog for &lt;name&gt; with &lt;reason&gt;. This is valid only when creating or updating a symbolic ref.</p> <h2>NOTES</h2>
<p>In the past, <b>.git/HEAD</b> was a symbolic link pointing at <b>refs/heads/master</b>. When we wanted to switch to another branch, we did <b>ln</b> <b>-sf</b> <b>refs/heads/newbranch</b> <b>.git/HEAD</b>, and when we wanted to find out which branch we are on, we did <b>readlink</b> <b>.git/HEAD</b>. But symbolic links are not entirely portable, so they are now deprecated and symbolic refs (as described above) are used by default.</p>
<p><i>git symbolic-ref</i> will exit with status 0 if the contents of the symbolic ref were printed correctly, with status 1 if the requested name is not a symbolic ref, or 128 if another error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
