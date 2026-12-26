---

title: "git-pack-redundant(1)"
name: "git-pack-redundant"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pack-redundant/"
description: "git-pack-redundant – Find redundant pack files"
---

<p>git-pack-redundant – Find redundant pack files</p> <h2>SYNOPSIS</h2>
<pre><code>git pack-redundant [--verbose] [--alt-odb] (--all | &lt;pack-filename&gt;...)</code></pre><h2>WARNING</h2>
<p><b>git</b> <b>pack-redundant</b> has been deprecated and is scheduled for removal in a future version of Git. Because it can only remove entire duplicate packs and not individual duplicate objects, it is generally not a useful tool for reducing repository size. You are better off using <b>git</b> <b>gc</b> to do so, which will put objects into a new pack, removing duplicates.</p>
<p>Running <b>pack-redundant</b> without the <b>--i-still-use-this</b> flag will fail in this release. If you believe you have a use case for which <b>pack-redundant</b> is better suited and oppose this removal, please contact the Git mailing list at <b>git@vger.kernel.org</b>[1]. More information about the list is available at <b>https://git-scm.com/community</b>.</p> <h2>DESCRIPTION</h2>
<p>This program computes which packs in your repository are redundant. The output is suitable for piping to <b>xargs</b> <b>rm</b> if you are in the root of the repository.</p>
<p><i>git pack-redundant</i> accepts a list of objects on standard input. Any objects given will be ignored when checking which packs are required. This makes the following command useful when wanting to remove packs which contain unreachable objects.</p>
<p>git fsck --full --unreachable | cut -d ' ' -f3 | \ git pack-redundant --all | xargs rm</p> <h2>OPTIONS</h2>
<p>--all</p>
<p>Processes all packs. Any filenames on the command line are ignored.</p>
<p>--alt-odb</p>
<p>Don’t require objects present in packs from alternate object database (odb) directories to be present in local packs.</p>
<p>--verbose</p>
<p>Outputs some statistics to stderr. Has a small performance penalty.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1) <b><a href="/docs/linux/man/1-git-prune-packed/">git-prune-packed</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>git@vger.kernel.org</dd>
</dl>
<p>mailto:git@vger.kernel.org</p>
