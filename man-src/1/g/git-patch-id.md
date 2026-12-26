---

title: "git-patch-id(1)"
name: "git-patch-id"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-patch-id/"
description: "git-patch-id – Compute unique IDs for patches"
---

<p>git-patch-id – Compute unique IDs for patches</p> <h2>SYNOPSIS</h2>
<pre><code>git patch-id [--stable | --unstable | --verbatim]</code></pre><h2>DESCRIPTION</h2>
<p>Read patches from standard input and compute the patch IDs.</p>
<p>A &quot;patch ID&quot; is nothing but a sum of SHA-1 of the file diffs associated with a patch, with line numbers ignored. As such, it’s &quot;reasonably stable&quot;, but at the same time also reasonably unique, i.e., two patches that have the same &quot;patch ID&quot; are almost guaranteed to be the same thing.</p>
<p>The main usecase for this command is to look for likely duplicate commits.</p>
<p>When dealing with <b>git</b> <b>diff-tree</b> <b>--patch</b> output, it takes advantage of the fact that the patch is prefixed with the object name of the commit, and outputs two 40-byte hexadecimal strings. The first string is the patch ID, and the second string is the commit ID. This can be used to make a mapping from patch ID to commit ID for a set or range of commits.</p> <h2>OPTIONS</h2>
<p><b>--verbatim</b></p>
<p>Calculate the patch ID of the input as it is given, do not strip any whitespace. Implies <b>--stable</b> and forbids <b>--unstable</b>.</p><p>This is the default if <b>patchid.verbatim</b> is <b>true</b>.</p> <p><b>--stable</b></p>
<p>Use a &quot;stable&quot; sum of hashes as the patch ID. With this option:</p>
<p>•Reordering file diffs that make up a patch does not affect the ID. In particular, two patches produced by comparing the same two trees with two different settings for <b>-O</b><i>&lt;orderfile&gt;</i> result in the same patch ID signature, thereby allowing the computed result to be used as a key to index some meta-information about the change between the two trees.</p>

<p>•The result is different from the value produced by Git 1.9 and older or produced when an &quot;unstable&quot; hash (see <b>--unstable</b> below) is configured - even when used on a diff output taken without any use of <b>-O</b><i>&lt;orderfile&gt;</i>, thereby making existing databases storing such &quot;unstable&quot; or historical patch IDs unusable.</p>

<p>•All whitespace within the patch is ignored and does not affect the ID.</p>
<p>This is the default if <b>patchid.stable</b> is set to <b>true</b>.</p> <p><b>--unstable</b></p>
<p>Use an &quot;unstable&quot; hash as the patch ID. With this option, the result produced is compatible with the patch ID value produced by Git 1.9 and older and whitespace is ignored. Users with pre-existing databases storing patch IDs produced by Git 1.9 and older (who do not deal with reordered patches) may want to use this option.</p><p>This is the default.</p> <h2>EXAMPLES</h2>
<p><b><a href="/docs/linux/man/1-git-cherry/">git-cherry</a></b>(1) shows what commits from a branch have patch ID equivalent commits in some upstream branch. But it only tells you whether such a commit exists or not. What if you wanted to know the relevant commits in the upstream? We can use this command to make a mapping between your branch and the upstream branch:</p>
 <pre>#!/bin/sh
upstream=&quot;$1&quot;
branch=&quot;$2&quot;
test -z &quot;$branch&quot; &amp;&amp; branch=HEAD
limit=&quot;$3&quot;
if test -n &quot;$limit&quot;
then
    tail_opts=&quot;$limit&quot;..&quot;$upstream&quot;
else
    since=$(git log --format=%aI &quot;$upstream&quot;..&quot;$branch&quot; | tail -1)
    tail_opts=--since=&quot;$since&quot;' '&quot;$upstream&quot;
fi
for_branch=$(mktemp)
for_upstream=$(mktemp)
git rev-list --no-merges &quot;$upstream&quot;..&quot;$branch&quot; |
    git diff-tree --patch --stdin |
    git patch-id  --stable | sort &gt;&quot;$for_branch&quot;
git rev-list --no-merges $tail_opts |
    git diff-tree --patch --stdin |
    git patch-id  --stable | sort &gt;&quot;$for_upstream&quot;
join -a1 &quot;$for_branch&quot; &quot;$for_upstream&quot; | cut -d' ' -f2,3
rm &quot;$for_branch&quot;
rm &quot;$for_upstream&quot;</pre> 
<p>Now the first column shows the commit from your branch and the second column shows the patch ID equivalent commit, if it exists.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-cherry/">git-cherry</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
