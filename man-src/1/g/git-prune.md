---

title: "git-prune(1)"
name: "git-prune"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-prune/"
description: "git-prune – Prune all unreachable objects from the object database"
---

<p>git-prune – Prune all unreachable objects from the object database</p> <h2>SYNOPSIS</h2>
<pre><code>git prune [-n] [-v] [--progress] [--expire &lt;time&gt;] [--] [&lt;head&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b></p><p>In most cases, users should run <i>git gc</i>, which calls <i>git prune</i>. See the section &quot;NOTES&quot;, below.</p>
 <p>This runs <i>git fsck --unreachable</i> using all the refs available in <b>refs/</b>, optionally with an additional set of objects specified on the command line, and prunes all unpacked objects unreachable from any of these head objects from the object database. In addition, it prunes the unpacked objects that are also found in packs by running <i>git prune-packed</i>. It also removes entries from .git/shallow that are not reachable by any ref.</p>
<p>Note that unreachable, packed objects will remain. If this is not desired, see <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1).</p> <h2>OPTIONS</h2>
<p>-n, --dry-run</p>
<p>Do not remove anything; just report what it would remove.</p>
<p>-v, --verbose</p>
<p>Report all removed objects.</p>
<p>--progress</p>
<p>Show progress.</p>
<p>--expire &lt;time&gt;</p>
<p>Only expire loose objects older than &lt;time&gt;.</p>
<p>--</p>
<p>Do not interpret any more arguments as options.</p>
<p>&lt;head&gt;...</p>
<p>In addition to objects reachable from any of our references, keep objects reachable from listed &lt;head&gt;s.</p> <h2>EXAMPLES</h2>
<p>To prune objects not used by your repository or another that borrows from your repository via its <b>.git/objects/info/alternates</b>:</p>
 <pre>$ git prune $(cd ../another &amp;&amp; git rev-parse --all)</pre>  <h2>NOTES</h2>
<p>In most cases, users will not need to call <i>git prune</i> directly, but should instead call <i>git gc</i>, which handles pruning along with many other housekeeping tasks.</p>
<p>For a description of which objects are considered for pruning, see <i>git fsck</i>'s --unreachable option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1), <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1), <b><a href="/docs/linux/man/1-git-reflog/">git-reflog</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
