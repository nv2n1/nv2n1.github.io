---

title: "git-pull(1)"
name: "git-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pull/"
description: "git-pull – Fetch from and integrate with another repository or a local branch"
---

<p>git-pull – Fetch from and integrate with another repository or a local branch</p> <h2>SYNOPSIS</h2>
<pre><code>git pull [&lt;options&gt;] [&lt;repository&gt; [&lt;refspec&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p>Integrate changes from a remote repository into the current branch.</p>
<p>First, <b>git</b> <b>pull</b> runs <b>git</b> <b>fetch</b> with the same arguments (excluding merge options) to fetch remote branch(es). Then it decides which remote branch to integrate: if you run <b>git</b> <b>pull</b> with no arguments this defaults to the upstream for the current branch. Then it integrates that branch into the current branch.</p>
<p>There are 4 main options for integrating the remote branch:</p>

<p>1.<b>git</b> <b>pull</b> <b>--ff-only</b> will only do &quot;fast-forward&quot; updates: it fails if your local branch has diverged from the remote branch. This is the default.</p>

<p>2.<b>git</b> <b>pull</b> <b>--rebase</b> runs <b>git</b> <b>rebase</b></p>

<p>3.<b>git</b> <b>pull</b> <b>--no-rebase</b> runs <b>git</b> <b>merge</b>.</p>

<p>4.<b>git</b> <b>pull</b> <b>--squash</b> runs <b>git</b> <b>merge</b> <b>--squash</b></p>
<p>You can also set the configuration options <b>pull.rebase</b>, <b>pull.squash</b>, or <b>pull.ff</b> with your preferred behaviour.</p>
<p>If there’s a merge conflict during the merge or rebase that you don’t want to handle, you can safely abort it with <b>git</b> <b>merge</b> <b>--abort</b> or <b>git</b> <b>rebase</b> <b>--abort</b>.</p> <h2>OPTIONS</h2>
<p><i>&lt;repository&gt;</i></p>
<p>The &quot;remote&quot; repository to pull from. This can be either a URL (see the section GIT URLS below) or the name of a remote (see the section REMOTES below).</p><p>Defaults to the configured upstream for the current branch, or <b>origin</b>. See UPSTREAM BRANCHES below for more on how to configure upstreams.</p> <p><i>&lt;refspec&gt;</i></p>
<p>Which branch or other reference(s) to fetch and integrate into the current branch, for example <b>main</b> in <b>git</b> <b>pull</b> <b>origin</b> <b>main</b>. Defaults to the configured upstream for the current branch.</p><p>This can be a branch, tag, or other collection of reference(s). See <i>&lt;refspec&gt;</i> below under &quot;Options related to fetching&quot; for the full syntax, and DEFAULT BEHAVIOUR below for how <b>git</b> <b>pull</b> uses this argument to determine which remote branch to integrate.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>This is passed to both underlying git-fetch to squelch reporting of during transfer, and underlying git-merge to squelch output during merging.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Pass <b>--verbose</b> to git-fetch and git-merge.</p>
<p><b>--recurse-submodules</b>[<b>=</b>(<b>yes</b>|<b>on-demand</b>|<b>no</b>)], <b>--no-recurse-submodules</b></p>
<p>This option controls if new commits of populated submodules should be fetched, and if the working trees of active submodules should be updated, too (see <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) and <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5)).</p><p>If the checkout is done via rebase, local submodule commits are rebased as well.</p>
<p>If the update is done via merge, the submodule conflicts are resolved and checked out.</p> <h3>Options related to merging</h3>
<p><b>--commit</b>, <b>--no-commit</b></p>
<p>Perform the merge and commit the result. This option can be used to override <b>--no-commit</b>. Only useful when merging.</p><p>With <b>--no-commit</b> perform the merge and stop just before creating a merge commit, to give the user a chance to inspect and further tweak the merge result before committing.</p>
<p>Note that fast-forward updates do not create a merge commit and therefore there is no way to stop those merges with <b>--no-commit</b>. Thus, if you want to ensure your branch is not changed or updated by the merge command, use <b>--no-ff</b> with <b>--no-commit</b>.</p> <p><b>--edit</b>, <b>-e</b>, <b>--no-edit</b></p>
<p>Invoke an editor before committing successful mechanical merge to further edit the auto-generated merge message, so that the user can explain and justify the merge. The <b>--no-edit</b> option can be used to accept the auto-generated message (this is generally discouraged).</p><p>Older scripts may depend on the historical behaviour of not allowing the user to edit the merge log message. They will see an editor opened when they run <b>git</b> <b>merge</b>. To make it easier to adjust such scripts to the updated behaviour, the environment variable <b>GIT_MERGE_AUTOEDIT</b> can be set to <b>no</b> at the beginning of them.</p> <p><b>--cleanup=</b><i>&lt;mode&gt;</i></p>
<p>This option determines how the merge message will be cleaned up before committing. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more details. In addition, if the <i>&lt;mode&gt;</i> is given a value of <b>scissors</b>, scissors will be appended to <b>MERGE_MSG</b> before being passed on to the commit machinery in the case of a merge conflict.</p>
<p><b>--ff-only</b></p>
<p>Only update to the new history if there is no divergent local history. This is the default when no method for reconciling divergent histories is provided (via the <b>--rebase</b> flags).</p>
<p><b>--ff</b>, <b>--no-ff</b></p>
<p>When merging rather than rebasing, specifies how a merge is handled when the merged-in history is already a descendant of the current history. If merging is requested, <b>--ff</b> is the default unless merging an annotated (and possibly signed) tag that is not stored in its natural place in the <b>refs/tags/</b> hierarchy, in which case <b>--no-ff</b> is assumed.</p><p>With <b>--ff</b>, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant of the current history), create a merge commit.</p>
<p>With <b>--no-ff</b>, create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward.</p> <p><b>-S</b>[<i>&lt;key-id&gt;</i>], <b>--gpg-sign</b>[<b>=</b><i>&lt;key-id&gt;</i>], <b>--no-gpg-sign</b></p>
<p>GPG-sign the resulting merge commit. The <i>&lt;key-id&gt;</i> argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p><b>--log</b>[<b>=</b><i>&lt;n&gt;</i>], <b>--no-log</b></p>
<p>In addition to branch names, populate the log message with one-line descriptions from at most <i>&lt;n&gt;</i> actual commits that are being merged. See also <b><a href="/docs/linux/man/1-git-fmt-merge-msg/">git-fmt-merge-msg</a></b>(1). Only useful when merging.</p><p>With <b>--no-log</b> do not list one-line descriptions from the actual commits being merged.</p> <p><b>--signoff</b>, <b>--no-signoff</b></p>
<p>Add a <b>Signed-off-by</b> trailer by the committer at the end of the commit log message. The meaning of a signoff depends on the project to which you’re committing. For example, it may certify that the committer has the rights to submit the work under the project’s license or agrees to some contributor representation, such as a Developer Certificate of Origin. (See <b>https://developercertificate.org</b> for the one used by the Linux kernel and Git projects.) Consult the documentation or leadership of the project to which you’re contributing to understand how the signoffs are used in that project.</p><p>The <b>--no-signoff</b> option can be used to countermand an earlier <b>--signoff</b> option on the command line.</p>
<p>Git does not (and will not) have a configuration variable to enable the <b>--signoff</b> command line option by default; see the <b>commit.signoff</b> entry in <b><a href="/docs/linux/man/7-gitfaq/">gitfaq</a></b>(7) for more details.</p> <p><b>--stat</b>, <b>-n</b>, <b>--no-stat</b></p>
<p>Show a diffstat at the end of the merge. The diffstat is also controlled by the configuration option merge.stat.</p><p>With <b>-n</b> or <b>--no-stat</b> do not show a diffstat at the end of the merge.</p> <p><b>--compact-summary</b></p>
<p>Show a compact-summary at the end of the merge.</p>
<p><b>--squash</b>, <b>--no-squash</b></p>
<p>Produce the working tree and index state as if a real merge happened (except for the merge information), but do not actually make a commit, move the <b>HEAD</b>, or record <b>$GIT_DIR/MERGE_HEAD</b> (to cause the next <b>git</b> <b>commit</b> command to create a merge commit). This allows you to create a single commit on top of the current branch whose effect is the same as merging another branch (or more in case of an octopus).</p><p>With <b>--no-squash</b> perform the merge and commit the result. This option can be used to override <b>--squash</b>.</p>
<p>With <b>--squash</b>, <b>--commit</b> is not allowed, and will fail.</p>
<p>Only useful when merging.</p> <p><b>--verify</b>, <b>--no-verify</b></p>
<p>By default, the pre-merge and commit-msg hooks are run. When <b>--no-verify</b> is given, these are bypassed. See also <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5). Only useful when merging.</p>
<p><b>-s</b> <i>&lt;strategy&gt;</i>, <b>--strategy=</b><i>&lt;strategy&gt;</i></p>
<p>Use the given merge strategy; can be supplied more than once to specify them in the order they should be tried. If there is no <b>-s</b> option, a built-in list of strategies is used instead (<b>ort</b> when merging a single head, <b>octopus</b> otherwise).</p>
<p><b>-X</b> <i>&lt;option&gt;</i>, <b>--strategy-option=</b><i>&lt;option&gt;</i></p>
<p>Pass merge strategy specific option through to the merge strategy.</p>
<p><b>--verify-signatures</b>, <b>--no-verify-signatures</b></p>
<p>Verify that the tip commit of the side branch being merged is signed with a valid key, i.e. a key that has a valid uid: in the default trust model, this means the signing key has been signed by a trusted key. If the tip commit of the side branch is not signed with a valid key, the merge is aborted.</p><p>Only useful when merging.</p> <p><b>--summary</b>, <b>--no-summary</b></p>
<p>Synonyms to <b>--stat</b> and <b>--no-stat</b>; these are deprecated and will be removed in the future.</p>
<p><b>--autostash</b>, <b>--no-autostash</b></p>
<p>Automatically create a temporary stash entry before the operation begins, record it in the ref <b>MERGE_AUTOSTASH</b> and apply it after the operation ends. This means that you can run the operation on a dirty worktree. However, use with care: the final stash application after a successful merge might result in non-trivial conflicts.</p>
<p><b>--allow-unrelated-histories</b></p>
<p>By default, <b>git</b> <b>merge</b> command refuses to merge histories that do not share a common ancestor. This option can be used to override this safety when merging histories of two projects that started their lives independently. As that is a very rare occasion, no configuration variable to enable this by default exists or will be added.</p><p>Only useful when merging.</p> <p><b>-r</b>, <b>--rebase</b>[<b>=</b>(<b>true</b>|<b>merges</b>|<b>false</b>|<b>interactive</b>)]</p> <p><b>true</b></p>
<p>rebase the current branch on top of the upstream branch after fetching. If there is a remote-tracking branch corresponding to the upstream branch and the upstream branch was rebased since last fetched, the rebase uses that information to avoid rebasing non-local changes. This is the default.</p>
<p><b>merges</b></p>
<p>rebase using <b>git</b> <b>rebase</b> <b>--rebase-merges</b> so that the local merge commits are included in the rebase (see <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) for details).</p>
<p><b>false</b></p>
<p>merge the upstream branch into the current branch.</p>
<p><b>interactive</b></p>
<p>enable the interactive mode of rebase.</p>
<p>See <b>pull.rebase</b>, <b>branch.</b><i>&lt;name&gt;</i><b>.rebase</b> and <b>branch.autoSetupRebase</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) if you want to make <b>git</b> <b>pull</b> always use <b>--rebase</b> instead of merging.</p>

