---

title: "stg(1)"
name: "stg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg/"
description: "stg – Manage stacks of patches using the Git content tracker"
---

<p>stg – Manage stacks of patches using the Git content tracker</p> <h2>SYNOPSIS</h2>
<pre><code>stg [OPTIONS] &lt;command&gt; [...]
stg [OPTIONS] &lt;-h|--help&gt;
stg --version</code></pre><h2>DESCRIPTION</h2>
<p>StGit (Stacked Git) is an application that provides a convenient way to maintain a <i>patch stack</i> on top of a Git branch:</p>

<p>•The topmost (most recent) commits of a branch are given names. Such a named commit is called a <i>patch</i>.</p>

<p>•After making changes to the worktree, you can incorporate the changes into an existing patch; this is called <i>refreshing</i>. You may refresh any patch, not just the topmost one.</p>

<p>•You can <i>pop</i> a patch: temporarily putting it aside, so that the patch below it becomes the topmost patch. Later you may <i>push</i> it onto the stack again. Pushing and popping can be used to reorder patches.</p>

<p>•You can easily <i>rebase</i> your patch stack on top of any other Git commit. (The <i>base</i> of a patch stack is the most recent Git commit that is not an StGit patch.) For example, if you started making patches on top of someone else’s branch, and that person publishes an updated branch, you can take all your patches and apply them on top of the updated branch.</p>

<p>•As you would expect, changing what is below a patch can cause that patch to no longer apply cleanly — this can occur when you reorder patches, rebase patches, or refresh a non-topmost patch. StGit uses Git’s rename-aware three-way merge capability to automatically fix up what it can; if it still fails, it lets you manually resolve the conflict just like you would resolve a merge conflict in Git.</p>

