---

title: "git-push(1)"
name: "git-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-push/"
description: "git-push – Update remote refs along with associated objects"
---

<p>git-push – Update remote refs along with associated objects</p> <h2>SYNOPSIS</h2>
<pre><code>git push [--all | --branches | --mirror | --tags] [--follow-tags] [--atomic] [-n | --dry-run] [--receive-pack=&lt;git-receive-pack&gt;]
         [--repo=&lt;repository&gt;] [-f | --force] [-d | --delete] [--prune] [-q | --quiet] [-v | --verbose]
         [-u | --set-upstream] [-o &lt;string&gt; | --push-option=&lt;string&gt;]
         [--[no-]signed | --signed=(true|false|if-asked)]
         [--force-with-lease[=&lt;refname&gt;[:&lt;expect&gt;]] [--force-if-includes]]
         [--no-verify] [&lt;repository&gt; [&lt;refspec&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Updates one or more branches, tags, or other references in one or more remote repositories from your local repository, and sends all necessary data that isn’t already on the remote.</p>
<p>The simplest way to push is <b>git</b> <b>push</b> <i>&lt;remote&gt;</i> <i>&lt;branch&gt;</i>. <b>git</b> <b>push</b> <b>origin</b> <b>main</b> will push the local <b>main</b> branch to the <b>main</b> branch on the remote named <b>origin</b>.</p>
<p>You can also push to multiple remotes at once by using a remote group. A remote group is a named list of remotes configured via <b>remotes.</b><i>&lt;name&gt;</i> in your git config:</p>
 <pre>$ git config remotes.all-remotes &quot;origin gitlab backup&quot;</pre> <p>Then <b>git</b> <b>push</b> <b>all-remotes</b> will push to <b>origin</b>, <b>gitlab</b>, and <b>backup</b> in turn, as if you had run <b>git</b> <b>push</b> against each one individually. Each remote is pushed independently using its own push mapping configuration. There is a <b>remotes.</b><i>&lt;group&gt;</i> entry in the configuration file. (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p>The <i>&lt;repository&gt;</i> argument defaults to the upstream for the current branch, or <b>origin</b> if there’s no configured upstream.</p>
<p>To decide which branches, tags, or other refs to push, Git uses (in order of precedence):</p>

<p>1.The <i>&lt;refspec&gt;</i> argument(s) (for example <b>main</b> in <b>git</b> <b>push</b> <b>origin</b> <b>main</b>) or the <b>--all</b>, <b>--mirror</b>, or <b>--tags</b> options</p>

<p>2.The <b>remote.</b><i>&lt;name&gt;</i><b>.push</b> configuration for the repository being pushed to</p>

<p>3.The <b>push.default</b> configuration. The default is <b>push.default=simple</b>, which will push to a branch with the same name as the current branch. See the CONFIGURATION section below for more on <b>push.default</b>.</p>
<p><b>git</b> <b>push</b> may fail if you haven’t set an upstream for the current branch, depending on what <b>push.default</b> is set to. See the UPSTREAM BRANCHES section below for more on how to set and use upstreams.</p>
<p>You can make interesting things happen to a repository every time you push into it, by setting up <i>hooks</i> there. See documentation for <b><a href="/docs/linux/man/1-git-receive-pack/">git-receive-pack</a></b>(1).</p> <h2>OPTIONS</h2>
<p><i>&lt;repository&gt;</i></p>
<p>The &quot;remote&quot; repository that is the destination of a push operation. This parameter can be either a URL (see the section GIT URLS below), the name of a remote (see the section REMOTES below), or the name of a remote group (see the section REMOTE GROUPS below).</p>
<p><i>&lt;refspec&gt;</i>...</p>
<p>Specify what destination ref to update with what source object.</p><p>The format for a refspec is [<b>+</b>]<i>&lt;src&gt;</i>[<b>:</b><i>&lt;dst&gt;</i>], for example <b>main</b>, <b>main:other</b>, or <b>HEAD^:refs/heads/main</b>.</p>
<p>The <i>&lt;src&gt;</i> is often the name of the local branch to push, but it can be any arbitrary &quot;SHA-1 expression&quot; (see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)).</p>
<p>The <i>&lt;dst&gt;</i> determines what ref to update on the remote side. It must be the name of a branch, tag, or other ref, not an arbitrary expression.</p>
<p>The <b>+</b> is optional and does the same thing as <b>--force</b>.</p>
<p>You can write a refspec using the fully expanded form (for example <b>refs/heads/main:refs/heads/main</b>) which specifies the exact source and destination, or with a shorter form (for example <b>main</b> or <b>main:other</b>). Here are the rules for how refspecs are expanded, as well as various other special refspec forms:</p>

<p>•<i>&lt;src&gt;</i> without a <b>:</b><i>&lt;dst&gt;</i> means to update the same ref as the <i>&lt;src&gt;</i>, unless the <b>remote.</b><i>&lt;repository&gt;</i><b>.push</b> configuration specifies a different <i>&lt;dst&gt;</i>. For example, if <b>main</b> is a branch, then the refspec <b>main</b> expands to <b>main:refs/heads/main</b>.</p>

<p>•If <i>&lt;dst&gt;</i> unambiguously refers to a ref on the &lt;repository&gt; remote, then expand it to that ref. For example, if <b>v1.0</b> is a tag on the remote, then <b>HEAD:v1.0</b> expands to <b>HEAD:refs/tags/v1.0</b>.</p>

<p>•If <i>&lt;src&gt;</i> resolves to a ref starting with <b>refs/heads/</b> or <b>refs/tags/</b>, then prepend that to &lt;dst&gt;. For example, if <b>main</b> is a branch, then <b>main:other</b> expands to <b>main:refs/heads/other</b></p>

<p>•The special refspec <b>:</b> (or <b>+:</b> to allow non-fast-forward updates) directs Git to push &quot;matching&quot; branches: for every branch that exists on the local side, the remote side is updated if a branch of the same name already exists on the remote side.</p>

<p>•<i>&lt;src&gt;</i> may contain a <b>*</b> to indicate a simple pattern match. This works like a glob that matches any ref matching the pattern. There must be only one <b>*</b> in both the <i>&lt;src&gt;</i> and <i>&lt;dst&gt;</i>. It will map refs to the destination by replacing the * with the contents matched from the source. For example, <b>refs/heads/*:refs/heads/*</b> will push all branches.</p>

<p>•A refspec starting with <b>^</b> is a negative refspec. This specifies refs to exclude. A ref will be considered to match if it matches at least one positive refspec, and does not match any negative refspec. Negative refspecs can be pattern refspecs. They must only contain a <i>&lt;src&gt;</i>. Fully spelled out hex object names are also not supported. For example, <b>git</b> <b>push</b> <b>origin</b> 'refs/heads/*' '^refs/heads/dev-*' will push all branches except for those starting with <b>dev-</b></p>

<p>•If <i>&lt;src&gt;</i> is empty, it deletes the <i>&lt;dst&gt;</i> ref from the remote repository. For example, <b>git</b> <b>push</b> <b>origin</b> <b>:dev</b> will delete the <b>dev</b> branch.</p>

<p>•<b>tag</b> <i>&lt;tag&gt;</i> expands to <b>refs/tags/</b><i>&lt;tag&gt;</i><b>:refs/tags/</b><i>&lt;tag&gt;</i>. This is technically a special syntax for <b>git</b> <b>push</b> and not a refspec, since in <b>git</b> <b>push</b> <b>origin</b> <b>tag</b> <b>v1.0</b> the arguments <b>tag</b> and <b>v1.0</b> are separate.</p>

<p>•If the refspec can’t be expanded unambiguously, error out with an error indicating what was tried, and depending on the <b>advice.pushUnqualifiedRefname</b> configuration (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)) suggest what refs/ namespace you may have wanted to push to.</p> <p>Not all updates are allowed: see PUSH RULES below for the details.</p>
<p><b>--all</b>, <b>--branches</b></p>
<p>Push all branches (i.e. refs under <b>refs/heads/</b>); cannot be used with other &lt;refspec&gt;.</p>
<p><b>--prune</b></p>
<p>Remove remote branches that don’t have a local counterpart. For example a remote branch <b>tmp</b> will be removed if a local branch with the same name doesn’t exist any more. This also respects refspecs, e.g. <b>git</b> <b>push</b> <b>--prune</b> <b>remote</b> <b>refs/heads/*:refs/tmp/*</b> would make sure that remote <b>refs/tmp/foo</b> will be removed if <b>refs/heads/foo</b> doesn’t exist.</p>
<p><b>--mirror</b></p>
<p>Instead of naming each ref to push, specifies that all refs under <b>refs/</b> (which includes but is not limited to <b>refs/heads/</b>, <b>refs/remotes/</b>, and <b>refs/tags/</b>) be mirrored to the remote repository. Newly created local refs will be pushed to the remote end, locally updated refs will be force updated on the remote end, and deleted refs will be removed from the remote end. This is the default if the configuration option <b>remote.</b><i>&lt;remote&gt;</i><b>.mirror</b> is set.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Do everything except actually send the updates.</p>
<p><b>--porcelain</b></p>
<p>Produce machine-readable output. The output status line for each ref will be tab-separated and sent to stdout instead of stderr. The full symbolic names of the refs will be given.</p>
<p><b>-d</b>, <b>--delete</b></p>
<p>All listed refs are deleted from the remote repository. This is the same as prefixing all refs with a colon.</p>
<p><b>--tags</b></p>
<p>All refs under <b>refs/tags</b> are pushed, in addition to refspecs explicitly listed on the command line.</p>
<p><b>--follow-tags</b></p>
<p>Push all the refs that would be pushed without this option, and also push annotated tags in <b>refs/tags</b> that are missing from the remote but are pointing at commit-ish that are reachable from the refs being pushed. This can also be specified with configuration variable <b>push.followTags</b>. For more information, see <b>push.followTags</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--signed</b>, <b>--no-signed</b>, <b>--signed=</b>(<b>true</b>|<b>false</b>|<b>if-asked</b>)</p>
<p>GPG-sign the push request to update refs on the receiving side, to allow it to be checked by the hooks and/or be logged. Possible values are:</p><p><b>false</b>, <b>--no-signed</b></p>
<p>no signing will be attempted.</p>
<p><b>true</b>, <b>--signed</b></p>
<p>the push will fail if the server does not support signed pushes.</p>
<p><b>if-asked</b></p>
<p>sign if and only if the server supports signed pushes. The push will also fail if the actual call to <b>gpg</b> <b>--sign</b> fails. See <b><a href="/docs/linux/man/1-git-receive-pack/">git-receive-pack</a></b>(1) for the details on the receiving end.</p> <p><b>--atomic</b>, <b>--no-atomic</b></p>
<p>Use an atomic transaction on the remote side if available. Either all refs are updated, or on error, no refs are updated. If the server does not support atomic pushes the push will fail.</p>
<p><b>-o</b> <i>&lt;option&gt;</i>, <b>--push-option=</b><i>&lt;option&gt;</i></p>
<p>Transmit the given string to the server, which passes them to the pre-receive as well as the post-receive hook. The given string must not contain a <i>NUL</i> or <i>LF</i> character. When multiple <b>--push-option=</b><i>&lt;option&gt;</i> are given, they are all sent to the other side in the order listed on the command line. When no <b>--push-option=</b><i>&lt;option&gt;</i> is given from the command line, the values of configuration variable <b>push.pushOption</b> are used instead.</p>
<p><b>--receive-pack=</b><i>&lt;git-receive-pack&gt;</i>, <b>--exec=</b><i>&lt;git-receive-pack&gt;</i></p>
<p>Path to the <i>git-receive-pack</i> program on the remote end. Sometimes useful when pushing to a remote repository over ssh, and you do not have the program in a directory on the default <b>$PATH</b>.</p>
<p><b>--force-with-lease</b>, <b>--no-force-with-lease</b>, <b>--force-with-lease=</b><i>&lt;refname&gt;</i>, <b>--force-with-lease=</b><i>&lt;refname&gt;</i><b>:</b><i>&lt;expect&gt;</i></p>
<p>Usually, <b>git</b> <b>push</b> refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it.</p><p>This option overrides this restriction if the current value of the remote ref is the expected value. <b>git</b> <b>push</b> fails otherwise.</p>
<p>Imagine that you have to rebase what you have already published. You will have to bypass the &quot;must fast-forward&quot; rule in order to replace the history you originally published with the rebased history. If somebody else built on top of your original history while you are rebasing, the tip of the branch at the remote may advance with their commit, and blindly pushing with <b>--force</b> will lose their work.</p>
<p>This option allows you to say that you expect the history you are updating is what you rebased and want to replace. If the remote ref still points at the commit you specified, you can be sure that no other people did anything to the ref. It is like taking a &quot;lease&quot; on the ref without explicitly locking it, and the remote ref is updated only if the &quot;lease&quot; is still valid.</p>
<p><b>--force-with-lease</b> alone, without specifying the details, will protect all remote refs that are going to be updated by requiring their current value to be the same as the remote-tracking branch we have for them.</p>
<p><b>--force-with-lease=</b><i>&lt;refname&gt;</i>, without specifying the expected value, will protect <i>&lt;refname&gt;</i> (alone), if it is going to be updated, by requiring its current value to be the same as the remote-tracking branch we have for it.</p>
<p><b>--force-with-lease=</b><i>&lt;refname&gt;</i><b>:</b><i>&lt;expect&gt;</i> will protect <i>&lt;refname&gt;</i> (alone), if it is going to be updated, by requiring its current value to be the same as the specified value <i>&lt;expect&gt;</i> (which is allowed to be different from the remote-tracking branch we have for the refname, or we do not even have to have such a remote-tracking branch when this form is used). If <i>&lt;expect&gt;</i> is the empty string, then the named ref must not already exist.</p>
<p>Note that all forms other than <b>--force-with-lease=</b><i>&lt;refname&gt;</i><b>:</b><i>&lt;expect&gt;</i> that specifies the expected current value of the ref explicitly are still experimental and their semantics may change as we gain experience with this feature.</p>
<p><b>--no-force-with-lease</b> will cancel all the previous <b>--force-with-lease</b> on the command line.</p>
<p>A general note on safety: supplying this option without an expected value, i.e. as <b>--force-with-lease</b> or <b>--force-with-lease=</b><i>&lt;refname&gt;</i> interacts very badly with anything that implicitly runs <b>git</b> <b>fetch</b> on the remote to be pushed to in the background, e.g. <b>git</b> <b>fetch</b> <b>origin</b> on your repository in a cronjob.</p>
<p>The protection it offers over <b>--force</b> is ensuring that subsequent changes your work wasn’t based on aren’t clobbered, but this is trivially defeated if some background process is updating refs in the background. We don’t have anything except the remote tracking info to go by as a heuristic for refs you’re expected to have seen &amp; are willing to clobber.</p>
<p>If your editor or some other system is running <b>git</b> <b>fetch</b> in the background for you a way to mitigate this is to simply set up another remote:</p>
 <pre>git remote add origin-push $(git config remote.origin.url)
git fetch origin-push</pre> <p>Now when the background process runs <b>git</b> <b>fetch</b> <b>origin</b> the references on <b>origin-push</b> won’t be updated, and thus commands like:</p>
 <pre>git push --force-with-lease origin-push</pre> <p>Will fail unless you manually run <b>git</b> <b>fetch</b> <b>origin-push</b>. This method is of course entirely defeated by something that runs <b>git</b> <b>fetch</b> <b>--all</b>, in that case you’d need to either disable it or do something more tedious like:</p>
 <pre>git fetch              # update 'master' from remote
git tag base master    # mark our base point
git rebase -i master   # rewrite some commits
git push --force-with-lease=master:base master:master</pre> <p>I.e. create a <b>base</b> tag for versions of the upstream code that you’ve seen and are willing to overwrite, then rewrite history, and finally force push changes to <b>master</b> if the remote version is still at <b>base</b>, regardless of what your local <b>remotes/origin/master</b> has been updated to in the background.</p>
<p>Alternatively, specifying <b>--force-if-includes</b> as an ancillary option along with <b>--force-with-lease</b>[<b>=</b><i>&lt;refname&gt;</i>] (i.e., without saying what exact commit the ref on the remote side must be pointing at, or which refs on the remote side are being protected) at the time of &quot;push&quot; will verify if updates from the remote-tracking refs that may have been implicitly updated in the background are integrated locally before allowing a forced update.</p> <p><b>-f</b>, <b>--force</b></p>
<p>Usually, <b>git</b> <b>push</b> will refuse to update a branch that is not an ancestor of the commit being pushed.</p><p>This flag disables that check, the other safety checks in PUSH RULES below, and the checks in <b>--force-with-lease</b>. It can cause the remote repository to lose commits; use it with care.</p>
<p>Note that <b>--force</b> applies to all the refs that are pushed, hence using it with <b>push.default</b> set to <b>matching</b> or with multiple push destinations configured with <b>remote.</b><i>&lt;name&gt;</i><b>.push</b> may overwrite refs other than the current branch (including local refs that are strictly behind their remote counterpart). To force a push to only one branch, use a <b>+</b> in front of the refspec to push (e.g <b>git</b> <b>push</b> <b>origin</b> <b>+master</b> to force a push to the <b>master</b> branch). See the <i>&lt;refspec&gt;</i>... section above for details.</p> <p><b>--force-if-includes</b>, <b>--no-force-if-includes</b></p>
<p>Force an update only if the tip of the remote-tracking ref has been integrated locally.</p><p>This option enables a check that verifies if the tip of the remote-tracking ref is reachable from one of the &quot;reflog&quot; entries of the local branch based in it for a rewrite. The check ensures that any updates from the remote have been incorporated locally by rejecting the forced update if that is not the case.</p>
<p>If the option is passed without specifying <b>--force-with-lease</b>, or specified along with <b>--force-with-lease=</b><i>&lt;refname&gt;</i><b>:</b><i>&lt;expect&gt;</i>, it is a &quot;no-op&quot;.</p>
<p>Specifying <b>--no-force-if-includes</b> disables this behavior.</p> <p><b>--repo=</b><i>&lt;repository&gt;</i></p>
<p>This option is equivalent to the <i>&lt;repository&gt;</i> argument. If both are specified, the command-line argument takes precedence.</p>
<p><b>-u</b>, <b>--set-upstream</b></p>
<p>For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) and other commands. For more information, see <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--thin</b>, <b>--no-thin</b></p>
<p>These options are passed to <b><a href="/docs/linux/man/1-git-send-pack/">git-send-pack</a></b>(1). A thin transfer significantly reduces the amount of sent data when the sender and receiver share many of the same objects in common. The default is <b>--thin</b>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress all output, including the listing of updated refs, unless an error occurs. Progress is not reported to the standard error stream.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Run verbosely.</p>
<p><b>--progress</b></p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless <b>-q</b> is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.</p>
<p><b>--no-recurse-submodules</b>, <b>--recurse-submodules=</b>(<b>check</b>|<b>on-demand</b>|<b>only</b>|<b>no</b>)</p>
<p>May be used to make sure all submodule commits used by the revisions to be pushed are available on a remote-tracking branch. Possible values are:</p><p><b>check</b></p>
<p>Git will verify that all submodule commits that changed in the revisions to be pushed are available on at least one remote of the submodule. If any commits are missing the push will be aborted and exit with non-zero status.</p>
<p><b>on-demand</b></p>
<p>all submodules that changed in the revisions to be pushed will be pushed. If <b>on-demand</b> was not able to push all necessary revisions it will also be aborted and exit with non-zero status.</p>
<p><b>only</b></p>
<p>all submodules will be pushed while the superproject is left unpushed.</p>
<p><b>no</b></p>
<p>override the <b>push.recurseSubmodules</b> configuration variable when no submodule recursion is required. Similar to using <b>--no-recurse-submodules</b>.</p>
<p>When using <b>on-demand</b> or <b>only</b>, if a submodule has a <b>push.recurseSubmodules=</b>(<b>on-demand</b>|<b>only</b>) or <b>submodule.recurse</b> configuration, further recursion will occur. In this case, <b>only</b> is treated as <b>on-demand</b>.</p> <p><b>--verify</b>, <b>--no-verify</b></p>
<p>Toggle the pre-push hook (see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)). The default is <b>--verify</b>, giving the hook a chance to prevent the push. With <b>--no-verify</b>, the hook is bypassed completely.</p>
<p><b>-4</b>, <b>--ipv4</b></p>
<p>Use IPv4 addresses only, ignoring IPv6 addresses.</p>
<p><b>-6</b>, <b>--ipv6</b></p>
<p>Use IPv6 addresses only, ignoring IPv4 addresses.</p> <h2>GIT URLS</h2>
<p>In general, URLs contain information about the transport protocol, the address of the remote server, and the path to the repository. Depending on the transport protocol, some of this information may be absent.</p>
<p>Git supports ssh, git, http, and https protocols (in addition, ftp and ftps can be used for fetching, but this is inefficient and deprecated; do not use them).</p>
<p>The native transport (i.e. <b>git://</b> URL) does no authentication and should be used with caution on unsecured networks.</p>
<p>The following syntaxes may be used with them:</p>

<p>•<b>ssh://</b>[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>git://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>http</b>[<b>s</b>]<b>://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>ftp</b>[<b>s</b>]<b>://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>An alternative scp-like syntax may also be used with the ssh protocol:</p>

<p>•[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i><b>:/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>This syntax is only recognized if there are no slashes before the first colon. This helps differentiate a local path that contains a colon. For example the local path <b>foo:bar</b> could be specified as an absolute path or <b>./foo:bar</b> to avoid being misinterpreted as an ssh url.</p>
<p>The ssh and git protocols additionally support <b>~</b><i>&lt;username&gt;</i> expansion:</p>

<p>•<b>ssh://</b>[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>git://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i><b>:~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>For local repositories, also supported by Git natively, the following syntaxes may be used:</p>

<p>•<b>/path/to/repo.git/</b></p>

<p>•<b>file:///path/to/repo.git/</b></p>
<p>These two syntaxes are mostly equivalent, except when cloning, when the former implies <b>--local</b> option. See <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1) for details.</p>
<p><b>git</b> <b>clone</b>, <b>git</b> <b>fetch</b> and <b>git</b> <b>pull</b>, but not <b>git</b> <b>push</b>, will also accept a suitable bundle file. See <b><a href="/docs/linux/man/1-git-bundle/">git-bundle</a></b>(1).</p>
<p>When Git doesn’t know how to handle a certain transport protocol, it attempts to use the <b>remote-</b><i>&lt;transport&gt;</i> remote helper, if one exists. To explicitly request a remote helper, the following syntax may be used:</p>

<p>•<i>&lt;transport&gt;</i><b>::</b><i>&lt;address&gt;</i></p>
<p>where <i>&lt;address&gt;</i> may be a path, a server and path, or an arbitrary URL-like string recognized by the specific remote helper being invoked. See <b><a href="/docs/linux/man/7-gitremote-helpers/">gitremote-helpers</a></b>(7) for details.</p>
<p>If there are a large number of similarly-named remote repositories and you want to use a different format for them (such that the URLs you use will be rewritten into URLs that work), you can create a configuration section of the form:</p>
 <pre>        [url &quot;<i>&lt;actual-url-base&gt;</i>&quot;]
                insteadOf = <i>&lt;other-url-base&gt;</i></pre> 
<p>For example, with this:</p>
 <pre>        [url &quot;git://git.host.xz/&quot;]
                insteadOf = host.xz:/path/to/
                insteadOf = work:</pre> 
<p>a URL like &quot;work:repo.git&quot; or like &quot;host.xz:/path/to/repo.git&quot; will be rewritten in any context that takes a URL to be &quot;git://git.host.xz/repo.git&quot;.</p>
<p>If you want to rewrite URLs for push only, you can create a configuration section of the form:</p>
 <pre>        [url &quot;<i>&lt;actual-url-base&gt;</i>&quot;]
                pushInsteadOf = <i>&lt;other-url-base&gt;</i></pre> 
<p>For example, with this:</p>
 <pre>        [url &quot;ssh://example.org/&quot;]
                pushInsteadOf = git://example.org/</pre> 
<p>a URL like &quot;git://example.org/path/to/repo.git&quot; will be rewritten to &quot;ssh://example.org/path/to/repo.git&quot; for pushes, but pulls will still use the original URL.</p> <h2>REMOTES</h2>
<p>The name of one of the following can be used instead of a URL as <i>&lt;repository&gt;</i> argument:</p>

<p>•a remote in the Git configuration file: <b>$GIT_DIR/config</b>,</p>

<p>•a file in the <b>$GIT_DIR/remotes</b> directory, or</p>

<p>•a file in the <b>$GIT_DIR/branches</b> directory.</p>
<p>All of these also allow you to omit the refspec from the command line because they each contain a refspec which git will use by default.</p> <h3>Named remote in configuration file</h3>
<p>You can choose to provide the name of a remote which you had previously configured using <b><a href="/docs/linux/man/1-git-remote/">git-remote</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) or even by a manual edit to the <b>$GIT_DIR/config</b> file. The URL of this remote will be used to access the repository. The refspec of this remote will be used by default when you do not provide a refspec on the command line. The entry in the config file would appear like this:</p>
 <pre>        [remote &quot;&lt;name&gt;&quot;]
                url = &lt;URL&gt;
                pushurl = &lt;pushurl&gt;
                push = &lt;refspec&gt;
                fetch = &lt;refspec&gt;</pre> 
<p>The <i>&lt;pushurl&gt;</i> is used for pushes only. It is optional and defaults to <i>&lt;URL&gt;</i>. Pushing to a remote affects all defined pushurls or all defined urls if no pushurls are defined. Fetch, however, will only fetch from the first defined url if multiple urls are defined.</p> <h3>Named file in <b>$GIT_DIR/remotes</b></h3>
<p>You can choose to provide the name of a file in <b>$GIT_DIR/remotes</b>. The URL in this file will be used to access the repository. The refspec in this file will be used as default when you do not provide a refspec on the command line. This file should have the following format:</p>
 <pre>        URL: one of the above URL formats
        Push: &lt;refspec&gt;
        Pull: &lt;refspec&gt;</pre> 
<p><b>Push:</b> lines are used by <b>git</b> <b>push</b> and <b>Pull:</b> lines are used by <b>git</b> <b>pull</b> and <b>git</b> <b>fetch</b>. Multiple <b>Push:</b> and <b>Pull:</b> lines may be specified for additional branch mappings.</p> <h3>Named file in <b>$GIT_DIR/branches</b></h3>
<p>You can choose to provide the name of a file in <b>$GIT_DIR/branches</b>. The URL in this file will be used to access the repository. This file should have the following format:</p>
 <pre>        &lt;URL&gt;#&lt;head&gt;</pre> 
<p><i>&lt;URL&gt;</i> is required; #<i>&lt;head&gt;</i> is optional.</p>
<p>Depending on the operation, git will use one of the following refspecs, if you don’t provide one on the command line. <i>&lt;branch&gt;</i> is the name of this file in <b>$GIT_DIR/branches</b> and <i>&lt;head&gt;</i> defaults to <b>master</b>.</p>
<p>git fetch uses:</p>
 <pre>        refs/heads/&lt;head&gt;:refs/heads/&lt;branch&gt;</pre> 
<p>git push uses:</p>
 <pre>        HEAD:refs/heads/&lt;head&gt;</pre>  <h2>UPSTREAM BRANCHES</h2>
<p>Branches in Git can optionally have an upstream remote branch. Git defaults to using the upstream branch for remote operations, for example:</p>

<p>•It’s the default for <b>git</b> <b>pull</b> or <b>git</b> <b>fetch</b> with no arguments.</p>

<p>•It’s the default for <b>git</b> <b>push</b> with no arguments, with some exceptions. For example, you can use the <b>branch.</b><i>&lt;name&gt;</i><b>.pushRemote</b> option to push to a different remote than you pull from, and by default with <b>push.default=simple</b> the upstream branch you configure must have the same name.</p>

<p>•Various commands, including <b>git</b> <b>checkout</b> and <b>git</b> <b>status</b>, will show you how many commits have been added to your current branch and the upstream since you forked from it, for example &quot;Your branch and <i>origin/main</i> have diverged, and have 2 and 3 different commits each respectively&quot;.</p>
<p>The upstream is stored in <b>.git/config</b>, in the &quot;<b>remote</b>&quot; and &quot;<b>merge</b>&quot; fields. For example, if <b>main</b>'s upstream is <b>origin/main</b>:</p>
 <pre>[branch &quot;main&quot;]
   remote = origin
   merge = refs/heads/main</pre> 
<p>You can set an upstream branch explicitly with <b>git</b> <b>push</b> <b>--set-upstream</b> <i>&lt;remote&gt;</i> <i>&lt;branch&gt;</i> but Git will often automatically set the upstream for you, for example:</p>

<p>•When you clone a repository, Git will automatically set the upstream for the default branch.</p>

<p>•If you have the <b>push.autoSetupRemote</b> configuration option set, <b>git</b> <b>push</b> will automatically set the upstream the first time you push a branch.</p>

<p>•Checking out a remote-tracking branch with <b>git</b> <b>checkout</b> <i>&lt;branch&gt;</i> will automatically create a local branch with that name and set the upstream to the remote branch.</p>

<p><br/>
<b>Note</b></p><p>Upstream branches are sometimes referred to as &quot;tracking information&quot;, as in &quot;set the branch’s tracking information&quot;.</p>
 <h2>REMOTE GROUPS</h2>
<p>A remote group is a named list of remotes configured via <b>remotes.</b><i>&lt;name&gt;</i> in your git config:</p>
 <pre>$ git config remotes.all-remotes &quot;r1 r2 r3&quot;</pre> <p>When a group name is given as the <i>&lt;repository&gt;</i> argument, the push is performed to each member remote in turn. The defining principle is:</p>
 <pre>git push &lt;options&gt; all-remotes &lt;args&gt;</pre> <p>is exactly equivalent to:</p>
 <pre>git push &lt;options&gt; r1 &lt;args&gt;
git push &lt;options&gt; r2 &lt;args&gt;
...
git push &lt;options&gt; rN &lt;args&gt;</pre> <p>where r1, r2, ..., rN are the members of <b>all-remotes</b>. No special behaviour is added or removed — the group is purely a shorthand for running the same push command against each member remote individually.</p>
<p>When pushing to a group of more than one remote, Git spawns a separate <b>git</b> <b>push</b> subprocess for each member remote in sequence. Each subprocess receives the same flags and refspecs as the original invocation. This means that per-remote push mappings configured via <b>remote.</b><i>&lt;name&gt;</i><b>.push</b> and mirror mode (<b>remote.</b><i>&lt;name&gt;</i><b>.mirror</b>) are evaluated independently for each remote, and a mirror remote in the group cannot affect the push behaviour of other non-mirror remotes in the same group.</p>
<p>The <b>--atomic</b> option is not supported for group pushes, because atomicity can only be guaranteed within a single transport connection to a single remote. Git will refuse the invocation with an error if <b>--atomic</b> is combined with a group name.</p>
<p>If any member remote fails whether due to a push rejection (e.g. a non-fast-forward update, a server-side hook refusing a ref) or a connection error (e.g. the repository does not exist, authentication fails, or the network is unreachable), Git reports the error and continues pushing to the remaining remotes in the group. The overall exit code is non-zero if any member push fails.</p>
<p>This means the user is responsible for ensuring that the sequence of individual pushes makes sense. If <b>git</b> <b>push</b> <b>r1</b>` would fail for a given set of options and arguments, then <b>git</b> <b>push</b> <b>all-remotes</b> will fail in the same way when it reaches r1. The group push does not do anything special to make a failing individual push succeed.</p> <h2>OUTPUT</h2>
<p>The output of &quot;git push&quot; depends on the transport method used; this section describes the output when pushing over the Git protocol (either locally or via ssh).</p>
<p>The status of the push is output in tabular form, with each line representing the status of a single ref. Each line is of the form:</p>
 <pre> &lt;flag&gt; &lt;summary&gt; &lt;from&gt; -&gt; &lt;to&gt; (&lt;reason&gt;)</pre> 
<p>If <b>--porcelain</b> is used, then each line of the output is of the form:</p>
 <pre> &lt;flag&gt; \t &lt;from&gt;:&lt;to&gt; \t &lt;summary&gt; (&lt;reason&gt;)</pre> 
<p>The status of up-to-date refs is shown only if <b>--porcelain</b> or <b>--verbose</b> option is used.</p>
<p><i>&lt;flag&gt;</i></p>
<p>A single character indicating the status of the ref:</p><p>(space)</p>
<p>for a successfully pushed fast-forward;</p>
<p><b>+</b></p>
<p>for a successful forced update;</p>
<p><b>-</b></p>
<p>for a successfully deleted ref;</p>
<p><b>*</b></p>
<p>for a successfully pushed new ref;</p>
<p>!</p>
<p>for a ref that was rejected or failed to push; and</p>
<p><b>=</b></p>
<p>for a ref that was up to date and did not need pushing.</p> <p><i>&lt;summary&gt;</i></p>
<p>For a successfully pushed ref, the summary shows the old and new values of the ref in a form suitable for using as an argument to <b>git</b> <b>log</b> (this is <i>&lt;old&gt;</i><b>..</b><i>&lt;new&gt;</i> in most cases, and <i>&lt;old&gt;</i><b>...</b><i>&lt;new&gt;</i> for forced non-fast-forward updates).</p><p>For a failed update, more details are given:</p>
<p>rejected</p>
<p>Git did not try to send the ref at all, typically because it is not a fast-forward and you did not force the update.</p>
<p>remote rejected</p>
<p>The remote end refused the update. Usually caused by a hook on the remote side, or because the remote repository has one of the following safety options in effect: <b>receive.denyCurrentBranch</b> (for pushes to the checked out branch), <b>receive.denyNonFastForwards</b> (for forced non-fast-forward updates), <b>receive.denyDeletes</b> or <b>receive.denyDeleteCurrent</b>. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>remote failure</p>
<p>The remote end did not report the successful update of the ref, perhaps because of a temporary error on the remote side, a break in the network connection, or other transient error.</p> <p>from</p>
<p>The name of the local ref being pushed, minus its <b>refs/</b><i>&lt;type&gt;</i><b>/</b> prefix. In the case of deletion, the name of the local ref is omitted.</p>
<p>to</p>
<p>The name of the remote ref being updated, minus its <b>refs/</b><i>&lt;type&gt;</i><b>/</b> prefix.</p>
<p>reason</p>
<p>A human-readable explanation. In the case of successfully pushed refs, no explanation is needed. For a failed ref, the reason for failure is described.</p> <h2>PUSH RULES</h2>
<p>As a safety feature, the <b>git</b> <b>push</b> command only allows certain kinds of updates to prevent you from accidentally losing data on the remote.</p>
<p>Because branches and tags are intended to be used differently, the safety rules for pushing to a branch are different from the rules for pushing to a tag. In the following rules &quot;update&quot; means any modifications except deletions and creations. Deletions and creations are always allowed, except when forbidden by configuration or hooks.</p>

<p>1.If the push destination is a <b>branch</b> (<b>refs/heads/*</b>): only fast-forward updates are allowed, which means the destination must be an ancestor of the source commit. The source must be a commit.</p>

<p>2.If the push destination is a <b>tag</b> (<b>refs/tags/*</b>): all updates will be rejected. The source can be any object.</p>

<p>3.If the push destination is not a branch or tag:</p>
<p>•If the source is a tree or blob object, any updates will be rejected</p>

<p>•If the source is a tag or commit object, any fast-forward update is allowed, even in cases where what’s being fast-forwarded is not a commit, but a tag object which happens to point to a new commit which is a fast-forward of the commit the last tag (or commit) it’s replacing. Replacing a tag with an entirely different tag is also allowed, if it points to the same commit, as well as pushing a peeled tag, i.e. pushing the commit that existing tag object points to, or a new tag object which an existing commit points to.</p> <p>You can override these rules by passing <b>--force</b> or by adding the optional leading <b>+</b> to a refspec. The only exceptions are that no amount of forcing will make a branch accept a non-commit object, and forcing won’t make the remote repository accept a push that it’s configured to deny.</p>
<p>Hooks and configuration can also override or amend these rules, see e.g. <b>receive.denyNonFastForwards</b> and <b>receive.denyDeletes</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) and <b>pre-receive</b> and <b>update</b> in <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p> <h2>NOTE ABOUT FAST-FORWARDS</h2>
<p>When an update changes a branch (or more in general, a ref) that used to point at commit A to point at another commit B, it is called a fast-forward update if and only if B is a descendant of A.</p>
<p>In a fast-forward update from A to B, the set of commits that the original commit A built on top of is a subset of the commits the new commit B builds on top of. Hence, it does not lose any history.</p>
<p>In contrast, a non-fast-forward update will lose history. For example, suppose you and somebody else started at the same commit X, and you built a history leading to commit B while the other person built a history leading to commit A. The history looks like this:</p>
 <pre>      B
     /
 ---X---A</pre> 
<p>Further suppose that the other person already pushed changes leading to A back to the original repository from which you two obtained the original commit X.</p>
<p>The push done by the other person updated the branch that used to point at commit X to point at commit A. It is a fast-forward.</p>
<p>But if you try to push, you will attempt to update the branch (that now points at A) with commit B. This does <i>not</i> fast-forward. If you did so, the changes introduced by commit A will be lost, because everybody will now start building on top of B.</p>
<p>The command by default does not allow an update that is not a fast-forward to prevent such loss of history.</p>
<p>If you do not want to lose your work (history from X to B) or the work by the other person (history from X to A), you would need to first fetch the history from the repository, create a history that contains changes done by both parties, and push the result back.</p>
<p>You can perform &quot;git pull&quot;, resolve potential conflicts, and &quot;git push&quot; the result. A &quot;git pull&quot; will create a merge commit C between commits A and B.</p>
 <pre>      B---C
     /   /
 ---X---A</pre> 
<p>Updating A with the resulting merge commit will fast-forward and your push will be accepted.</p>
<p>Alternatively, you can rebase your change between X and B on top of A, with <b>git</b> <b>pull</b> <b>--rebase</b>, and push the result back. The rebase will create a new commit D that builds the change between X and B on top of A.</p>
 <pre>      B   D
     /   /
 ---X---A</pre> 
<p>Again, updating A with this commit will fast-forward and your push will be accepted.</p>
<p>There is another common situation where you may encounter non-fast-forward rejection when you try to push, and it is possible even when you are pushing into a repository nobody else pushes into. After you push commit A yourself (in the first picture in this section), replace it with <b>git</b> <b>commit</b> <b>--amend</b> to produce commit B, and you try to push it out, because forgot that you have pushed A out already. In such a case, and only if you are certain that nobody in the meantime fetched your earlier commit A (and started building on top of it), you can run <b>git</b> <b>push</b> <b>--force</b> to overwrite it. In other words, <b>git</b> <b>push</b> <b>--force</b> is a method reserved for a case where you do mean to lose history.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>push</b></p>
<p>Works like <b>git</b> <b>push</b> <i>&lt;remote&gt;</i>, where &lt;remote&gt; is the current branch’s remote (or <b>origin</b>, if no remote is configured for the current branch).</p>
<p><b>git</b> <b>push</b> <b>origin</b></p>
<p>Without additional configuration, pushes the current branch to the configured upstream (<b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> configuration variable) if it has the same name as the current branch, and errors out without pushing otherwise.</p><p>The default behavior of this command when no <i>&lt;refspec&gt;</i> is given can be configured by setting the <b>push</b> option of the remote, or the <b>push.default</b> configuration variable.</p>
<p>For example, to default to pushing only the current branch to <b>origin</b> use <b>git</b> <b>config</b> <b>remote.origin.push</b> <b>HEAD</b>. Any valid <i>&lt;refspec&gt;</i> (like the ones in the examples below) can be configured as the default for <b>git</b> <b>push</b> <b>origin</b>.</p> <p><b>git</b> <b>push</b> <b>origin</b> <b>:</b></p>
<p>Push &quot;matching&quot; branches to <b>origin</b>. See <i>&lt;refspec&gt;</i> in the OPTIONS section above for a description of &quot;matching&quot; branches.</p>
<p><b>git</b> <b>push</b> <b>origin</b> <b>master</b></p>
<p>Find a ref that matches <b>master</b> in the source repository (most likely, it would find <b>refs/heads/master</b>), and update the same ref (e.g. <b>refs/heads/master</b>) in <b>origin</b> repository with it. If <b>master</b> did not exist remotely, it would be created.</p>
<p><b>git</b> <b>push</b> <b>origin</b> <b>HEAD</b></p>
<p>A handy way to push the current branch to the same name on the remote.</p>
<p><b>git</b> <b>push</b> <b>mothership</b> <b>master:satellite/master</b> <b>dev:satellite/dev</b></p>
<p>Use the source ref that matches <b>master</b> (e.g. <b>refs/heads/master</b>) to update the ref that matches <b>satellite/master</b> (most probably <b>refs/remotes/satellite/master</b>) in the <b>mothership</b> repository; do the same for <b>dev</b> and <b>satellite/dev</b>.</p><p>See the section describing <i>&lt;refspec&gt;</i>... above for a discussion of the matching semantics.</p>
<p>This is to emulate <b>git</b> <b>fetch</b> run on the <b>mothership</b> using <b>git</b> <b>push</b> that is run in the opposite direction in order to integrate the work done on <b>satellite</b>, and is often necessary when you can only make connection in one way (i.e. satellite can ssh into mothership but mothership cannot initiate connection to satellite because the latter is behind a firewall or does not run sshd).</p>
<p>After running this <b>git</b> <b>push</b> on the <b>satellite</b> machine, you would ssh into the <b>mothership</b> and run <b>git</b> <b>merge</b> there to complete the emulation of <b>git</b> <b>pull</b> that were run on <b>mothership</b> to pull changes made on <b>satellite</b>.</p> <p><b>git</b> <b>push</b> <b>origin</b> <b>HEAD:master</b></p>
<p>Push the current branch to the remote ref matching <b>master</b> in the <b>origin</b> repository. This form is convenient to push the current branch without thinking about its local name.</p>
<p><b>git</b> <b>push</b> <b>origin</b> <b>master:refs/heads/experimental</b></p>
<p>Create the branch <b>experimental</b> in the <b>origin</b> repository by copying the current <b>master</b> branch. This form is only needed to create a new branch or tag in the remote repository when the local name and the remote name are different; otherwise, the ref name on its own will work.</p>
<p><b>git</b> <b>push</b> <b>origin</b> <b>:experimental</b></p>
<p>Find a ref that matches <b>experimental</b> in the <b>origin</b> repository (e.g. <b>refs/heads/experimental</b>), and delete it.</p>
<p><b>git</b> <b>push</b> <b>origin</b> <b>+dev:master</b></p>
<p>Update the origin repository’s master branch with the dev branch, allowing non-fast-forward updates. <b>This can leave unreferenced commits dangling in the origin repository.</b> Consider the following situation, where a fast-forward is not possible:</p> <pre>            o---o---o---A---B  origin/master
                     \
                      X---Y---Z  dev</pre> <p>The above command would change the origin repository to</p>
 <pre>                      A---B  (unnamed branch)
                     /
            o---o---o---X---Y---Z  master</pre> <p>Commits A and B would no longer belong to a branch with a symbolic name, and so would be unreachable. As such, these commits would be removed by a <b>git</b> <b>gc</b> command on the origin repository.</p> <h2>SECURITY</h2>
<p>The fetch and push protocols are not designed to prevent one side from stealing data from the other repository that was not intended to be shared. If you have private data that you need to protect from a malicious peer, your best option is to store it in another repository. This applies to both clients and servers. In particular, namespaces on a server are not effective for read access control; you should only grant read access to a namespace to clients that you would trust with read access to the entire repository.</p>
<p>The known attack vectors are as follows:</p>

<p>1.The victim sends &quot;have&quot; lines advertising the IDs of objects it has that are not explicitly intended to be shared but can be used to optimize the transfer if the peer also has them. The attacker chooses an object ID X to steal and sends a ref to X, but isn’t required to send the content of X because the victim already has it. Now the victim believes that the attacker has X, and it sends the content of X back to the attacker later. (This attack is most straightforward for a client to perform on a server, by creating a ref to X in the namespace the client has access to and then fetching it. The most likely way for a server to perform it on a client is to &quot;merge&quot; X into a public branch and hope that the user does additional work on this branch and pushes it back to the server without noticing the merge.)</p>

<p>2.As in #1, the attacker chooses an object ID X to steal. The victim sends an object Y that the attacker already has, and the attacker falsely claims to have X and not Y, so the victim sends Y as a delta against X. The delta reveals regions of X that are similar to Y to the attacker.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>push.autoSetupRemote</b></p>
<p>If set to <b>true</b> assume <b>--set-upstream</b> on default push when no upstream tracking exists for the current branch; this option takes effect with <b>push.default</b> options <b>simple</b>, <b>upstream</b>, and <b>current</b>. It is useful if by default you want new branches to be pushed to the default remote (like the behavior of <b>push.default=current</b>) and you also want the upstream tracking to be set. Workflows most likely to benefit from this option are <b>simple</b> central workflows where all branches are expected to have the same name on the remote.</p>
<p><b>push.default</b></p>
<p>Defines the action <b>git</b> <b>push</b> should take if no refspec is given (whether from the command-line, config, or elsewhere). Different values are well-suited for specific workflows; for instance, in a purely central workflow (i.e. the fetch source is equal to the push destination), <b>upstream</b> is probably what you want. Possible values are:</p><p><b>nothing</b></p>
<p>do not push anything (error out) unless a refspec is given. This is primarily meant for people who want to avoid mistakes by always being explicit.</p>
<p><b>current</b></p>
<p>push the current branch to update a branch with the same name on the receiving end. Works in both central and non-central workflows.</p>
<p><b>upstream</b></p>
<p>push the current branch back to the branch whose changes are usually integrated into the current branch (which is called <b>@</b>{upstream}). This mode only makes sense if you are pushing to the same repository you would normally pull from (i.e. central workflow).</p>
<p><b>tracking</b></p>
<p>this is a deprecated synonym for <b>upstream</b>.</p>
<p><b>simple</b></p>
<p>push the current branch with the same name on the remote.</p><p>This mode requires that the remote repository to be pushed to is known. When pushing back to the same remote you pull from, the current branch must also have an upstream tracking branch with the same name.</p>
<p>This mode is the default since Git 2.0, and is the safest option suited for beginners.</p> <p><b>matching</b></p>
<p>push all branches having the same name on both ends. This makes the repository you are pushing to remember the set of branches that will be pushed out (e.g. if you always push <b>maint</b> and <b>master</b> there and no other branches, the repository you push to will have these two branches, and your local <b>maint</b> and <b>master</b> will be pushed there).</p><p>To use this mode effectively, you have to make sure <i>all</i> the branches you would push out are ready to be pushed out before running <b>git</b> <b>push</b>, as the whole point of this mode is to allow you to push all of the branches in one go. If you usually finish work on only one branch and push out the result, while other branches are unfinished, this mode is not for you. Also this mode is not suitable for pushing into a shared central repository, as other people may add new branches there, or update the tip of existing branches outside your control.</p>
<p>This used to be the default, but not since Git 2.0 (<b>simple</b> is the new default).</p> <p><b>push.followTags</b></p>
<p>If set to true, enable <b>--follow-tags</b> option by default. You may override this configuration at time of push by specifying <b>--no-follow-tags</b>.</p>
<p><b>push.gpgSign</b></p>
<p>May be set to a boolean value, or the string <b>if-asked</b>. A true value causes all pushes to be GPG signed, as if <b>--signed</b> is passed to <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1). The string <b>if-asked</b> causes pushes to be signed if the server supports it, as if <b>--signed=if-asked</b> is passed to <b>git</b> <b>push</b>. A false value may override a value from a lower-priority config file. An explicit command-line flag always overrides this config option.</p>
<p><b>push.pushOption</b></p>
<p>When no <b>--push-option=</b><i>&lt;option&gt;</i> argument is given from the command line, <b>git</b> <b>push</b> behaves as if each <i>&lt;option&gt;</i> of this variable is given as <b>--push-option=</b><i>&lt;option&gt;</i>.</p><p>This is a multi-valued variable, and an empty value can be used in a higher priority configuration file (e.g. <b>.git/config</b> in a repository) to clear the values inherited from a lower priority configuration files (e.g. <b>$HOME/.gitconfig</b>).</p>
 <pre>Example:
/etc/gitconfig
  push.pushoption = a
  push.pushoption = b
~/.gitconfig
  push.pushoption = c
repo/.git/config
  push.pushoption =
  push.pushoption = b
This will result in only b (a and c are cleared).</pre>  <p><b>push.recurseSubmodules</b></p>
<p>May be <b>check</b>, <b>on-demand</b>, <b>only</b>, or <b>no</b>, with the same behavior as that of <b>push</b> <b>--recurse-submodules</b>. If not set, <b>no</b> is used by default, unless <b>submodule.recurse</b> is set (in which case a <b>true</b> value means <b>on-demand</b>).</p>
<p><b>push.useForceIfIncludes</b></p>
<p>If set to <b>true</b>, it is equivalent to specifying <b>--force-if-includes</b> as an option to <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1) in the command line. Adding <b>--no-force-if-includes</b> at the time of push overrides this configuration setting.</p>
<p><b>push.negotiate</b></p>
<p>If set to <b>true</b>, attempt to reduce the size of the packfile sent by rounds of negotiation in which the client and the server attempt to find commits in common. If <b>false</b>, Git will rely solely on the server’s ref advertisement to find commits in common.</p>
<p><b>push.useBitmaps</b></p>
<p>If set to <b>false</b>, disable use of bitmaps for <b>git</b> <b>push</b> even if <b>pack.useBitmaps</b> is <b>true</b>, without preventing other git operations from using bitmaps. Default is <b>true</b>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
