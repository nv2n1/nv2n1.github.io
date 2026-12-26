---

title: "git-pack-refs(1)"
name: "git-pack-refs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pack-refs/"
description: "git-pack-refs – Pack heads and tags for efficient repository access"
---

<p>git-pack-refs – Pack heads and tags for efficient repository access</p> <h2>SYNOPSIS</h2>
<pre><code>git pack-refs [--all] [--no-prune] [--auto] [--include &lt;pattern&gt;] [--exclude &lt;pattern&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Traditionally, tips of branches and tags (collectively known as <i>refs</i>) were stored one file per ref in a (sub)directory under <b>$GIT_DIR/refs</b> directory. While many branch tips tend to be updated often, most tags and some branch tips are never updated. When a repository has hundreds or thousands of tags, this one-file-per-ref format both wastes storage and hurts performance.</p>
<p>This command is used to solve the storage and performance problem by storing the refs in a single file, <b>$GIT_DIR/packed-refs</b>. When a ref is missing from the traditional <b>$GIT_DIR/refs</b> directory hierarchy, it is looked up in this file and used if found.</p>
<p>Subsequent updates to branches always create new files under <b>$GIT_DIR/refs</b> directory hierarchy.</p>
<p>A recommended practice to deal with a repository with too many refs is to pack its refs with <b>--all</b> once, and occasionally run <b>git</b> <b>pack-refs</b>. Tags are by definition stationary and are not expected to change. Branch heads will be packed with the initial <b>pack-refs</b> <b>--all</b>, but only the currently active branch heads will become unpacked, and the next <b>pack-refs</b> (without <b>--all</b>) will leave them unpacked.</p> <h2>OPTIONS</h2>
<p>--all</p>
<p>The command by default packs all tags and refs that are already packed, and leaves other refs alone. This is because branches are expected to be actively developed and packing their tips does not help performance. This option causes all refs to be packed as well, with the exception of hidden refs, broken refs, and symbolic refs. Useful for a repository with many branches of historical interests.</p>
<p>--no-prune</p>
<p>The command usually removes loose refs under <b>$GIT_DIR/refs</b> hierarchy after packing them. This option tells it not to.</p>
<p>--auto</p>
<p>Pack refs as needed depending on the current state of the ref database. The behavior depends on the ref format used by the repository and may change in the future.</p>
<p>•&quot;files&quot;: Loose references are packed into the <b>packed-refs</b> file based on the ratio of loose references to the size of the <b>packed-refs</b> file. The bigger the <b>packed-refs</b> file, the more loose references need to exist before we repack.</p>

<p>•&quot;reftable&quot;: Tables are compacted such that they form a geometric sequence. For two tables N and N+1, where N+1 is newer, this maintains the property that N is at least twice as big as N+1. Only tables that violate this property are compacted.</p> <p>--include &lt;pattern&gt;</p>
<p>Pack refs based on a <b>glob</b>(<b>7</b>) pattern. Repetitions of this option accumulate inclusion patterns. If a ref is both included in <b>--include</b> and <b>--exclude</b>, <b>--exclude</b> takes precedence. Using <b>--include</b> will preclude all tags from being included by default. Symbolic refs and broken refs will never be packed. When used with <b>--all</b>, it will be a noop. Use <b>--no-include</b> to clear and reset the list of patterns.</p>
<p>--exclude &lt;pattern&gt;</p>
<p>Do not pack refs matching the given <b>glob</b>(<b>7</b>) pattern. Repetitions of this option accumulate exclusion patterns. Use <b>--no-exclude</b> to clear and reset the list of patterns. If a ref is already packed, including it with <b>--exclude</b> will not unpack it.</p><p>When used with <b>--all</b>, pack only loose refs which do not match any of the provided <b>--exclude</b> patterns.</p>
<p>When used with <b>--include</b>, refs provided to <b>--include</b>, minus refs that are provided to <b>--exclude</b> will be packed.</p> <h2>BUGS</h2>
<p>Older documentation written before the packed-refs mechanism was introduced may still say things like &quot;.git/refs/heads/&lt;branch&gt; file exists&quot; when it means &quot;branch &lt;branch&gt; exists&quot;.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
