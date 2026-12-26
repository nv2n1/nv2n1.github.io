---

title: "git-show-branch(1)"
name: "git-show-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-show-branch/"
description: "git-show-branch – Show branches and their commits"
---

<p>git-show-branch – Show branches and their commits</p> <h2>SYNOPSIS</h2>
<pre><code>git show-branch [-a | --all] [-r | --remotes] [--topo-order | --date-order]
                [--current] [--color[=&lt;when&gt;] | --no-color] [--sparse]
                [--more=&lt;n&gt; | --list | --independent | --merge-base]
                [--no-name | --sha1-name] [--topics]
                [(&lt;rev&gt; | &lt;glob&gt;)...]
git show-branch (-g | --reflog)[=&lt;n&gt;[,&lt;base&gt;]] [--list] [&lt;ref&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Shows the commit ancestry graph starting from the commits named with &lt;rev&gt;s or &lt;glob&gt;s (or all refs under refs/heads and/or refs/tags) semi-visually.</p>
<p>It cannot show more than 26 branches and commits at a time.</p>
<p>It uses <b>showbranch.default</b> multi-valued configuration items if no &lt;rev&gt; or &lt;glob&gt; is given on the command line.</p> <h2>OPTIONS</h2>
<p>&lt;rev&gt;</p>
<p>Arbitrary extended SHA-1 expression (see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)) that typically names a branch head or a tag.</p>
<p>&lt;glob&gt;</p>
<p>A glob pattern that matches branch or tag names under refs/. For example, if you have many topic branches under refs/heads/topic, giving <b>topic/*</b> would show all of them.</p>
<p>-r, --remotes</p>
<p>Show the remote-tracking branches.</p>
<p>-a, --all</p>
<p>Show both remote-tracking branches and local branches.</p>
<p>--current</p>
<p>With this option, the command includes the current branch in the list of revs to be shown when it is not given on the command line.</p>
<p>--topo-order</p>
<p>By default, the branches and their commits are shown in reverse chronological order. This option makes them appear in topological order (i.e., descendant commits are shown before their parents).</p>
<p>--date-order</p>
<p>This option is similar to <b>--topo-order</b> in the sense that no parent comes before all of its children, but otherwise commits are ordered according to their commit date.</p>
<p>--sparse</p>
<p>By default, the output omits merges that are reachable from only one tip being shown. This option makes them visible.</p>
<p>--more=&lt;n&gt;</p>
<p>Usually the command stops output upon showing the commit that is the common ancestor of all the branches. This flag tells the command to go &lt;n&gt; more common commits beyond that. When &lt;n&gt; is negative, display only the &lt;ref&gt;s given, without showing the commit ancestry tree.</p>
<p>--list</p>
<p>Synonym to <b>--more=-1</b></p>
<p>--merge-base</p>
<p>Instead of showing the commit list, determine possible merge bases for the specified commits. All merge bases will be contained in all specified commits. This is different from how <b><a href="/docs/linux/man/1-git-merge-base/">git-merge-base</a></b>(1) handles the case of three or more commits.</p>
<p>--independent</p>
<p>Among the &lt;ref&gt;s given, display only the ones that cannot be reached from any other &lt;ref&gt;.</p>
<p>--no-name</p>
<p>Do not show naming strings for each commit.</p>
<p>--sha1-name</p>
<p>Instead of naming the commits using the path to reach them from heads (e.g. &quot;master~2&quot; to mean the grandparent of &quot;master&quot;), name them with the unique prefix of their object names.</p>
<p>--topics</p>
<p>Shows only commits that are NOT on the first branch given. This helps track topic branches by hiding any commit that is already in the main line of development. When given &quot;git show-branch --topics master topic1 topic2&quot;, this will show the revisions given by &quot;git rev-list ^master topic1 topic2&quot;</p>
<p>-g, --reflog[=&lt;n&gt;[,&lt;base&gt;]] [&lt;ref&gt;]</p>
<p>Shows &lt;n&gt; most recent ref-log entries for the given ref. If &lt;base&gt; is given, &lt;n&gt; entries going back from that entry. &lt;base&gt; can be specified as count or date. When no explicit &lt;ref&gt; parameter is given, it defaults to the current branch (or <b>HEAD</b> if it is detached).</p>
<p>--color[=&lt;when&gt;]</p>
<p>Color the status sign (one of these: <b>*</b> ! <b>+</b> <b>-</b>) of each commit corresponding to the branch it’s in. The value must be always (the default), never, or auto.</p>
<p>--no-color</p>
<p>Turn off colored output, even when the configuration file gives the default to color output. Same as <b>--color=never</b>.</p>
<p>Note that --more, --list, --independent, and --merge-base options are mutually exclusive.</p> <h2>OUTPUT</h2>
<p>Given N &lt;ref&gt;s, the first N lines are the one-line description from their commit message. The branch head that is pointed at by $GIT_DIR/HEAD is prefixed with an asterisk <b>*</b> character while other heads are prefixed with a ! character.</p>
<p>Following these N lines, a one-line log for each commit is displayed, indented N places. If a commit is on the I-th branch, the I-th indentation character shows a <b>+</b> sign; otherwise it shows a space. Merge commits are denoted by a <b>-</b> sign. Each commit shows a short name that can be used as an extended SHA-1 to name that commit.</p>
<p>The following example shows three branches, &quot;master&quot;, &quot;fixes&quot;, and &quot;mhf&quot;:</p>
 <pre>$ git show-branch master fixes mhf
* [master] Add 'git show-branch'.
 ! [fixes] Introduce &quot;reset type&quot; flag to &quot;git reset&quot;
  ! [mhf] Allow &quot;+remote:local&quot; refspec to cause --force when fetching.
---
  + [mhf] Allow &quot;+remote:local&quot; refspec to cause --force when fetching.
  + [mhf~1] Use git-octopus when pulling more than one head.
 +  [fixes] Introduce &quot;reset type&quot; flag to &quot;git reset&quot;
  + [mhf~2] &quot;git fetch --force&quot;.
  + [mhf~3] Use .git/remote/origin, not .git/branches/origin.
  + [mhf~4] Make &quot;git pull&quot; and &quot;git fetch&quot; default to origin
  + [mhf~5] Infamous 'octopus merge'
  + [mhf~6] Retire git-parse-remote.
  + [mhf~7] Multi-head fetch.
  + [mhf~8] Start adding the $GIT_DIR/remotes/ support.
*++ [master] Add 'git show-branch'.</pre> 
<p>These three branches all forked from a common commit, [master], whose commit message is &quot;Add 'git show-branch'&quot;. The &quot;fixes&quot; branch adds one commit &quot;Introduce &quot;reset type&quot; flag to &quot;git reset&quot;&quot;. The &quot;mhf&quot; branch adds many other commits. The current branch is &quot;master&quot;.</p> <h2>EXAMPLES</h2>
<p>If you keep your primary branches immediately under <b>refs/heads</b>, and topic branches in subdirectories of it, having the following in the configuration file may help:</p>
 <pre>[showbranch]
        default = --topo-order
        default = heads/*</pre> 
<p>With this, <b>git</b> <b>show-branch</b> without extra parameters would show only the primary branches. In addition, if you happen to be on your topic branch, it is shown as well.</p>
 <pre>$ git show-branch --reflog=&quot;10,1 hour ago&quot; --list master</pre> 
<p>shows 10 reflog entries going back from the tip as of 1 hour ago. Without <b>--list</b>, the output also shows how these tips are topologically related to each other.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>showBranch.default</p>
<p>The default set of branches for <b><a href="/docs/linux/man/1-git-show-branch/">git-show-branch</a></b>(1). See <b><a href="/docs/linux/man/1-git-show-branch/">git-show-branch</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