<p><br/>
<b>Note</b>
<br/>
This is a potentially <i>dangerous</i> mode of operation. It rewrites history, which does not bode well when you published that history already. Do <b>not</b> use this option unless you have read <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) carefully.</p> <p><b>--no-rebase</b></p>
<p>This is shorthand for <b>--rebase=false</b>.</p> <h3>Options related to fetching</h3>
<p><b>--all</b>, <b>--no-all</b></p>
<p>Fetch all remotes, except for the ones that have the <b>remote.</b><i>&lt;name&gt;</i><b>.skipFetchAll</b> configuration variable set. This overrides the configuration variable <b>fetch.all</b>.</p>
<p><b>-a</b>, <b>--append</b></p>
<p>Append ref names and object names of fetched refs to the existing contents of <b>.git/FETCH_HEAD</b>. Without this option old data in <b>.git/FETCH_HEAD</b> will be overwritten.</p>
<p><b>--atomic</b></p>
<p>Use an atomic transaction to update local refs. Either all refs are updated, or on error, no refs are updated.</p>
<p><b>--depth=</b><i>&lt;depth&gt;</i></p>
<p>Limit fetching to the specified number of commits from the tip of each remote branch history. If fetching to a <i>shallow</i> repository created by <b>git</b> <b>clone</b> with <b>--depth=</b><i>&lt;depth&gt;</i> option (see <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1)), deepen or shorten the history to the specified number of commits. Tags for the deepened commits are not fetched.</p>
<p><b>--deepen=</b><i>&lt;depth&gt;</i></p>
<p>Similar to <b>--depth</b>, except it specifies the number of commits from the current shallow boundary instead of from the tip of each remote branch history.</p>
<p><b>--shallow-since=</b><i>&lt;date&gt;</i></p>
<p>Deepen or shorten the history of a shallow repository to include all reachable commits after <i>&lt;date&gt;</i>.</p>
<p><b>--shallow-exclude=</b><i>&lt;ref&gt;</i></p>
<p>Deepen or shorten the history of a shallow repository to exclude commits reachable from a specified remote branch or tag. This option can be specified multiple times.</p>
<p><b>--unshallow</b></p>
<p>If the source repository is complete, convert a shallow repository to a complete one, removing all the limitations imposed by shallow repositories.</p><p>If the source repository is shallow, fetch as much as possible so that the current repository has the same history as the source repository.</p> <p><b>--update-shallow</b></p>
<p>By default when fetching from a shallow repository, <b>git</b> <b>fetch</b> refuses refs that require updating <b>.git/shallow</b>. This option updates <b>.git/shallow</b> and accepts such refs.</p>
<p><b>--negotiation-restrict=</b>(<i>&lt;commit&gt;</i>|<i>&lt;glob&gt;</i>), <b>--negotiation-tip=</b>(<i>&lt;commit&gt;</i>|<i>&lt;glob&gt;</i>)</p>
<p>By default, Git will report, to the server, commits reachable from all local refs to find common commits in an attempt to reduce the size of the to-be-received packfile. If specified, Git will only report commits reachable from the given tips. This is useful to speed up fetches when the user knows which local ref is likely to have commits in common with the upstream ref being fetched.</p><p><b>--negotiation-restrict</b> is the preferred name for this option; <b>--negotiation-tip</b> is accepted as a synonym.</p>
<p>This option may be specified more than once; if so, Git will report commits reachable from any of the given commits.</p>
<p>The argument to this option may be a glob on ref names, a ref, or the (possibly abbreviated) SHA-1 of a commit. Specifying a glob is equivalent to specifying this option multiple times, one for each matching ref name.</p>
<p>See also the <b>fetch.negotiationAlgorithm</b> and <b>push.negotiate</b> configuration variables documented in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), and the <b>--negotiate-only</b> option below.</p> <p><b>--negotiation-include=</b>(<i>&lt;commit&gt;</i>|<i>&lt;glob&gt;</i>)</p>
<p>Ensure that the commits at the given tips are always sent as &quot;have&quot; lines during fetch negotiation, regardless of what the negotiation algorithm selects. This is useful to guarantee that common history reachable from specific refs is always considered, even when <b>--negotiation-restrict</b> restricts the set of tips or when the negotiation algorithm would otherwise skip them.</p><p>This option may be specified more than once; if so, each commit is sent unconditionally.</p>
<p>The argument may be an exact ref name (e.g. <b>refs/heads/release</b>), an object hash, or a glob pattern (e.g. <b>refs/heads/release/</b>{asterisk}). The pattern syntax is the same as for <b>--negotiation-restrict</b>.</p>
<p>If <b>--negotiation-restrict</b> is used, the have set is first restricted by that option and then increased to include the tips specified by <b>--negotiation-include</b>.</p>
<p>If this option is not specified on the command line, then any <b>remote.</b><i>&lt;name&gt;</i><b>.negotiationInclude</b> config values for the current remote are used instead.</p> <p><b>--negotiate-only</b></p>
<p>Do not fetch anything from the server, and instead print the ancestors of the provided <b>--negotiation-restrict=</b> arguments, which we have in common with the server.</p><p>This is incompatible with <b>--recurse-submodules=</b>(<b>yes</b>|<b>on-demand</b>). Internally this is used to implement the <b>push.negotiate</b> option, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p> <p><b>--dry-run</b></p>
<p>Show what would be done, without making any changes.</p>
<p><b>--porcelain</b></p>
<p>Print the output to standard output in an easy-to-parse format for scripts. See section OUTPUT in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for details.</p><p>This is incompatible with <b>--recurse-submodules=</b>(<b>yes</b>|<b>on-demand</b>) and takes precedence over the <b>fetch.output</b> config option.</p> <p><b>--filter=</b><i>&lt;filter-spec&gt;</i></p>
<p>Use the partial clone feature and request that the server sends a subset of reachable objects according to a given object filter. When using <b>--filter</b>, the supplied <i>&lt;filter-spec&gt;</i> is used for the partial fetch.</p><p>If <b>--filter=auto</b> is used, the filter specification is determined automatically by combining the filter specifications advertised by the server for the promisor remotes that the client accepts (see <b>gitprotocol-v2</b>(5) and the <b>promisor.acceptFromServer</b> configuration option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p>For details on all other available filter specifications, see the <b>--filter=</b><i>&lt;filter-spec&gt;</i> option in <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1).</p>
<p>For example, <b>--filter=blob:none</b> will filter out all blobs (file contents) until needed by Git. Also, <b>--filter=blob:limit=</b><i>&lt;size&gt;</i> will filter out all blobs of size at least <i>&lt;size&gt;</i>.</p> <p><b>-f</b>, <b>--force</b></p>
<p>When <b>git</b> <b>fetch</b> is used with <i>&lt;src&gt;</i><b>:</b><i>&lt;dst&gt;</i> refspec, it may refuse to update the local branch as discussed in the <i>&lt;refspec&gt;</i> part of the <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) documentation. This option overrides that check.</p>
<p><b>-k</b>, <b>--keep</b></p>
<p>Keep downloaded pack.</p>
<p><b>--prefetch</b></p>
<p>Modify the configured refspec to place all refs into the <b>refs/prefetch/</b> namespace. See the <b>prefetch</b> task in <b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1).</p>
<p><b>-p</b>, <b>--prune</b></p>
<p>Before fetching, remove any remote-tracking references that no longer exist on the remote. Tags are not subject to pruning if they are fetched only because of the default tag auto-following or due to a <b>--tags</b> option. However, if tags are fetched due to an explicit refspec (either on the command line or in the remote configuration, for example if the remote was cloned with the <b>--mirror</b> option), then they are also subject to pruning. Supplying <b>--prune-tags</b> is a shorthand for providing the tag refspec.</p>
<p><b>--no-tags</b></p>
<p>By default, tags that point at objects that are downloaded from the remote repository are fetched and stored locally. This option disables this automatic tag following. The default behavior for a remote may be specified with the <b>remote.</b><i>&lt;name&gt;</i><b>.tagOpt</b> setting. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--refmap=</b><i>&lt;refspec&gt;</i></p>
<p>When fetching refs listed on the command line, use the specified refspec (can be given more than once) to map the refs to remote-tracking branches, instead of the values of <b>remote.</b><i>&lt;name&gt;</i><b>.fetch</b> configuration variables for the remote repository. Providing an empty <i>&lt;refspec&gt;</i> to the <b>--refmap</b> option causes Git to ignore the configured refspecs and rely entirely on the refspecs supplied as command-line arguments. See section on &quot;Configured Remote-tracking Branches&quot; for details.</p>
<p><b>-t</b>, <b>--tags</b></p>
<p>Fetch all tags from the remote (i.e., fetch remote tags <b>refs/tags/*</b> into local tags with the same name), in addition to whatever else would otherwise be fetched. Using this option alone does not subject tags to pruning, even if <b>--prune</b> is used (though tags may be pruned anyway if they are also the destination of an explicit refspec; see <b>--prune</b>).</p>
<p><b>-j</b> <i>&lt;n&gt;</i>, <b>--jobs=</b><i>&lt;n&gt;</i></p>
<p>Parallelize all forms of fetching up to <i>&lt;n&gt;</i> jobs at a time.</p><p>A value of 0 will use some reasonable default.</p>
<p>If the <b>--multiple</b> option was specified, the different remotes will be fetched in parallel. If multiple submodules are fetched, they will be fetched in parallel. To control them independently, use the config settings <b>fetch.parallel</b> and <b>submodule.fetchJobs</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p>Typically, parallel recursive and multi-remote fetches will be faster. By default fetches are performed sequentially, not in parallel.</p> <p><b>--set-upstream</b></p>
<p>If the remote is fetched successfully, add upstream (tracking) reference, used by argument-less <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) and other commands. For more information, see <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> and <b>branch.</b><i>&lt;name&gt;</i><b>.remote</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--upload-pack</b> <i>&lt;upload-pack&gt;</i></p>
<p>When given, and the repository to fetch from is handled by <b>git</b> <b>fetch-pack</b>, <b>--exec=</b><i>&lt;upload-pack&gt;</i> is passed to the command to specify non-default path for the command run on the other end.</p>
<p><b>--progress</b></p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless <b>-q</b> is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.</p>
<p><b>-o</b> <i>&lt;option&gt;</i>, <b>--server-option=</b><i>&lt;option&gt;</i></p>
<p>Transmit the given string to the server when communicating using protocol version 2. The given string must not contain a <i>NUL</i> or <i>LF</i> character. The server’s handling of server options, including unknown ones, is server-specific. When multiple <b>--server-option=</b><i>&lt;option&gt;</i> are given, they are all sent to the other side in the order listed on the command line. When no <b>--server-option=</b><i>&lt;option&gt;</i> is given from the command line, the values of configuration variable <b>remote.</b><i>&lt;name&gt;</i><b>.serverOption</b> are used instead.</p>
<p><b>--show-forced-updates</b></p>
<p>By default, git checks if a branch is force-updated during fetch. This can be disabled through <b>fetch.showForcedUpdates</b>, but the <b>--show-forced-updates</b> option guarantees this check occurs. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--no-show-forced-updates</b></p>
<p>By default, git checks if a branch is force-updated during fetch. Pass <b>--no-show-forced-updates</b> or set <b>fetch.showForcedUpdates</b> to false to skip this check for performance reasons. If used during <b>git-pull</b> the <b>--ff-only</b> option will still check for forced updates before attempting a fast-forward update. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>-4</b>, <b>--ipv4</b></p>
<p>Use IPv4 addresses only, ignoring IPv6 addresses.</p>
<p><b>-6</b>, <b>--ipv6</b></p>
<p>Use IPv6 addresses only, ignoring IPv4 addresses.</p>
<p><i>&lt;repository&gt;</i></p>
<p>The &quot;remote&quot; repository that is the source of a fetch or pull operation. This parameter can be either a URL (see the section GIT URLS below) or the name of a remote (see the section REMOTES below).</p>
<p><i>&lt;refspec&gt;</i></p>
<p>Specifies which refs to fetch and which local refs to update. When no <i>&lt;refspec&gt;</i>s appear on the command line, the refs to fetch are read from <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> variables instead (see the section &quot;CONFIGURED REMOTE-TRACKING BRANCHES&quot; in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1)).</p><p>The format of a <i>&lt;refspec&gt;</i> parameter is an optional plus <b>+</b>, followed by the source <i>&lt;src&gt;</i>, followed by a colon <b>:</b>, followed by the destination <i>&lt;dst&gt;</i>. The colon can be omitted when <i>&lt;dst&gt;</i> is empty. <i>&lt;src&gt;</i> is typically a ref, or a glob pattern with a single <b>*</b> that is used to match a set of refs, but it can also be a fully spelled hex object name.</p>
<p>A <i>&lt;refspec&gt;</i> may contain a <b>*</b> in its <i>&lt;src&gt;</i> to indicate a simple pattern match. Such a refspec functions like a glob that matches any ref with the pattern. A pattern <i>&lt;refspec&gt;</i> must have one and only one <b>*</b> in both the <i>&lt;src&gt;</i> and <i>&lt;dst&gt;</i>. It will map refs to the destination by replacing the <b>*</b> with the contents matched from the source.</p>
<p>If a refspec is prefixed by <b>^</b>, it will be interpreted as a negative refspec. Rather than specifying which refs to fetch or which local refs to update, such a refspec will instead specify refs to exclude. A ref will be considered to match if it matches at least one positive refspec, and does not match any negative refspec. Negative refspecs can be useful to restrict the scope of a pattern refspec so that it will not include specific refs. Negative refspecs can themselves be pattern refspecs. However, they may only contain a <i>&lt;src&gt;</i> and do not specify a <i>&lt;dst&gt;</i>. Fully spelled out hex object names are also not supported.</p>
<p><b>tag</b> <i>&lt;tag&gt;</i> means the same as <b>refs/tags/</b><i>&lt;tag&gt;</i><b>:refs/tags/</b><i>&lt;tag&gt;</i>; it requests fetching everything up to the given tag.</p>
<p>The remote ref that matches <i>&lt;src&gt;</i> is fetched, and if <i>&lt;dst&gt;</i> is not an empty string, an attempt is made to update the local ref that matches it.</p>
<p>Whether that update is allowed without <b>--force</b> depends on the ref namespace it’s being fetched to, the type of object being fetched, and whether the update is considered to be a fast-forward. Generally, the same rules apply for fetching as when pushing, see the <i>&lt;refspec&gt;</i>... section of <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1) for what those are. Exceptions to those rules particular to <b>git</b> <b>fetch</b> are noted below.</p>
<p>Until Git version 2.20, and unlike when pushing with <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1), any updates to <b>refs/tags/*</b> would be accepted without <b>+</b> in the refspec (or <b>--force</b>). When fetching, we promiscuously considered all tag updates from a remote to be forced fetches. Since Git version 2.20, fetching to update <b>refs/tags/*</b> works the same way as when pushing. I.e. any updates will be rejected without <b>+</b> in the refspec (or <b>--force</b>).</p>
<p>Unlike when pushing with <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1), any updates outside of <b>refs/</b>{tags,heads}/* will be accepted without <b>+</b> in the refspec (or <b>--force</b>), whether that’s swapping e.g. a tree object for a blob, or a commit for another commit that doesn’t have the previous commit as an ancestor etc.</p>
<p>Unlike when pushing with <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1), there is no configuration which’ll amend these rules, and nothing like a <b>pre-fetch</b> hook analogous to the <b>pre-receive</b> hook.</p>
<p>As with pushing with <b><a href="/docs/linux/man/1-git-push/">git-push</a></b>(1), all of the rules described above about what’s not allowed as an update can be overridden by adding an optional leading <b>+</b> to a refspec (or using the <b>--force</b> command line option). The only exception to this is that no amount of forcing will make the <b>refs/heads/*</b> namespace accept a non-commit object.</p>

<p><br/>
<b>Note</b>
<br/>
When the remote branch you want to fetch is known to be rewound and rebased regularly, it is expected that its new tip will not be a descendant of its previous tip (as stored in your remote-tracking branch the last time you fetched). You would want to use the <b>+</b> sign to indicate non-fast-forward updates will be needed for such branches. There is no way to determine or declare that a branch will be made available in a repository with this behavior; the pulling user simply must know this is the expected usage pattern for a branch.</p> 
<p><br/>
<b>Note</b>
<br/>
There is a difference between listing multiple <i>&lt;refspec&gt;</i> directly on <b>git</b> <b>pull</b> command line and having multiple <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> entries in your configuration for a <i>&lt;repository&gt;</i> and running a <b>git</b> <b>pull</b> command without any explicit <i>&lt;refspec&gt;</i> parameters. <i>&lt;refspec&gt;</i>s listed explicitly on the command line are always merged into the current branch after fetching. In other words, if you list more than one remote ref, <b>git</b> <b>pull</b> will create an Octopus merge. On the other hand, if you do not list any explicit <i>&lt;refspec&gt;</i> parameter on the command line, <b>git</b> <b>pull</b> will fetch all the <i>&lt;refspec&gt;</i>s it finds in the <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> configuration and merge only the first <i>&lt;refspec&gt;</i> found into the current branch. This is because making an Octopus from remote refs is rarely done, while keeping track of multiple remote heads in one-go by fetching more than one is often useful.</p> <h2>GIT URLS</h2>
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
 <h2>MERGE STRATEGIES</h2>
<p>The merge mechanism (<b>git</b> <b>merge</b> and <b>git</b> <b>pull</b> commands) allows the backend <i>merge strategies</i> to be chosen with <b>-s</b> option. Some strategies can also take their own options, which can be passed by giving <b>-X</b><i>&lt;option&gt;</i> arguments to <b>git</b> <b>merge</b> and/or <b>git</b> <b>pull</b>.</p>
<p><b>ort</b></p>
<p>This is the default merge strategy when pulling or merging one branch. This strategy can only resolve two heads using a 3-way merge algorithm. When there is more than one common ancestor that can be used for 3-way merge, it creates a merged tree of the common ancestors and uses that as the reference tree for the 3-way merge. This has been reported to result in fewer merge conflicts without causing mismerges by tests done on actual merge commits taken from Linux 2.6 kernel development history. Additionally this strategy can detect and handle merges involving renames. It does not make use of detected copies. The name for this algorithm is an acronym (&quot;Ostensibly Recursive’s Twin&quot;) and came from the fact that it was written as a replacement for the previous default algorithm, <b>recursive</b>.</p><p>In the case where the path is a submodule, if the submodule commit used on one side of the merge is a descendant of the submodule commit used on the other side of the merge, Git attempts to fast-forward to the descendant. Otherwise, Git will treat this case as a conflict, suggesting as a resolution a submodule commit that is descendant of the conflicting ones, if one exists.</p>
<p>The <b>ort</b> strategy can take the following options:</p>
<p><b>ours</b></p>
<p>This option forces conflicting hunks to be auto-resolved cleanly by favoring <i>our</i> version. Changes from the other tree that do not conflict with our side are reflected in the merge result. For a binary file, the entire contents are taken from our side.</p><p>This should not be confused with the <b>ours</b> merge strategy, which does not even look at what the other tree contains at all. It discards everything the other tree did, declaring <i>our</i> history contains all that happened in it.</p> <p><b>theirs</b></p>
<p>This is the opposite of <b>ours</b>; note that, unlike <b>ours</b>, there is no <b>theirs</b> merge strategy to confuse this merge option with.</p>
<p><b>ignore-space-change</b>, <b>ignore-all-space</b>, <b>ignore-space-at-eol</b>, <b>ignore-cr-at-eol</b></p>
<p>Treats lines with the indicated type of whitespace change as unchanged for the sake of a three-way merge. Whitespace changes mixed with other changes to a line are not ignored. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>-b</b>, <b>-w</b>, <b>--ignore-space-at-eol</b>, and <b>--ignore-cr-at-eol</b>.</p>
<p>•If <i>their</i> version only introduces whitespace changes to a line, <i>our</i> version is used;</p>

<p>•If <i>our</i> version introduces whitespace changes but <i>their</i> version includes a substantial change, <i>their</i> version is used;</p>

<p>•Otherwise, the merge proceeds in the usual way.</p> <p><b>renormalize</b></p>
<p>This runs a virtual check-out and check-in of all three stages of any file which needs a three-way merge. This option is meant to be used when merging branches with different clean filters or end-of-line normalization rules. See &quot;Merging branches with differing checkin/checkout attributes&quot; in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details.</p>
<p><b>no-renormalize</b></p>
<p>Disables the <b>renormalize</b> option. This overrides the <b>merge.renormalize</b> configuration variable.</p>
<p><b>find-renames</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>Turn on rename detection, optionally setting the similarity threshold. This is the default. This overrides the <b>merge.renames</b> configuration variable. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--find-renames</b>.</p>
<p><b>rename-threshold=</b><i>&lt;n&gt;</i></p>
<p>Deprecated synonym for <b>find-renames=</b><i>&lt;n&gt;</i>.</p>
<p><b>no-renames</b></p>
<p>Turn off rename detection. This overrides the <b>merge.renames</b> configuration variable. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--no-renames</b>.</p>
<p><b>histogram</b></p>
<p>Deprecated synonym for <b>diff-algorithm=histogram</b>.</p>
<p><b>patience</b></p>
<p>Deprecated synonym for <b>diff-algorithm=patience</b>.</p>
<p><b>diff-algorithm=</b>(<b>histogram</b>|<b>minimal</b>|<b>myers</b>|<b>patience</b>)</p>
<p>Use a different diff algorithm while merging, which can help avoid mismerges that occur due to unimportant matching lines (such as braces from distinct functions). See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--diff-algorithm</b>. Note that <b>ort</b> defaults to <b>diff-algorithm=histogram</b>, while regular diffs currently default to the <b>diff.algorithm</b> config setting.</p>
<p><b>subtree</b>[<b>=</b><i>&lt;path&gt;</i>]</p>
<p>This option is a more advanced form of <i>subtree</i> strategy, where the strategy makes a guess on how two trees must be shifted to match with each other when merging. Instead, the specified path is prefixed (or stripped from the beginning) to make the shape of two trees to match.</p> <p><b>recursive</b></p>
<p>This is now a synonym for <b>ort</b>. It was an alternative implementation until v2.49.0, but was redirected to mean <b>ort</b> in v2.50.0. The previous recursive strategy was the default strategy for resolving two heads from Git v0.99.9k until v2.33.0.</p>
<p><b>resolve</b></p>
<p>This can only resolve two heads (i.e. the current branch and another branch you pulled from) using a 3-way merge algorithm. It tries to carefully detect criss-cross merge ambiguities. It does not handle renames.</p>
<p><b>octopus</b></p>
<p>This resolves cases with more than two heads, but refuses to do a complex merge that needs manual resolution. It is primarily meant to be used for bundling topic branch heads together. This is the default merge strategy when pulling or merging more than one branch.</p>
<p><b>ours</b></p>
<p>This resolves any number of heads, but the resulting tree of the merge is always that of the current branch head, effectively ignoring all changes from all other branches. It is meant to be used to supersede old development history of side branches. Note that this is different from the <b>-Xours</b> option to the <b>ort</b> merge strategy.</p>
<p><b>subtree</b></p>
<p>This is a modified <b>ort</b> strategy. When merging trees A and B, if B corresponds to a subtree of A, B is first adjusted to match the tree structure of A, instead of reading the trees at the same level. This adjustment is also done to the common ancestor tree.</p>
<p>With the strategies that use 3-way merge (including the default, <b>ort</b>), if a change is made on both branches, but later reverted on one of the branches, that change will be present in the merged result; some people find this behavior confusing. It occurs because only the heads and the merge base are considered when performing a merge, not the individual commits. The merge algorithm therefore considers the reverted change as no change at all, and substitutes the changed version instead.</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>Often people use <b>git</b> <b>pull</b> without giving any parameter. Traditionally, this has been equivalent to saying <b>git</b> <b>pull</b> <b>origin</b>. However, when configuration <b>branch.</b><i>&lt;name&gt;</i><b>.remote</b> is present while on branch <i>&lt;name&gt;</i>, that value is used instead of <b>origin</b>.</p>
<p>In order to determine what URL to use to fetch from, the value of the configuration <b>remote.</b><i>&lt;origin&gt;</i><b>.url</b> is consulted and if there is not any such variable, the value on the <b>URL:</b> line in <b>$GIT_DIR/remotes/</b><i>&lt;origin&gt;</i> is used.</p>
<p>In order to determine what remote branches to fetch (and optionally store in the remote-tracking branches) when the command is run without any refspec parameters on the command line, values of the configuration variable <b>remote.</b><i>&lt;origin&gt;</i><b>.fetch</b> are consulted, and if there aren’t any, <b>$GIT_DIR/remotes/</b><i>&lt;origin&gt;</i> is consulted and its <b>Pull:</b> lines are used. In addition to the refspec formats described in the OPTIONS section, you can have a globbing refspec that looks like this:</p>
 <pre>refs/heads/*:refs/remotes/origin/*</pre> 
<p>A globbing refspec must have a non-empty RHS (i.e. must store what were fetched in remote-tracking branches), and its LHS and RHS must end with <b>/*</b>. The above specifies that all remote branches are tracked using remote-tracking branches in <b>refs/remotes/origin/</b> hierarchy under the same name.</p>
<p>The rule to determine which remote branch to merge after fetching is a bit involved, in order not to break backward compatibility.</p>
<p>If explicit refspecs were given on the command line of <b>git</b> <b>pull</b>, they are all merged.</p>
<p>When no refspec was given on the command line, then <b>git</b> <b>pull</b> uses the refspec from the configuration or <b>$GIT_DIR/remotes/</b><i>&lt;origin&gt;</i>. In such cases, the following rules apply:</p>

<p>1.If <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> configuration for the current branch <i>&lt;name&gt;</i> exists, that is the name of the branch at the remote site that is merged.</p>

<p>2.If the refspec is a globbing one, nothing is merged.</p>

<p>3.Otherwise the remote branch of the first refspec is merged.</p> <h2>EXAMPLES</h2>
<p>•Update the remote-tracking branches for the repository you cloned from, then merge one of them into your current branch:</p> <pre>$ git pull
$ git pull origin</pre> <p>Normally the branch merged in is the <b>HEAD</b> of the remote repository, but the choice is determined by the <b>branch.</b><i>&lt;name&gt;</i><b>.remote</b> and <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> options; see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for details.</p> 
<p>•Merge into the current branch the remote branch <b>next</b>:</p> <pre>$ git pull origin next</pre> <p>This leaves a copy of <b>next</b> temporarily in <b>FETCH_HEAD</b>, and updates the remote-tracking branch <b>origin/next</b>. The same can be done by invoking fetch and merge:</p>
 <pre>$ git fetch origin
$ git merge origin/next</pre>  <p>If you tried a pull which resulted in complex conflicts and would want to start over, you can recover with <b>git</b> <b>reset</b>.</p> <h2>SECURITY</h2>
<p>The fetch and push protocols are not designed to prevent one side from stealing data from the other repository that was not intended to be shared. If you have private data that you need to protect from a malicious peer, your best option is to store it in another repository. This applies to both clients and servers. In particular, namespaces on a server are not effective for read access control; you should only grant read access to a namespace to clients that you would trust with read access to the entire repository.</p>
<p>The known attack vectors are as follows:</p>

<p>1.The victim sends &quot;have&quot; lines advertising the IDs of objects it has that are not explicitly intended to be shared but can be used to optimize the transfer if the peer also has them. The attacker chooses an object ID X to steal and sends a ref to X, but isn’t required to send the content of X because the victim already has it. Now the victim believes that the attacker has X, and it sends the content of X back to the attacker later. (This attack is most straightforward for a client to perform on a server, by creating a ref to X in the namespace the client has access to and then fetching it. The most likely way for a server to perform it on a client is to &quot;merge&quot; X into a public branch and hope that the user does additional work on this branch and pushes it back to the server without noticing the merge.)</p>

<p>2.As in #1, the attacker chooses an object ID X to steal. The victim sends an object Y that the attacker already has, and the attacker falsely claims to have X and not Y, so the victim sends Y as a delta against X. The delta reveals regions of X that are similar to Y to the attacker.</p> <h2>BUGS</h2>
<p>Using <b>--recurse-submodules</b> can only fetch new commits in already checked out submodules right now. When e.g. upstream added a new submodule in the just fetched commits of the superproject the submodule itself cannot be fetched, making it impossible to check out that submodule later without having to do a fetch again. This is expected to be fixed in a future Git version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1), <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
