---

title: "git-submodule(1)"
name: "git-submodule"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-submodule/"
description: "git-submodule – Initialize, update or inspect submodules"
---

<p>git-submodule – Initialize, update or inspect submodules</p> <h2>SYNOPSIS</h2>
<pre><code>git submodule [--quiet] [--cached]
git submodule [--quiet] add [&lt;options&gt;] [--] &lt;repository&gt; [&lt;path&gt;]
git submodule [--quiet] status [--cached] [--recursive] [--] [&lt;path&gt;...]
git submodule [--quiet] init [--] [&lt;path&gt;...]
git submodule [--quiet] deinit [-f|--force] (--all|[--] &lt;path&gt;...)
git submodule [--quiet] update [&lt;options&gt;] [--] [&lt;path&gt;...]
git submodule [--quiet] set-branch [&lt;options&gt;] [--] &lt;path&gt;
git submodule [--quiet] set-url [--] &lt;path&gt; &lt;newurl&gt;
git submodule [--quiet] summary [&lt;options&gt;] [--] [&lt;path&gt;...]
git submodule [--quiet] foreach [--recursive] &lt;command&gt;
git submodule [--quiet] sync [--recursive] [--] [&lt;path&gt;...]
git submodule [--quiet] absorbgitdirs [--] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Inspects, updates and manages submodules.</p>
<p>For more information about submodules, see <b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7).</p> <h2>COMMANDS</h2>
<p>With no arguments, shows the status of existing submodules. Several subcommands are available to perform operations on the submodules.</p>
<p><b>add</b> [<b>-b</b> <i>&lt;branch&gt;</i>] [<b>-f</b> | <b>--force</b>] [<b>--name</b> <i>&lt;name&gt;</i>] [<b>--reference</b> <i>&lt;repository&gt;</i>] [<b>--ref-format</b> <i>&lt;format&gt;</i>] [<b>--depth</b> <i>&lt;depth&gt;</i>] [<b>--</b>] <i>&lt;repository&gt;</i> [<i>&lt;path&gt;</i>]</p>
<p>Add the given repository as a submodule at the given path to the changeset to be committed next to the current project: the current project is termed the &quot;superproject&quot;.</p><p><i>&lt;repository&gt;</i> is the URL of the new submodule’s <b>origin</b> repository. This may be either an absolute URL, or (if it begins with <b>./</b> or <b>..</b><b>/</b>), the location relative to the superproject’s default remote repository (Please note that to specify a repository <b>foo.git</b> which is located right next to a superproject <b>bar.git</b>, you’ll have to use <b>..</b><b>/foo.git</b> instead of <b>./foo.git</b> - as one might expect when following the rules for relative URLs - because the evaluation of relative URLs in Git is identical to that of relative directories).</p>
<p>The default remote is the remote of the remote-tracking branch of the current branch. If no such remote-tracking branch exists or the <b>HEAD</b> is detached, <b>origin</b> is assumed to be the default remote. If the superproject doesn’t have a default remote configured the superproject is its own authoritative upstream and the current working directory is used instead.</p>
<p>The optional argument <i>&lt;path&gt;</i> is the relative location for the cloned submodule to exist in the superproject. If <i>&lt;path&gt;</i> is not given, the canonical part of the source repository is used (<b>repo</b> for <b>/path/to/repo.git</b> and <b>foo</b> for <b>host.xz:foo/.git</b>). If <i>&lt;path&gt;</i> exists and is already a valid Git repository, then it is staged for commit without cloning. The <i>&lt;path&gt;</i> is also used as the submodule’s logical name in its configuration entries unless <b>--name</b> <i>&lt;name&gt;</i> is used to specify a logical name.</p>
<p>The given URL is recorded into <b>.gitmodules</b> for use by subsequent users cloning the superproject. If the URL is given relative to the superproject’s repository, the presumption is the superproject and submodule repositories will be kept together in the same relative location, and only the superproject’s URL needs to be provided. git-submodule will correctly locate the submodule using the relative URL in <b>.gitmodules</b>.</p>
<p>If <b>--ref-format</b> <i>&lt;format&gt;</i> is specified, the ref storage format of newly cloned submodules will be set accordingly.</p> <p><b>status</b> [<b>--cached</b>] [<b>--recursive</b>] [<b>--</b>] [<i>&lt;path&gt;</i>...]</p>
<p>Show the status of the submodules. This will print the SHA-1 of the currently checked out commit for each submodule, along with the submodule path and the output of <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1) for the SHA-1. Each SHA-1 will possibly be prefixed with <b>-</b> if the submodule is not initialized, <b>+</b> if the currently checked out submodule commit does not match the SHA-1 found in the index of the containing repository and <b>U</b> if the submodule has merge conflicts.</p><p>If <b>--cached</b> is specified, this command will instead print the SHA-1 recorded in the superproject for each submodule.</p>
<p>If <b>--recursive</b> is specified, this command will recurse into nested submodules, and show their status as well.</p>
<p>If you are only interested in changes of the currently initialized submodules with respect to the commit recorded in the index or the <b>HEAD</b>, <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) and <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) will provide that information too (and can also report changes to a submodule’s work tree).</p> <p><b>init</b> [<b>--</b>] [<i>&lt;path&gt;</i>...]</p>
<p>Initialize the submodules recorded in the index (which were added and committed elsewhere) by setting <b>submodule.$name.url</b> in <b>.git/config</b>, using the same setting from <b>.gitmodules</b> as a template. If the URL is relative, it will be resolved using the default remote. If there is no default remote, the current repository will be assumed to be upstream.</p><p>Optional <i>&lt;path&gt;</i> arguments limit which submodules will be initialized. If no path is specified and submodule.active has been configured, submodules configured to be active will be initialized, otherwise all submodules are initialized.</p>
<p>It will also copy the value of <b>submodule.$name.update</b>, if present in the <b>.gitmodules</b> file, to <b>.git/config</b>, but (1) this command does not alter existing information in <b>.git/config</b>, and (2) <b>submodule.$name.update</b> that is set to a custom command is <b>not</b> copied for security reasons.</p>
<p>You can then customize the submodule clone URLs in <b>.git/config</b> for your local setup and proceed to <b>git</b> <b>submodule</b> <b>update</b>; you can also just use <b>git</b> <b>submodule</b> <b>update</b> <b>--init</b> without the explicit <b>init</b> step if you do not intend to customize any submodule locations.</p>
<p>See the add subcommand for the definition of default remote.</p> <p><b>deinit</b> [<b>-f</b> | <b>--force</b>] (<b>--all</b>|[<b>--</b>] <i>&lt;path&gt;</i><b>...</b>)</p>
<p>Unregister the given submodules, i.e. remove the whole <b>submodule.$name</b> section from .git/config together with their work tree. Further calls to <b>git</b> <b>submodule</b> <b>update</b>, <b>git</b> <b>submodule</b> <b>foreach</b> and <b>git</b> <b>submodule</b> <b>sync</b> will skip any unregistered submodules until they are initialized again, so use this command if you don’t want to have a local checkout of the submodule in your working tree anymore.</p><p>When the command is run without pathspec, it errors out, instead of deinit-ing everything, to prevent mistakes.</p>
<p>If <b>--force</b> is specified, the submodule’s working tree will be removed even if it contains local modifications.</p>
<p>If you really want to remove a submodule from the repository and commit that use <b><a href="/docs/linux/man/1-git-rm/">git-rm</a></b>(1) instead. See <b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7) for removal options.</p> <p><b>update</b> [<b>--init</b>] [<b>--remote</b>] [<b>-N</b> | <b>--no-fetch</b>] [<b>--</b>[<b>no-</b>]<b>recommend-shallow</b>] [<b>-f</b> | <b>--force</b>] [<b>--checkout</b> | <b>--rebase</b> | <b>--merge</b>] [<b>--reference=</b><i>&lt;repository&gt;</i>] [<b>--ref-format=</b><i>&lt;format&gt;</i>] [<b>--depth=</b><i>&lt;depth&gt;</i>] [<b>--recursive</b>] [<b>--jobs</b> <i>&lt;n&gt;</i>] [<b>--</b>[<b>no-</b>]<b>single-branch</b>] [<b>--filter=</b><i>&lt;filter-spec&gt;</i>] [<b>--</b>] [<i>&lt;path&gt;</i>...]</p>
<p>Update the registered submodules to match what the superproject expects by cloning missing submodules, fetching missing commits in submodules and updating the working tree of the submodules. The &quot;updating&quot; can be done in several ways depending on command line options and the value of <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> configuration variable. The command line option takes precedence over the configuration variable. If neither is given, a <b>checkout</b> is performed. (note: what is in <b>.gitmodules</b> file is irrelevant at this point; see <b>git</b> <b>submodule</b> <b>init</b> above for how <b>.gitmodules</b> is used). The <b>update</b> procedures supported both from the command line as well as through the <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> configuration are:</p><p><b>checkout</b></p>
<p>the commit recorded in the superproject will be checked out in the submodule on a detached <b>HEAD</b>.</p><p>If <b>--force</b> is specified, the submodule will be checked out (using <b>git</b> <b>checkout</b> <b>--force</b>), even if the commit specified in the index of the containing repository already matches the commit checked out in the submodule.</p> <p><b>rebase</b></p>
<p>the current branch of the submodule will be rebased onto the commit recorded in the superproject.</p>
<p><b>merge</b></p>
<p>the commit recorded in the superproject will be merged into the current branch in the submodule.</p>
<p>The following update procedures have additional limitations:</p>
<p>!<i>&lt;custom-command&gt;</i></p>
<p>mechanism for running arbitrary commands with the commit ID as an argument. Specifically, if the <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> configuration variable is set to !<i>&lt;custom-command&gt;</i>, the object name of the commit recorded in the superproject for the submodule is appended to the <i>&lt;custom-command&gt;</i> string and executed. Note that this mechanism is not supported in the <b>.gitmodules</b> file or on the command line.</p>
<p><b>none</b></p>
<p>the submodule is not updated. This update procedure is not allowed on the command line.</p>
<p>If the submodule is not yet initialized, and you just want to use the setting as stored in <b>.gitmodules</b>, you can automatically initialize the submodule with the <b>--init</b> option.</p>
<p>If <b>--recursive</b> is specified, this command will recurse into the registered submodules, and update any nested submodules within.</p>
<p>If <b>--ref-format</b> <i>&lt;format&gt;</i> is specified, the ref storage format of newly cloned submodules will be set accordingly.</p>
<p>If <b>--filter</b> <i>&lt;filter-spec&gt;</i> is specified, the given partial clone filter will be applied to the submodule. See <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) for details on filter specifications.</p> <p><b>set-branch</b> (<b>-b</b>|<b>--branch</b>) <i>&lt;branch&gt;</i> [<b>--</b>] <i>&lt;path&gt;</i>, <b>set-branch</b> (<b>-d</b>|<b>--default</b>) [<b>--</b>] <i>&lt;path&gt;</i></p>
<p>Set the default remote tracking branch for the submodule. The <b>--branch</b> option allows the remote branch to be specified. The <b>--default</b> option removes the <b>submodule.</b><i>&lt;name&gt;</i><b>.branch</b> configuration key, which causes the tracking branch to default to the remote <b>HEAD</b>.</p>
<p><b>set-url</b> [<b>--</b>] <i>&lt;path&gt;</i> <i>&lt;newurl&gt;</i></p>
<p>Set the URL of the specified submodule to <i>&lt;newurl&gt;</i>. Then, it will automatically synchronize the submodule’s new remote URL configuration.</p>
<p><b>summary</b> [<b>--cached</b> | <b>--files</b>] [(<b>-n</b>|<b>--summary-limit</b>) <i>&lt;n&gt;</i>] [<b>commit</b>] [<b>--</b>] [<i>&lt;path&gt;</i>...]</p>
<p>Show commit summary between the given commit (defaults to <b>HEAD</b>) and working tree/index. For a submodule in question, a series of commits in the submodule between the given super project commit and the index or working tree (switched by <b>--cached</b>) are shown. If the option <b>--files</b> is given, show the series of commits in the submodule between the index of the super project and the working tree of the submodule (this option doesn’t allow to use the <b>--cached</b> option or to provide an explicit commit).</p><p>Using the <b>--submodule=log</b> option with <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) will provide that information too.</p> <p><b>foreach</b> [<b>--recursive</b>] <i>&lt;command&gt;</i></p>
<p>Evaluate an arbitrary shell <i>&lt;command&gt;</i> in each checked out submodule. The command has access to the variables <b>$name</b>, <b>$sm_path</b>, <b>$displaypath</b>, <b>$sha1</b> and <b>$toplevel</b>:</p><p><b>$name</b></p>
<p>the name of the relevant submodule section in <b>.gitmodules</b></p>
<p><b>$sm_path</b></p>
<p>the path of the submodule as recorded in the immediate superproject</p>
<p><b>$displaypath</b></p>
<p>the relative path from the current working directory to the submodules root directory</p>
<p><b>$sha1</b></p>
<p>the commit as recorded in the immediate superproject</p>
<p><b>$toplevel</b></p>
<p>the absolute path to the top-level of the immediate superproject.</p>
<p>Note that to avoid conflicts with <b>$PATH</b> on Windows, the <b>$path</b> variable is now a deprecated synonym of <b>$sm_path</b> variable. Any submodules defined in the superproject but not checked out are ignored by this command. Unless given <b>--quiet</b>, foreach prints the name of each submodule before evaluating the command. If <b>--recursive</b> is given, submodules are traversed recursively (i.e. the given shell command is evaluated in nested submodules as well). A non-zero return from the command in any submodule causes the processing to terminate. This can be overridden by adding <b>||:</b> to the end of the command.</p>
<p>As an example, the command below will show the path and currently checked out commit for each submodule:</p>
 <pre>git submodule foreach 'echo $sm_path `git rev-parse HEAD`'</pre>  <p><b>sync</b> [<b>--recursive</b>] [<b>--</b>] [<i>&lt;path&gt;</i>...]</p>