<p>•The patch stack is just some extra metadata attached to regular Git commits, so you can continue to use most Git tools along with StGit.</p> <h3>Typical uses</h3>
<p>Tracking branch</p>
<p>Tracking changes from a remote branch, while maintaining local modifications against that branch, possibly with the intent of sending some patches upstream. You can modify your patch stack as much as you want, and when your patches are finally accepted upstream, the permanent recorded Git history will contain just the final sequence of patches, and not the messy sequence of edits that produced them.</p><p>Commands of interest in this workflow are e.g. rebase and mail.</p> <p>Development branch</p>
<p>Even if you have no &quot;upstream&quot; to send patches to, you can use StGit as a convenient way to modify the recent history of a Git branch. For example, instead of first committing change <i>A</i>, then change <i>B</i>, and then <i>A2</i> to fix <i>A</i> because it wasn’t quite right, you could incorporate the fix directly into <i>A</i>. This way of working results in a much more readable Git history than if you had immortalized every misstep you made on your way to the right solution.</p><p>Commands of interest in this workflow are e.g. uncommit, which can be used to move the patch stack base downwards — i.e., turn Git commits into StGit patches after the fact — and commit, its inverse.</p> <p>For more information, see the <b>tutorial</b>[1].</p> <h3>Specifying patches</h3>
<p>Most StGit commands have patch arguments. Patches in the stack may be specified in a variety of ways. A patch in the current branch may simply referred to by its name, or, alternatively, be located by a relative offset from the topmost patch (e.g. <b>+3</b>), as an absolute index into the stack (e.g. <b>7</b>), or as an offset from the last visible patch (e.g. <b>^1</b>).</p>
<p>Some commands allow you to specify a patch in another branch of the repository; this is done by prefixing the patch name with the branch name and a colon (e.g. <b>otherbranch:thatpatch</b>).</p>
<p>Commands that take multiple patch arguments may be supplied with patch ranges of the form <b>patch1..patchN</b> as an alternative to specifying each patch individually. For example, <b>stg delete p0..p4</b> would be equivalent to <b>stg delete p0 p1 p2 p3 p4</b>. Patch ranges may be open on either or both ends. For example, <b>stg delete ..p2</b> would delete the first applied patch up to and including patch <b>p2</b>. Alternatively, <b>stg delete p2..</b> would delete patch <b>p2</b> up to and including the topmost applied patch. And <b>stg delete ..</b> would delete all applied patches.</p>
<p>The complete syntax for locating patches follows:</p>
<p><i>&lt;patchname&gt;</i>, e.g. <i>patch</i></p>
<p>The name of a patch.</p>
<p><i>@</i></p>
<p>Refers to the topmost applied patch, or the base of the stack if no patches are applied.</p>
<p><i>[&lt;patchname&gt;]~[&lt;n&gt;]</i>, e.g. <i>~2</i>, <i>patch~</i>, <i>patch~3</i></p>
<p>The &lt;n&gt;th previous patch from the named patch. If &lt;patchname&gt; is not supplied, <i>@</i> is implied. A single <i>~</i> represents the first previous patch. Multiple <i>~</i> may be specified, e.g. <i>patch~~~</i> is the same as <i>patch~3</i>. This is similar to git’s revision syntax where <i>&lt;rev&gt;~[&lt;n&gt;]</i> means the &lt;n&gt;th ancestor commit from &lt;rev&gt; following first parents.</p>
<p><i>[&lt;patchname&gt;]+[&lt;n&gt;]</i>, e.g. <i>+</i>, <i>+3</i>, <i>patch+</i>, <i>patch+3</i></p>
<p>The &lt;n&gt;th next patch from the named patch. If &lt;patchname&gt; is not supplied, <i>@</i> is implied. A single <i>+</i> represents the next patch in the series. Multiple <i>+</i> may be specified, e.g. <i>patch+++</i> is the same as <i>patch+3</i>.</p>
<p><i>-[&lt;n&gt;]</i>, e.g. <i>-3</i>, <i>-</i></p>
<p>References the &lt;n&gt;th previously applied patch. This is similar to <i>~&lt;n&gt;</i>, except it is only valid without a patch name prefix. Note that certain commands with other options taking numeric values may require escaping <i>-</i> with <i>\-</i>, e.g. <i>\-10</i>.</p>
<p><i>&lt;n&gt;</i>, e.g. <i>3</i></p>
<p>The patch at absolute index &lt;n&gt; in the stack. This is a zero-based index, so <i>0</i> refers to the bottommost patch in the stack.</p>
<p><i>^[&lt;n&gt;]</i>, e.g. <i>^</i>, <i>^3</i></p>
<p>The patch at offset &lt;n&gt; from the last visible patch in the stack. This is a zero-based offset, so <i>^0</i> refers to the last visible patch in the stack, which is equivalent to just <i>^</i>. Negative values of &lt;n&gt; are allowed and refer to hidden patches which are after the last visible patch in the stack.</p>
<p><i>{base}+[&lt;n&gt;]</i>, e.g. <i>{base}+</i>, <i>{base}+3</i></p>
<p>The patch at offset &lt;n&gt; from the stack’s base commit. Since the stack base is not a commit, a positive offset is required.</p>
<p>Take note that numeric patch locations of the form <i>&lt;n&gt;</i>, <i>-&lt;n&gt;</i>, and <i>+&lt;n&gt;</i>, e.g. <i>3</i>, <i>-3</i>, or <i>+3</i> are also valid patch names. I.e. it is possible (but not recommended) to name a patch, for example, &quot;-3&quot;. In the case where a patch name could also be interpreted as a numeric index or offset, the literal patch name will take precidence when resolving the patch location.</p> <h3>Specifying commits</h3>
<p>Some StGit commands take Git commits as arguments. StGit accepts all revision specifications that Git does (see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)); and additionally, the patch specifiers from above. The usual Git modifiers, including ^, are also allowed; e.g. <b>some-branch:a-patch^^</b> refers to the grandparent of the commit that is patch <b>a-patch</b> on branch <b>some-branch</b>.</p>
<p>If you need to pass a given StGit reference to a Git command, <b><a href="/docs/linux/man/1-stg-id/">stg-id</a></b>(1) will convert it to a Git commit id for you.</p> <h2>OPTIONS</h2>
<p>The following generic option flags are available. Additional options are available for (and documented with) the different subcommands.</p>
<p>--version</p>
<p>Print version information</p>
<p>--help</p>
<p>Print help information.</p>
<p>-C</p>
<p>Run as if stg was started in <i>&lt;path&gt;</i> instead of the current working directory. When multiple <b>-C</b> options are given, each subsequent non-absolute <b>-C &lt;path&gt;</b> is interpreted relative to the preceding <b>-C &lt;path&gt;</b>.</p><p>This option affects arguments that expect path names or path specs in that their interpretations of the path names would be made relative to the working directory caused by the <b>-C</b> option.</p> <p>--color &lt;when&gt;</p>
<p>Specify when to colorize the output.</p><p><b>auto</b> (the default) enables colored output only when outputting to a terminal or TTY. The <b>NO_COLOR</b> environment variable is respected.</p>
<p><b>always</b> and <b>never</b> unconditionlly enable/disable colored output, respectively.</p>
<p><b>ansi</b> forces color to be output using ANSI escape sequences, even in a Windows console.</p> <h2>STGIT COMMANDS</h2>
<p>We divide StGit commands in thematic groups, according to the primary type of object they create or change.</p>
<p>Here is a short description of each command. A more detailed description is available in individual command manpages. Those manpages are named <i>stg-&lt;command&gt;(1)</i>.</p> <h3>Patch Inspection</h3>
<p><b><a href="/docs/linux/man/1-stg-diff/">stg-diff</a></b>(1)</p>
<p>Show a diff</p>
<p><b><a href="/docs/linux/man/1-stg-files/">stg-files</a></b>(1)</p>
<p>Show files modified by a patch</p>
<p><b><a href="/docs/linux/man/1-stg-id/">stg-id</a></b>(1)</p>
<p>Print git hash of a StGit revision</p>
<p><b><a href="/docs/linux/man/1-stg-log/">stg-log</a></b>(1)</p>
<p>Display or optionally clear the stack changelog</p>
<p><b>stg-name</b>(1)</p>
<p>Print patch name of a StGit revision</p>
<p><b><a href="/docs/linux/man/1-stg-show/">stg-show</a></b>(1)</p>
<p>Show patch commits</p> <h3>Patch Manipulation</h3>
<p><b><a href="/docs/linux/man/1-stg-edit/">stg-edit</a></b>(1)</p>
<p>Edit a patch</p>
<p><b><a href="/docs/linux/man/1-stg-fold/">stg-fold</a></b>(1)</p>
<p>Fold diff file into the current patch</p>
<p><b><a href="/docs/linux/man/1-stg-new/">stg-new</a></b>(1)</p>
<p>Create a new patch at top of the stack</p>
<p><b><a href="/docs/linux/man/1-stg-refresh/">stg-refresh</a></b>(1)</p>
<p>Incorporate worktree changes into current patch</p>
<p><b><a href="/docs/linux/man/1-stg-rename/">stg-rename</a></b>(1)</p>
<p>Rename a patch</p>
<p><b>stg-spill</b>(1)</p>
<p>Spill changes from the topmost patch</p>
<p><b><a href="/docs/linux/man/1-stg-sync/">stg-sync</a></b>(1)</p>
<p>Synchronize patches with a branch or a series</p> <h3>Stack Inspection</h3>
<p><b>stg-email</b>(1)</p>
<p>Format and send patches as email</p>
<p><b><a href="/docs/linux/man/1-stg-export/">stg-export</a></b>(1)</p>
<p>Export patches to a directory</p>
<p><b><a href="/docs/linux/man/1-stg-next/">stg-next</a></b>(1)</p>
<p>Print the name of the next patch</p>
<p><b><a href="/docs/linux/man/1-stg-patches/">stg-patches</a></b>(1)</p>
<p>Show patches that modify files</p>
<p><b><a href="/docs/linux/man/1-stg-prev/">stg-prev</a></b>(1)</p>
<p>Print the name of the previous patch</p>
<p><b><a href="/docs/linux/man/1-stg-series/">stg-series</a></b>(1)</p>
<p>Display the patch series</p>
<p><b><a href="/docs/linux/man/1-stg-top/">stg-top</a></b>(1)</p>
<p>Print the name of the top patch</p> <h3>Stack Manipulation</h3>
<p><b><a href="/docs/linux/man/1-stg-branch/">stg-branch</a></b>(1)</p>
<p>Branch operations: switch, list, create, rename, delete, ...</p>
<p><b><a href="/docs/linux/man/1-stg-clean/">stg-clean</a></b>(1)</p>
<p>Delete empty patches from the series</p>
<p><b><a href="/docs/linux/man/1-stg-commit/">stg-commit</a></b>(1)</p>
<p>Finalize patches to the stack base</p>
<p><b><a href="/docs/linux/man/1-stg-delete/">stg-delete</a></b>(1)</p>
<p>Delete patches</p>
<p><b><a href="/docs/linux/man/1-stg-float/">stg-float</a></b>(1)</p>
<p>Push patches to the top, even if applied</p>
<p><b><a href="/docs/linux/man/1-stg-goto/">stg-goto</a></b>(1)</p>
<p>Go to patch by pushing or popping as necessary</p>
<p><b><a href="/docs/linux/man/1-stg-hide/">stg-hide</a></b>(1)</p>
<p>Hide patches in the series</p>
<p><b><a href="/docs/linux/man/1-stg-import/">stg-import</a></b>(1)</p>
<p>Import patches to stack</p>
<p><b><a href="/docs/linux/man/1-stg-init/">stg-init</a></b>(1)</p>
<p>Initialize a StGit stack on a branch</p>
<p><b><a href="/docs/linux/man/1-stg-pick/">stg-pick</a></b>(1)</p>
<p>Import a patch from another branch or a commit object</p>
<p><b><a href="/docs/linux/man/1-stg-pop/">stg-pop</a></b>(1)</p>
<p>Pop (unapply) one or more applied patches</p>
<p><b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1)</p>
<p>Pull changes from a remote repository</p>
<p><b><a href="/docs/linux/man/1-stg-push/">stg-push</a></b>(1)</p>
<p>Push (apply) one or more unapplied patches</p>
<p><b><a href="/docs/linux/man/1-stg-rebase/">stg-rebase</a></b>(1)</p>
<p>Move the stack base to another point in history</p>
<p><b><a href="/docs/linux/man/1-stg-redo/">stg-redo</a></b>(1)</p>
<p>Undo the last undo operation</p>
<p><b><a href="/docs/linux/man/1-stg-repair/">stg-repair</a></b>(1)</p>
<p>Repair stack after branch is modified with git commands</p>
<p><b><a href="/docs/linux/man/1-stg-reset/">stg-reset</a></b>(1)</p>
<p>Reset the patch stack to an earlier state</p>
<p><b><a href="/docs/linux/man/1-stg-sink/">stg-sink</a></b>(1)</p>
<p>Move patches deeper in the stack</p>
<p><b><a href="/docs/linux/man/1-stg-squash/">stg-squash</a></b>(1)</p>
<p>Squash two or more patches into one</p>
<p><b><a href="/docs/linux/man/1-stg-uncommit/">stg-uncommit</a></b>(1)</p>
<p>Convert regular Git commits into StGit patches</p>
<p><b><a href="/docs/linux/man/1-stg-undo/">stg-undo</a></b>(1)</p>
<p>Undo the last command</p>
<p><b><a href="/docs/linux/man/1-stg-unhide/">stg-unhide</a></b>(1)</p>
<p>Unhide hidden patches</p> <h3>Administration</h3>
<p><b>stg-completion</b>(1)</p>
<p>Support for shell completions</p>
<p><b>stg-help</b>(1)</p>
<p>Print this message or the help of the given subcommand(s)</p>
<p><b>stg-version</b>(1)</p>
<p>Print version information and exit</p> <h2>CONFIGURATION MECHANISM</h2>
<p>StGit uses the same configuration mechanism as Git. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details.</p> <h3>Variables</h3>
<p>branch.&lt;name&gt;.stgit.autostash, branch.&lt;name&gt;.stgit.fetchcmd, branch.&lt;name&gt;.stgit.pull-policy, branch.&lt;name&gt;.stgit.pullcmd, branch.&lt;name&gt;.stgit.rebasecmd</p>
<p>Branch-specific configuration values. These take precedence over the corresponding non-branch specific configuration values (see below).</p>
<p>branch.&lt;name&gt;.stgit.parentbranch</p>
<p>Specifies the parent branch of a branch with a StGit stack. This value is set by <b><a href="/docs/linux/man/1-stg-branch/">stg-branch</a></b>(1) when creating or cloning branches, and not typically set by the user. The parent branch is used by <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) when <i>stgit.pull-policy</i> is either <i>rebase</i> or <i>fetch-rebase</i> to determine the target of the rebase.</p>
<p>stgit.alias.*</p>
<p>Command aliases for <i>stg</i>. For example, after defining <b>stgit.alias.list = series -d</b>, running <b>stg list</b> is equivalent to <b>stg series -d</b>. Arguments are split by spaces and the usual shell quoting and escaping is supported. A quote pair or backslash may be used to quote them.</p><p>If the alias expansion is prefixed with an exclamation point (<b>!</b>), it will be treated as a shell command. For example, defining <b>stgit.alias.outgoing = !git log @{u}</b>, running <b>stg outgoing</b> is equivalent to running the shell command <b>git log @{u}</b>. Note that shell commands will be executed from the top-level directory of the working tree, which may not necessarily be the current directory. <b>GIT_PREFIX</b> is set as returned by running <b>git rev-parse --show-prefix</b> from the original current directory. See <b><a href="/docs/linux/man/1-git-rev-parse/">git-rev-parse</a></b>(1).</p>
<p>Aliases that would hide existing StGit commands are ignored.</p> <p>stgit.autoimerge</p>
<p>When set to <i>true</i>, if conflicts occur when pushing a patch, <b><a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a></b>(1) is automatically run to attempt to resolve the conflicts.</p>
<p>stgit.autosign</p>
<p>Automatically add signoff trailer to commit messages for new patches created with <b><a href="/docs/linux/man/1-stg-new/">stg-new</a></b>(1) or lingstg:import[]. The value of this configuration variable will be used as the key of the trailer and therefore should be set to something like <i>Signed-off-by</i>.</p>
<p>stgit.autostash</p>
<p>When running <b><a href="/docs/linux/man/1-stg-rebase/">stg-rebase</a></b>(1), if any modified files are found in the working tree, a temporary stash is created with <b><a href="/docs/linux/man/1-git-stash/">git-stash</a></b>(1) before the operation begins and is applied after the operation completes.</p>
<p>stgit.diff-opts</p>
<p>Options to pass-through to <b>git diff-tree</b> for <b><a href="/docs/linux/man/1-stg-diff/">stg-diff</a></b>(1), <b><a href="/docs/linux/man/1-stg-export/">stg-export</a></b>(1), <b><a href="/docs/linux/man/1-stg-patches/">stg-patches</a></b>(1), and <b><a href="/docs/linux/man/1-stg-show/">stg-show</a></b>(1). Multiple space-separated options may be specified. See <b><a href="/docs/linux/man/1-git-diff-tree/">git-diff-tree</a></b>(1) for information about the various available options.</p>
<p>stgit.edit.verbose</p>
<p>When set to <i>true</i>, the patch’s diff will be shown when interactively editing a patch description with, for example, <b><a href="/docs/linux/man/1-stg-edit/">stg-edit</a></b>(1).</p>
<p>stgit.editor</p>
<p>Commands such as <b><a href="/docs/linux/man/1-stg-edit/">stg-edit</a></b>(1) and <b><a href="/docs/linux/man/1-stg-new/">stg-new</a></b>(1) open an editor to edit the patch description and commit message. The editor set by this variable is launched when the <i>GIT_EDITOR</i> environment variable is not set. This variable takes precedence over the <b>core.editor</b> configuration variable as well as the <i>VISUAL</i> and <i>EDITOR</i> environment variables.</p>
<p>stgit.fetchcmd</p>
<p>The command specified by this variable will be run by <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) to fetch from the remote repository when <i>stgit.pull-policy</i> is <i>fetch-rebase</i>. When not set, the default command is <b>git fetch</b>.</p>
<p>stgit.gpgsign</p>
<p>A boolean to specify whether StGit stack metadata commits should be GPG signed.</p><p>N.B. Set <i>commit.gpgsign</i> to determine whether patch commits themselves are GPG signed. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more information about <i>commit.gpgsign</i>.</p> <p>stgit.import.message-id</p>
<p>When set to <i>true</i>, create <i>Message-ID:</i> trailer in the patch description of patches imported from email using <b><a href="/docs/linux/man/1-stg-import/">stg-import</a></b>(1).</p>
<p>stgit.keepoptimized</p>
<p>When set to <i>true</i>, after pulling changes with <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1), the repository’s object database will be optimized by running <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1).</p>
<p>stgit.namelength</p>
<p>An integer used to determine the maximum length, in characters, of automatically generated patch names. The default value is <i>30</i>. This option does not affect user-specified patch names. Setting to a value less than or equal to <i>0</i> will allow automatically generated patch names of unlimited length.</p><p>Automatically generated patch names are truncated at word boundaries less than or equal to the value of <i>stgit.namelength</i>. As a result, patch names will typically not be truncated at exactly this number of characters. It is also possible for automatically generated patch names to be longer than this value if a work boundary cannot be found within this bound, or if additional characters need to be added to the patch name to make it unique.</p> <p>stgit.pick.expose-format</p>
<p>Format of the commit message for patches picked using the <i>--expose</i> option with <b><a href="/docs/linux/man/1-stg-pick/">stg-pick</a></b>(1). The value of this option is as may be specified to the <i>--pretty</i> option of <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1). The default is <i>format:%B%n(imported from commit %H)</i>.</p>
<p>stgit.pull-policy</p>
<p>Policy used by <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) for pulling changes from a remote repository. Valid values include:</p>
<p>•<b>pull</b>, the default, uses <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) or <i>stgit.pullcmd</i>, if set, to pull changes from the remote repository.</p>

