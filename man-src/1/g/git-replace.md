---

title: "git-replace(1)"
name: "git-replace"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-replace/"
description: "git-replace – Create, list, delete refs to replace objects"
---

<p>git-replace – Create, list, delete refs to replace objects</p> <h2>SYNOPSIS</h2>
<pre><code>git replace [-f] &lt;object&gt; &lt;replacement&gt;
git replace [-f] --edit &lt;object&gt;
git replace [-f] --graft &lt;commit&gt; [&lt;parent&gt;...]
git replace [-f] --convert-graft-file
git replace -d &lt;object&gt;...
git replace [--format=&lt;format&gt;] [-l [&lt;pattern&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>Adds a <i>replace</i> reference in <b>refs/replace/</b> namespace.</p>
<p>The name of the <i>replace</i> reference is the SHA-1 of the object that is replaced. The content of the <i>replace</i> reference is the SHA-1 of the replacement object.</p>
<p>The replaced object and the replacement object must be of the same type. This restriction can be bypassed using <b>-f</b>.</p>
<p>Unless <b>-f</b> is given, the <i>replace</i> reference must not yet exist.</p>
<p>There is no other restriction on the replaced and replacement objects. Merge commits can be replaced by non-merge commits and vice versa.</p>
<p>Replacement references will be used by default by all Git commands except those doing reachability traversal (prune, pack transfer and fsck).</p>
<p>It is possible to disable the use of replacement references for any command using the <b>--no-replace-objects</b> option just after <i>git</i>.</p>
<p>For example if commit <i>foo</i> has been replaced by commit <i>bar</i>:</p>
 <pre>$ git --no-replace-objects cat-file commit foo</pre> 
<p>shows information about commit <i>foo</i>, while:</p>
 <pre>$ git cat-file commit foo</pre> 
<p>shows information about commit <i>bar</i>.</p>
<p>The <b>GIT_NO_REPLACE_OBJECTS</b> environment variable can be set to achieve the same effect as the <b>--no-replace-objects</b> option.</p> <h2>OPTIONS</h2>
<p>-f, --force</p>
<p>If an existing replace ref for the same object exists, it will be overwritten (instead of failing).</p>
<p>-d, --delete</p>
<p>Delete existing replace refs for the given objects.</p>
<p>--edit &lt;object&gt;</p>
<p>Edit an object’s content interactively. The existing content for &lt;object&gt; is pretty-printed into a temporary file, an editor is launched on the file, and the result is parsed to create a new object of the same type as &lt;object&gt;. A replacement ref is then created to replace &lt;object&gt; with the newly created object. See <b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1) for details about how the editor will be chosen.</p>
<p>--raw</p>
<p>When editing, provide the raw object contents rather than pretty-printed ones. Currently this only affects trees, which will be shown in their binary form. This is harder to work with, but can help when repairing a tree that is so corrupted it cannot be pretty-printed. Note that you may need to configure your editor to cleanly read and write binary data.</p>
<p>--graft &lt;commit&gt; [&lt;parent&gt;...]</p>
<p>Create a graft commit. A new commit is created with the same content as &lt;commit&gt; except that its parents will be [&lt;parent&gt;...] instead of &lt;commit&gt;'s parents. A replacement ref is then created to replace &lt;commit&gt; with the newly created commit. Use <b>--convert-graft-file</b> to convert a <b>$GIT_DIR/info/grafts</b> file and use replace refs instead.</p>
<p>--convert-graft-file</p>
<p>Creates graft commits for all entries in <b>$GIT_DIR/info/grafts</b> and deletes that file upon success. The purpose is to help users with transitioning off of the now-deprecated graft file.</p>
<p>-l &lt;pattern&gt;, --list &lt;pattern&gt;</p>
<p>List replace refs for objects that match the given pattern (or all if no pattern is given). Typing &quot;git replace&quot; without arguments, also lists all replace refs.</p>
<p>--format=&lt;format&gt;</p>
<p>When listing, use the specified &lt;format&gt;, which can be one of <i>short</i>, <i>medium</i> and <i>long</i>. When omitted, the format defaults to <i>short</i>.</p> <h2>FORMATS</h2>
<p>The following formats are available:</p>

<p>•<i>short</i>: &lt;replaced-sha1&gt;</p>

<p>•<i>medium</i>: &lt;replaced-sha1&gt; → &lt;replacement-sha1&gt;</p>

<p>•<i>long</i>: &lt;replaced-sha1&gt; (&lt;replaced-type&gt;) → &lt;replacement-sha1&gt; (&lt;replacement-type&gt;)</p> <h2>CREATING REPLACEMENT OBJECTS</h2>
<p><b><a href="/docs/linux/man/1-git-hash-object/">git-hash-object</a></b>(1), <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1), and <b>git-filter-repo</b>[1], among other git commands, can be used to create replacement objects from existing objects. The <b>--edit</b> option can also be used with <i>git replace</i> to create a replacement object by editing an existing object.</p>
<p>If you want to replace many blobs, trees or commits that are part of a string of commits, you may just want to create a replacement string of commits and then only replace the commit at the tip of the target string of commits with the commit at the tip of the replacement string of commits.</p> <h2>BUGS</h2>
<p>Comparing blobs or trees that have been replaced with those that replace them will not work properly. And using <b>git</b> <b>reset</b> <b>--hard</b> to go back to a replaced commit will move the branch to the replacement commit instead of the replaced commit.</p>
<p>There may be other problems when using <i>git rev-list</i> related to pending objects.</p> <h2>CAVEATS</h2>
<p>The existence of replace objects or commit grafts turns off reading or writing to the commit-graph, which can cause performance issues. See <b><a href="/docs/linux/man/1-git-commit-graph/">git-commit-graph</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-hash-object/">git-hash-object</a></b>(1) <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) <b><a href="/docs/linux/man/1-git-tag/">git-tag</a></b>(1) <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) <b><a href="/docs/linux/man/1-git-var/">git-var</a></b>(1) <b><a href="/docs/linux/man/1-git/">git</a></b>(1) <b>git-filter-repo</b>[1]</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>git-filter-repo</dd>
</dl>
<p>https://github.com/newren/git-filter-repo</p>
