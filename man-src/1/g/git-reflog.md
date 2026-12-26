---

title: "git-reflog(1)"
name: "git-reflog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-reflog/"
description: "git-reflog – Manage reflog information"
---

<p>git-reflog – Manage reflog information</p> <h2>SYNOPSIS</h2>
<pre><code>git reflog [show] [&lt;log-options&gt;] [&lt;ref&gt;]
git reflog list
git reflog exists &lt;ref&gt;
git reflog write &lt;ref&gt; &lt;old-oid&gt; &lt;new-oid&gt; &lt;message&gt;
git reflog delete [--rewrite] [--updateref]
        [--dry-run | -n] [--verbose] &lt;ref&gt;@{&lt;specifier&gt;}...
git reflog drop [--all [--single-worktree] | &lt;refs&gt;...]
git reflog expire [--expire=&lt;time&gt;] [--expire-unreachable=&lt;time&gt;]
        [--rewrite] [--updateref] [--stale-fix]
        [--dry-run | -n] [--verbose] [--all [--single-worktree] | &lt;refs&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command manages the information recorded in the reflogs.</p>
<p>Reference logs, or &quot;reflogs&quot;, record when the tips of branches and other references were updated in the local repository. Reflogs are useful in various Git commands, to specify the old value of a reference. For example, <b>HEAD@</b>{2} means &quot;where HEAD used to be two moves ago&quot;, <b>master@</b>{one.week.ago} means &quot;where master used to point to one week ago in this local repository&quot;, and so on. See <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7) for more details.</p>
<p>The command takes various subcommands, and different options depending on the subcommand:</p>
<p>The &quot;show&quot; subcommand (which is also the default, in the absence of any subcommands) shows the log of the reference provided in the command-line (or <b>HEAD</b>, by default). The reflog covers all recent actions, and in addition the <b>HEAD</b> reflog records branch switching. <b>git</b> <b>reflog</b> <b>show</b> is an alias for <b>git</b> <b>log</b> <b>-g</b> <b>--abbrev-commit</b> <b>--pretty=oneline</b>; see <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for more information.</p>
<p>The &quot;list&quot; subcommand lists all refs which have a corresponding reflog.</p>
<p>The &quot;exists&quot; subcommand checks whether a ref has a reflog. It exits with zero status if the reflog exists, and non-zero status if it does not.</p>
<p>The &quot;write&quot; subcommand writes a single entry to the reflog of a given reference. This new entry is appended to the reflog and will thus become the most recent entry. The reference name must be fully qualified. Both the old and new object IDs must not be abbreviated and must point to existing objects. The reflog message gets normalized.</p>
<p>The &quot;delete&quot; subcommand deletes single entries from the reflog, but not the reflog itself. Its argument must be an <i>exact</i> entry (e.g. &quot;<b>git</b> <b>reflog</b> <b>delete</b> <b>master@</b>{2}&quot;). This subcommand is also typically not used directly by end users.</p>
<p>The &quot;drop&quot; subcommand completely removes the reflog for the specified references. This is in contrast to &quot;expire&quot; and &quot;delete&quot;, both of which can be used to delete reflog entries, but not the reflog itself.</p>
<p>The &quot;expire&quot; subcommand prunes older reflog entries. Entries older than <b>expire</b> time, or entries older than <b>expire-unreachable</b> time and not reachable from the current tip, are removed from the reflog. This is typically not used directly by end users — instead, see <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1).</p> <h2>OPTIONS</h2> <h3>Options for <b>show</b></h3>
<p><b>git</b> <b>reflog</b> <b>show</b> accepts any of the options accepted by <b>git</b> <b>log</b>.</p> <h3>Options for <b>delete</b></h3>
<p><b>git</b> <b>reflog</b> <b>delete</b> accepts options <b>--updateref</b>, <b>--rewrite</b>, <b>-n</b>, <b>--dry-run</b>, and <b>--verbose</b>, with the same meanings as when they are used with <b>expire</b>.</p> <h3>Options for <b>drop</b></h3>
<p><b>--all</b></p>
<p>Drop the reflogs of all references from all worktrees.</p>
<p><b>--single-worktree</b></p>
<p>By default when <b>--all</b> is specified, reflogs from all working trees are dropped. This option limits the processing to reflogs from the current working tree only.</p> <h3>Options for <b>expire</b></h3>
<p><b>--all</b></p>
<p>Process the reflogs of all references.</p>
<p><b>--single-worktree</b></p>
<p>By default when <b>--all</b> is specified, reflogs from all working trees are processed. This option limits the processing to reflogs from the current working tree only.</p>
<p><b>--expire=</b><i>&lt;time&gt;</i></p>
<p>Prune entries older than the specified time. If this option is not specified, the expiration time is taken from the configuration setting <b>gc.reflogExpire</b>, which in turn defaults to 90 days. <b>--expire=all</b> prunes entries regardless of their age; <b>--expire=never</b> turns off pruning of reachable entries (but see <b>--expire-unreachable</b>).</p>
<p><b>--expire-unreachable=</b><i>&lt;time&gt;</i></p>
<p>Prune entries older than <i>&lt;time&gt;</i> that are not reachable from the current tip of the branch. If this option is not specified, the expiration time is taken from the configuration setting <b>gc.reflogExpireUnreachable</b>, which in turn defaults to 30 days. <b>--expire-unreachable=all</b> prunes unreachable entries regardless of their age; <b>--expire-unreachable=never</b> turns off early pruning of unreachable entries (but see <b>--expire</b>).</p>
<p><b>--updateref</b></p>
<p>Update the reference to the value of the top reflog entry (i.e. &lt;ref&gt;@{0}) if the previous top entry was pruned. (This option is ignored for symbolic references.)</p>
<p><b>--rewrite</b></p>
<p>If a reflog entry’s predecessor is pruned, adjust its &quot;old&quot; SHA-1 to be equal to the &quot;new&quot; SHA-1 field of the entry that now precedes it.</p>
<p><b>--stale-fix</b></p>
<p>Prune any reflog entries that point to &quot;broken commits&quot;. A broken commit is a commit that is not reachable from any of the reference tips and that refers, directly or indirectly, to a missing commit, tree, or blob object.</p><p>This computation involves traversing all the reachable objects, i.e. it has the same cost as <i>git prune</i>. It is primarily intended to fix corruption caused by garbage collecting using older versions of Git, which didn’t protect objects referred to by reflogs.</p> <p><b>-n</b>, <b>--dry-run</b></p>
<p>Do not actually prune any entries; just show what would have been pruned.</p>
<p><b>--verbose</b></p>
<p>Print extra information on screen.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