<p>Synchronize submodules' remote URL configuration setting to the value specified in <b>.gitmodules</b>. It will only affect those submodules which already have a URL entry in <b>.git/config</b> (that is the case when they are initialized or freshly added). This is useful when submodule URLs change upstream and you need to update your local repositories accordingly.</p><p><b>git</b> <b>submodule</b> <b>sync</b> synchronizes all submodules while <b>git</b> <b>submodule</b> <b>sync</b> <b>--</b> <b>A</b> synchronizes submodule <b>A</b> only.</p>
<p>If <b>--recursive</b> is specified, this command will recurse into the registered submodules, and sync any nested submodules within.</p> <p><b>absorbgitdirs</b></p>
<p>If a git directory of a submodule is inside the submodule, move the git directory of the submodule into its superproject’s <b>$GIT_DIR/modules</b> path and then connect the git directory and its working directory by setting the <b>core.worktree</b> and adding a <b>.git</b> file pointing to the git directory embedded in the superprojects git directory.</p><p>A repository that was cloned independently and later added as a submodule or old setups have the submodules git directory inside the submodule instead of embedded into the superprojects git directory.</p>
<p>This command is recursive by default.</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only print error messages.</p>
<p><b>--progress</b></p>
<p>Report progress status on the standard error stream by default when it is attached to a terminal, unless <b>-q</b> is specified. This flag forces progress status even if the standard error stream is not directed to a terminal. It is only valid for <b>add</b> and <b>update</b> commands.</p>
<p><b>--all</b></p>
<p>Unregister all submodules in the working tree. This option is only valid for the <b>deinit</b> command.</p>
<p><b>-b</b><i>&lt;branch&gt;</i>, <b>--branch=</b><i>&lt;branch&gt;</i></p>
<p>Branch of repository to add as submodule. The name of the branch is recorded as <b>submodule.</b><i>&lt;name&gt;</i><b>.branch</b> in <b>.gitmodules</b> for <b>update</b> <b>--remote</b>. A special value of . is used to indicate that the name of the branch in the submodule should be the same name as the current branch in the current repository. If the option is not specified, it defaults to the remote <b>HEAD</b>.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force the command to proceed, even if it would otherwise fail. This option is only valid for <b>add</b>, <b>deinit</b> and <b>update</b> commands.</p><p><b>add</b></p>
<p>allow adding an otherwise ignored submodule path. This option is also used to bypass a check that the submodule’s name is not already in use. By default, <b>git</b> <b>submodule</b> <b>add</b> will fail if the proposed name (which is derived from the path) is already registered for another submodule in the repository. Using <b>--force</b> allows the command to proceed by automatically generating a unique name by appending a number to the conflicting name (e.g., if a submodule named <i>child</i> exists, it will try <i>child1</i>, and so on).</p>
<p><b>deinit</b></p>
<p>the submodule working trees will be removed even if they contain local changes.</p>
<p><b>update</b></p>
<p>(only effective with the checkout procedure), throw away local changes in submodules when switching to a different commit; and always run a checkout operation in the submodule, even if the commit listed in the index of the containing repository matches the commit checked out in the submodule.</p> <p><b>--cached</b></p>
<p>Use the index to determine the commit instead of the <b>HEAD</b>. This option is only valid for <b>status</b> and <b>summary</b> commands.</p>
<p><b>--files</b></p>
<p>Make the <b>summary</b> command compare the commit in the index with that in the submodule <b>HEAD</b>.</p>
<p><b>-n</b><i>&lt;n&gt;</i>, <b>--summary-limit=</b><i>&lt;n&gt;</i></p>
<p>Limit the <b>summary</b> size (number of commits shown in total) to <i>&lt;n&gt;</i>. Giving 0 will disable the summary; a negative number means unlimited (the default). This limit only applies to modified submodules. The size is always limited to 1 for added/deleted/typechanged submodules.</p>
<p><b>--remote</b></p>
<p>Instead of using the superproject’s recorded SHA-1 to update the submodule, use the status of the submodule’s remote-tracking branch. This option is only valid for the <b>update</b> command. The remote used is branch’s remote (<b>branch.</b><i>&lt;name&gt;</i><b>.remote</b>), defaulting to <b>origin</b>. The remote branch used defaults to the remote <b>HEAD</b>, but the branch name may be overridden by setting the <b>submodule.</b><i>&lt;name&gt;</i><b>.branch</b> option in either <b>.gitmodules</b> or <b>.git/config</b> (with <b>.git/config</b> taking precedence).</p><p>This works for any of the supported update procedures (<b>--checkout</b>, <b>--rebase</b>, etc.). The only change is the source of the target SHA-1. For example, <b>submodule</b> <b>update</b> <b>--remote</b> <b>--merge</b> will merge upstream submodule changes into the submodules, while <b>submodule</b> <b>update</b> <b>--merge</b> will merge superproject gitlink changes into the submodules.</p>
<p>In order to ensure a current tracking branch state, <b>update</b> <b>--remote</b> fetches the submodule’s remote repository before calculating the SHA-1. If you don’t want to fetch, you should use <b>submodule</b> <b>update</b> <b>--remote</b> <b>--no-fetch</b>.</p>
<p>Use this option to integrate changes from the upstream subproject with your submodule’s current <b>HEAD</b>. Alternatively, you can run <b>git</b> <b>pull</b> from the submodule, which is equivalent except for the remote branch name: <b>update</b> <b>--remote</b> uses the default upstream repository and <b>submodule.</b><i>&lt;name&gt;</i><b>.branch</b>, while <b>git</b> <b>pull</b> uses the submodule’s <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b>. Prefer <b>submodule.</b><i>&lt;name&gt;</i><b>.branch</b> if you want to distribute the default upstream branch with the superproject and <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> if you want a more native feel while working in the submodule itself.</p> <p><b>-N</b>, <b>--no-fetch</b></p>
<p>Don’t fetch new objects from the remote site. This option is only valid for the <b>update</b> command.</p>
<p><b>--checkout</b></p>
<p>Checkout the commit recorded in the superproject on a detached <b>HEAD</b> in the submodule. This option is only valid for the <b>update</b> command. This is the default behavior, the main use of this option is to override <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> when set to a value other than <b>checkout</b>. If the key <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> is either not explicitly set or set to <b>checkout</b>, this option is implicit.</p>
<p><b>--merge</b></p>
<p>Merge the commit recorded in the superproject into the current branch of the submodule. This option is only valid for the <b>update</b> command. If this option is given, the submodule’s <b>HEAD</b> will not be detached. If a merge failure prevents this process, you will have to resolve the resulting conflicts within the submodule with the usual conflict resolution tools. If the key <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> is set to <b>merge</b>, this option is implicit.</p>
<p><b>--rebase</b></p>
<p>Rebase the current branch onto the commit recorded in the superproject. This option is only valid for the <b>update</b> command. The submodule’s <b>HEAD</b> will not be detached. If a merge failure prevents this process, you will have to resolve these failures with <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1). If the key <b>submodule.</b><i>&lt;name&gt;</i><b>.update</b> is set to <b>rebase</b>, this option is implicit.</p>
<p><b>--init</b></p>
<p>Initialize all submodules for which <b>git</b> <b>submodule</b> <b>init</b> has not been called so far before updating. This option is only valid for the <b>update</b> command.</p>
<p><b>--name=</b><i>&lt;name&gt;</i></p>
<p>Set the submodule’s name to the given string instead of defaulting to its path. <i>&lt;name&gt;</i> must be valid as a directory name and may not end with a <b>/</b>.</p>
<p><b>--reference=</b><i>&lt;repository&gt;</i></p>
<p>Pass the local <i>&lt;repository&gt;</i> as a reference when cloning the submodule. This option is only valid for <b>add</b> and <b>update</b> commands. These commands sometimes need to clone a remote repository. In this case, this option will be passed to the <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) command.</p>
<p><br/>
<b>Note</b>
<br/>
Do <b>not</b> use this option unless you have read the note for <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1)'s <b>--reference</b>, <b>--shared</b>, and <b>--dissociate</b> options carefully.</p> <p><b>--dissociate</b></p>
<p>After using a reference repository to clone from, do not rely on it anymore. This option is only valid for <b>add</b> and <b>update</b> commands. These commands sometimes need to clone a remote repository. In this case, this option will be passed to the <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) command.</p>
<p><br/>
<b>Note</b>
<br/>
See the NOTE above for the <b>--reference</b> option.</p> <p><b>--recursive</b></p>
<p>Traverse submodules recursively. This option is only valid for <b>foreach</b>, <b>update</b>, <b>status</b> and <b>sync</b> commands. The operation is performed not only in the submodules of the current repo, but also in any nested submodules inside those submodules (and so on).</p>
<p><b>--depth=</b><i>&lt;depth&gt;</i></p>
<p>Create a <i>shallow</i> clone with a history truncated to the <i>&lt;depth&gt;</i> revisions. This option is valid for <b>add</b> and <b>update</b> commands. See <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1)</p>
<p><b>--recommend-shallow</b>, <b>--no-recommend-shallow</b></p>
<p>Recommend or not shallow cloning of submodules. This option is only valid for the <b>update</b> command. The initial clone of a submodule will use the recommended <b>submodule.</b><i>&lt;name&gt;</i><b>.shallow</b> as provided by the <b>.gitmodules</b> file by default. To ignore the suggestions use <b>--no-recommend-shallow</b>.</p>
<p><b>-j</b><i>&lt;n&gt;</i>, <b>--jobs=</b><i>&lt;n&gt;</i></p>
<p>Clone new submodules in parallel with <i>&lt;n&gt;</i> jobs. This option is only valid for the <b>update</b> command. Defaults to the <b>submodule.fetchJobs</b> option.</p>
<p><b>--single-branch</b>, <b>--no-single-branch</b></p>
<p>Clone only one branch during update: <b>HEAD</b> or one specified by <b>--branch</b>. This option is only valid for the <b>update</b> command.</p>
<p><i>&lt;path&gt;</i>...</p>
<p>Paths to submodule(s). When specified this will restrict the command to only operate on the submodules found at the specified paths. (This argument is required with <b>add</b>).</p> <h2>FILES</h2>
<p>When initializing submodules, a <b>.gitmodules</b> file in the top-level directory of the containing repository is used to find the URL of each submodule. This file should be formatted in the same way as <b>$GIT_DIR/config</b>. The key to each submodule URL is <b>submodule.</b><i>&lt;name&gt;</i><b>.url</b>. See <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5) for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7), <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
