---

title: "git-remote(1)"
name: "git-remote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote/"
description: "git-remote – Manage set of tracked repositories"
---

<p>git-remote – Manage set of tracked repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git remote [-v | --verbose]
git remote add [-t &lt;branch&gt;] [-m &lt;master&gt;] [-f] [--[no-]tags] [--mirror=(fetch|push)] &lt;name&gt; &lt;URL&gt;
git remote rename [--[no-]progress] &lt;old&gt; &lt;new&gt;
git remote remove &lt;name&gt;
git remote set-head &lt;name&gt; (-a | --auto | -d | --delete | &lt;branch&gt;)
git remote set-branches [--add] &lt;name&gt; &lt;branch&gt;...
git remote get-url [--push] [--all] &lt;name&gt;
git remote set-url [--push] &lt;name&gt; &lt;newurl&gt; [&lt;oldurl&gt;]
git remote set-url --add [--push] &lt;name&gt; &lt;newurl&gt;
git remote set-url --delete [--push] &lt;name&gt; &lt;URL&gt;
git remote [-v | --verbose] show [-n] &lt;name&gt;...
git remote prune [-n | --dry-run] &lt;name&gt;...
git remote [-v | --verbose] update [-p | --prune] [(&lt;group&gt; | &lt;remote&gt;)...]</code></pre><h2>DESCRIPTION</h2>
<p>Manage the set of repositories (&quot;remotes&quot;) whose branches you track.</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be a little more verbose and show remote url after name. For promisor remotes, also show which filters (<b>blob:none</b> etc.) are configured. NOTE: This must be placed between <b>remote</b> and subcommand.</p> <h2>COMMANDS</h2>
<p>With no arguments, show a list of existing remotes. Several subcommands are available to perform operations on the remotes.</p>
<p><b>add</b></p>
<p>Add a remote named <i>&lt;name&gt;</i> for the repository at <i>&lt;URL&gt;</i>. The command <b>git</b> <b>fetch</b> <i>&lt;name&gt;</i> can then be used to create and update remote-tracking branches <i>&lt;name&gt;</i><b>/</b><i>&lt;branch&gt;</i>.</p><p>With <b>-f</b> option, <b>git</b> <b>fetch</b> <i>&lt;name&gt;</i> is run immediately after the remote information is set up.</p>
<p>With <b>--tags</b> option, <b>git</b> <b>fetch</b> <i>&lt;name&gt;</i> imports every tag from the remote repository.</p>
<p>With <b>--no-tags</b> option, <b>git</b> <b>fetch</b> <i>&lt;name&gt;</i> does not import tags from the remote repository.</p>
<p>By default, only tags on fetched branches are imported (see <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1)).</p>
<p>With <b>-t</b> <i>&lt;branch&gt;</i> option, instead of the default glob refspec for the remote to track all branches under the <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/</b> namespace, a refspec to track only <i>&lt;branch&gt;</i> is created. You can give more than one <b>-t</b> <i>&lt;branch&gt;</i> to track multiple branches without grabbing all branches.</p>
<p>With <b>-m</b> <i>&lt;master&gt;</i> option, a symbolic-ref <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/HEAD</b> is set up to point at remote’s <i>&lt;master&gt;</i> branch. See also the set-head command.</p>
<p>When a fetch mirror is created with <b>--mirror=fetch</b>, the refs will not be stored in the <b>refs/remotes/</b> namespace, but rather everything in <b>refs/</b> on the remote will be directly mirrored into <b>refs/</b> in the local repository. This option only makes sense in bare repositories, because a fetch would overwrite any local commits.</p>
<p>When a push mirror is created with <b>--mirror=push</b>, then <b>git</b> <b>push</b> will always behave as if <b>--mirror</b> was passed.</p> <p><b>rename</b></p>
<p>Rename the remote named <i>&lt;old&gt;</i> to <i>&lt;new&gt;</i>. All remote-tracking branches and configuration settings for the remote are updated.</p><p>In case <i>&lt;old&gt;</i> and <i>&lt;new&gt;</i> are the same, and <i>&lt;old&gt;</i> is a file under <b>$GIT_DIR/remotes</b> or <b>$GIT_DIR/branches</b>, the remote is converted to the configuration file format.</p> <p><b>remove</b>, <b>rm</b></p>
<p>Remove the remote named <i>&lt;name&gt;</i>. All remote-tracking branches and configuration settings for the remote are removed.</p>
<p><b>set-head</b></p>
<p>Set or delete the default branch (i.e. the target of the symbolic-ref <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/HEAD</b>) for the named remote. Having a default branch for a remote is not required, but allows the name of the remote to be specified in lieu of a specific branch. For example, if the default branch for <b>origin</b> is set to <b>master</b>, then <b>origin</b> may be specified wherever you would normally specify <b>origin/master</b>.</p><p>With <b>-d</b> or <b>--delete</b>, the symbolic ref <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/HEAD</b> is deleted.</p>
<p>With <b>-a</b> or <b>--auto</b>, the remote is queried to determine its <b>HEAD</b>, then the symbolic-ref <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/HEAD</b> is set to the same branch. e.g., if the remote <b>HEAD</b> is pointed at <b>next</b>, <b>git</b> <b>remote</b> <b>set-head</b> <b>origin</b> <b>-a</b> will set the symbolic-ref <b>refs/remotes/origin/HEAD</b> to <b>refs/remotes/origin/next</b>. This will only work if <b>refs/remotes/origin/next</b> already exists; if not it must be fetched first.</p>
<p>Use <i>&lt;branch&gt;</i> to set the symbolic-ref <b>refs/remotes/</b><i>&lt;name&gt;</i><b>/HEAD</b> explicitly. e.g., <b>git</b> <b>remote</b> <b>set-head</b> <b>origin</b> <b>master</b> will set the symbolic-ref <b>refs/remotes/origin/HEAD</b> to <b>refs/remotes/origin/master</b>. This will only work if <b>refs/remotes/origin/master</b> already exists; if not it must be fetched first.</p> <p><b>set-branches</b></p>
<p>Change the list of branches tracked by the named remote. This can be used to track a subset of the available remote branches after the initial setup for a remote.</p><p>The named branches will be interpreted as if specified with the <b>-t</b> option on the <b>git</b> <b>remote</b> <b>add</b> command line.</p>
<p>With <b>--add</b>, instead of replacing the list of currently tracked branches, adds to that list.</p> <p><b>get-url</b></p>
<p>Retrieves the URLs for a remote. Configurations for <b>insteadOf</b> and <b>pushInsteadOf</b> are expanded here. By default, only the first URL is listed.</p><p>With <b>--push</b>, push URLs are queried rather than fetch URLs.</p>
<p>With <b>--all</b>, all URLs for the remote will be listed.</p> <p><b>set-url</b></p>
<p>Change URLs for the remote. Sets first URL for remote <i>&lt;name&gt;</i> that matches regex <i>&lt;oldurl&gt;</i> (first URL if no <i>&lt;oldurl&gt;</i> is given) to <i>&lt;newurl&gt;</i>. If <i>&lt;oldurl&gt;</i> doesn’t match any URL, an error occurs and nothing is changed.</p><p>With <b>--push</b>, push URLs are manipulated instead of fetch URLs.</p>
<p>With <b>--add</b>, instead of changing existing URLs, new URL is added.</p>
<p>With <b>--delete</b>, instead of changing existing URLs, all URLs matching regex <i>&lt;URL&gt;</i> are deleted for remote <i>&lt;name&gt;</i>. Trying to delete all non-push URLs is an error.</p>
<p>Note that the push URL and the fetch URL, even though they can be set differently, must still refer to the same place. What you pushed to the push URL should be what you would see if you immediately fetched from the fetch URL. If you are trying to fetch from one place (e.g. your upstream) and push to another (e.g. your publishing repository), use two separate remotes.</p> <p><b>show</b></p>
<p>Give some information about the remote <i>&lt;name&gt;</i>.</p><p>With <b>-n</b> option, the remote heads are not queried first with <b>git</b> <b>ls-remote</b> <i>&lt;name&gt;</i>; cached information is used instead.</p> <p><b>prune</b></p>
<p>Delete stale references associated with <i>&lt;name&gt;</i>. By default, stale remote-tracking branches under <i>&lt;name&gt;</i> are deleted, but depending on global configuration and the configuration of the remote we might even prune local tags that haven’t been pushed there. Equivalent to <b>git</b> <b>fetch</b> <b>--prune</b> <i>&lt;name&gt;</i>, except that no new references will be fetched.</p><p>See the PRUNING section of <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for what it’ll prune depending on various configuration.</p>
<p>With <b>--dry-run</b> option, report what branches would be pruned, but do not actually prune them.</p> <p><b>update</b></p>
<p>Fetch updates for remotes or remote groups in the repository as defined by <b>remotes.</b><i>&lt;group&gt;</i>. If neither group nor remote is specified on the command line, the configuration parameter <b>remotes.default</b> will be used; if <b>remotes.default</b> is not defined, all remotes which do not have the configuration parameter <b>remote.</b><i>&lt;name&gt;</i><b>.skipDefaultUpdate</b> set to <b>true</b> will be updated. (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p><p>With <b>--prune</b> option, run pruning against all the remotes that are updated.</p> <h2>DISCUSSION</h2>
<p>The remote configuration is achieved using the <b>remote.origin.url</b> and <b>remote.origin.fetch</b> configuration variables. (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <h2>EXIT STATUS</h2>
<p>On success, the exit status is <b>0</b>.</p>
<p>When subcommands such as <b>add</b>, <b>rename</b>, and <b>remove</b> can’t find the remote in question, the exit status is <b>2</b>. When the remote already exists, the exit status is <b>3</b>.</p>
<p>On any other error, the exit status may be any other non-zero value.</p> <h2>EXAMPLES</h2>
<p>•Add a new remote, fetch, and check out a branch from it</p> <pre>$ git remote
origin
$ git branch -r
  origin/HEAD -&gt; origin/master
  origin/master
$ git remote add staging git://git.kernel.org/.../gregkh/staging.git
$ git remote
origin
staging
$ git fetch staging
...
From git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging
 * [new branch]      master     -&gt; staging/master
 * [new branch]      staging-linus -&gt; staging/staging-linus
 * [new branch]      staging-next -&gt; staging/staging-next
$ git branch -r
  origin/HEAD -&gt; origin/master
  origin/master
  staging/master
  staging/staging-linus
  staging/staging-next
$ git switch -c staging staging/master
...</pre>  
<p>•Imitate <b>git</b> <b>clone</b> but track only selected branches</p> <pre>$ mkdir project.git
$ cd project.git
$ git init
$ git remote add -f -t master -m master origin git://example.com/git.git/
$ git merge origin</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) <b><a href="/docs/linux/man/1-git-branch/">git-branch</a></b>(1) <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