<p>•<b>rebase</b> uses <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1) or <i>stgit.rebasecmd</i>, if set, to rebase the patch stack before reapplying patches.</p>

<p>•<b>fetch-rebase</b> first fetches commits from the remote repository using <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) or <i>stgit.fetchcmd</i>, if set, before performing the rebase as described above.</p> <p>stgit.pullcmd</p>
<p>The command to be run by <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) to pull changes from the remote repository when <i>stgit.pull-policy</i> is <i>pull</i> (the default). The default value is <b>git pull</b>.</p>
<p>stgit.push.allow-conflicts</p>
<p>A boolean to specify whether <b><a href="/docs/linux/man/1-stg-push/">stg-push</a></b>(1) and other commands that push patches will push patches that may result in merge conflicts. The default is <i>true</i>, which means that a patch with conflicts will be pushed and if the conflicts cannot be automatically resolved, the operation will stop and with the conflicts left to be resolved manually.</p><p>When set to <i>false</i>, a patch that would have merge conflicts will not be pushed, thus leaving the stack on the last patch that could be pushed without conflicts.</p>
<p>This configuration variable may be overridden on the command line with either <b>--conflicts[=allow]</b> or <b>--conflicts=disallow</b>.</p>
<p>N.B.: <i>stgit.autoimerge</i> only has an affect when push conflicts are allowed.</p> <p>stgit.rebasecmd</p>
<p>The command to be run by <b><a href="/docs/linux/man/1-stg-pull/">stg-pull</a></b>(1) to set the new stack base when <i>stgit.pull-policy</i> is either <i>rebase</i> or <i>fetch-rebase</i>. The default is <b>git reset --hard</b>.</p>
<p>stgit.refreshsubmodules</p>
<p>A boolean to specify whether <b><a href="/docs/linux/man/1-stg-refresh/">stg-refresh</a></b>(1) includes submodules in patch content. This value may be overridden by the <i>--submodules</i> or <i>--no-submodules</i> option to <b><a href="/docs/linux/man/1-stg-refresh/">stg-refresh</a></b>(1). By default, submodule content is not included in patch content.</p>
<p>stgit.shortnr</p>
<p>The number of patches listed by <b><a href="/docs/linux/man/1-stg-series/">stg-series</a></b>(1) when the <i>-s</i>/<i>--short</i> option is specified. Defaults to <i>5</i>.</p> <h2>TEMPLATES</h2>
<p>A number of StGit commands make use of template files to provide useful default texts to be edited by the user. These <b>&lt;name&gt;.tmpl</b> template files are searched in the following directories:</p>

<p>1.<b>$GITDIR/</b> (in practice, the <b>.git/</b> directory in your repository)</p>

<p>2.<b>$XDG_CONFIG_HOME/stgit/templates/</b></p>

<p>3.<b>$HOME/.stgit/templates/</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>tutorial</dd>
</dl>
<p>https://stacked-git.github.io/guides/tutorial</p>
