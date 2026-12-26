---

title: "git-fetch(1)"
name: "git-fetch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-fetch/"
description: "git-fetch – Download objects and refs from another repository"
---

<p>git-fetch – Download objects and refs from another repository</p> <h2>SYNOPSIS</h2>
<pre><code>git fetch [&lt;options&gt;] [&lt;repository&gt; [&lt;refspec&gt;...]]
git fetch [&lt;options&gt;] &lt;group&gt;
git fetch --multiple [&lt;options&gt;] [(&lt;repository&gt;|&lt;group&gt;)...]
git fetch --all [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Fetch branches and/or tags (collectively, &quot;refs&quot;) from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated (see the description of <i>&lt;refspec&gt;</i> below for ways to control this behavior).</p>
<p>By default, any tag that points into the histories being fetched is also fetched; the effect is to fetch tags that point at branches that you are interested in. This default behavior can be changed by using the <b>--tags</b> or <b>--no-tags</b> options or by configuring <b>remote.</b><i>&lt;name&gt;</i><b>.tagOpt</b>. By using a refspec that fetches tags explicitly, you can fetch tags that do not point into branches you are interested in as well.</p>
<p><b>git</b> <b>fetch</b> can fetch from either a single named repository or URL, or from several repositories at once if <i>&lt;group&gt;</i> is given and there is a <b>remotes.</b><i>&lt;group&gt;</i> entry in the configuration file. (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p>When no remote is specified, by default the <b>origin</b> remote will be used, unless there’s an upstream branch configured for the current branch.</p>
<p>The names of refs that are fetched, together with the object names they point at, are written to <b>.git/FETCH_HEAD</b>. This information may be used by scripts or other git commands, such as <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1).</p> <h2>OPTIONS</h2>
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
<p>For example, <b>--filter=blob:none</b> will filter out all blobs (file contents) until needed by Git. Also, <b>--filter=blob:limit=</b><i>&lt;size&gt;</i> will filter out all blobs of size at least <i>&lt;size&gt;</i>.</p> <p><b>--write-fetch-head</b>, <b>--no-write-fetch-head</b></p>
<p>Write the list of remote refs fetched in the <b>FETCH_HEAD</b> file directly under <b>$GIT_DIR</b>. This is the default. Passing <b>--no-write-fetch-head</b> from the command line tells Git not to write the file. Under <b>--dry-run</b> option, the file is never written.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>When <b>git</b> <b>fetch</b> is used with <i>&lt;src&gt;</i><b>:</b><i>&lt;dst&gt;</i> refspec, it may refuse to update the local branch as discussed in the <i>&lt;refspec&gt;</i> part below. This option overrides that check.</p>
<p><b>-k</b>, <b>--keep</b></p>
<p>Keep downloaded pack.</p>
<p><b>--multiple</b></p>
<p>Allow several <i>&lt;repository&gt;</i> and <i>&lt;group&gt;</i> arguments to be specified. No <i>&lt;refspec&gt;</i>s may be specified.</p>
<p><b>--auto-maintenance</b>, <b>--no-auto-maintenance</b>, <b>--auto-gc</b>, <b>--no-auto-gc</b></p>
<p>Run <b>git</b> <b>maintenance</b> <b>run</b> <b>--auto</b> at the end to perform automatic repository maintenance if needed. This is enabled by default.</p>
<p><b>--write-commit-graph</b>, <b>--no-write-commit-graph</b></p>
<p>Write a commit-graph after fetching. This overrides the config setting <b>fetch.writeCommitGraph</b>.</p>
<p><b>--prefetch</b></p>
<p>Modify the configured refspec to place all refs into the <b>refs/prefetch/</b> namespace. See the <b>prefetch</b> task in <b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1).</p>
<p><b>-p</b>, <b>--prune</b></p>
<p>Before fetching, remove any remote-tracking references that no longer exist on the remote. Tags are not subject to pruning if they are fetched only because of the default tag auto-following or due to a <b>--tags</b> option. However, if tags are fetched due to an explicit refspec (either on the command line or in the remote configuration, for example if the remote was cloned with the <b>--mirror</b> option), then they are also subject to pruning. Supplying <b>--prune-tags</b> is a shorthand for providing the tag refspec.</p><p>See the PRUNING section below for more details.</p> <p><b>-P</b>, <b>--prune-tags</b></p>
<p>Before fetching, remove any local tags that no longer exist on the remote if <b>--prune</b> is enabled. This option should be used more carefully, unlike <b>--prune</b> it will remove any local references (local tags) that have been created. This option is a shorthand for providing the explicit tag refspec along with <b>--prune</b>, see the discussion about that in its documentation.</p><p>See the PRUNING section below for more details.</p> <p><b>-n</b>, <b>--no-tags</b></p>
<p>By default, tags that point at objects that are downloaded from the remote repository are fetched and stored locally. This option disables this automatic tag following. The default behavior for a remote may be specified with the <b>remote.</b><i>&lt;name&gt;</i><b>.tagOpt</b> setting. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--refetch</b></p>
<p>Instead of negotiating with the server to avoid transferring commits and associated objects that are already present locally, this option fetches all objects as a fresh clone would. Use this to reapply a partial clone filter from configuration or using <b>--filter=</b> when the filter definition has changed. Automatic post-fetch maintenance will perform object database pack consolidation to remove any duplicate objects.</p>
<p><b>--refmap=</b><i>&lt;refspec&gt;</i></p>
<p>When fetching refs listed on the command line, use the specified refspec (can be given more than once) to map the refs to remote-tracking branches, instead of the values of <b>remote.</b><i>&lt;name&gt;</i><b>.fetch</b> configuration variables for the remote repository. Providing an empty <i>&lt;refspec&gt;</i> to the <b>--refmap</b> option causes Git to ignore the configured refspecs and rely entirely on the refspecs supplied as command-line arguments. See section on &quot;Configured Remote-tracking Branches&quot; for details.</p>
<p><b>-t</b>, <b>--tags</b></p>
<p>Fetch all tags from the remote (i.e., fetch remote tags <b>refs/tags/*</b> into local tags with the same name), in addition to whatever else would otherwise be fetched. Using this option alone does not subject tags to pruning, even if <b>--prune</b> is used (though tags may be pruned anyway if they are also the destination of an explicit refspec; see <b>--prune</b>).</p>
<p><b>--recurse-submodules</b>[<b>=</b>(<b>yes</b>|<b>on-demand</b>|<b>no</b>)]</p>
<p>Control if and under what conditions new commits of submodules should be fetched too. When recursing through submodules, <b>git</b> <b>fetch</b> always attempts to fetch &quot;changed&quot; submodules, that is, a submodule that has commits that are referenced by a newly fetched superproject commit but are missing in the local submodule clone. A changed submodule can be fetched as long as it is present locally e.g. in <b>$GIT_DIR/modules/</b> (see <b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7)); if the upstream adds a new submodule, that submodule cannot be fetched until it is cloned e.g. by <b>git</b> <b>submodule</b> <b>update</b>.</p><p>When set to <b>on-demand</b>, only changed submodules are fetched. When set to <b>yes</b>, all populated submodules are fetched and submodules that are both unpopulated and changed are fetched. When set to <b>no</b>, submodules are never fetched.</p>
<p>When unspecified, this uses the value of <b>fetch.recurseSubmodules</b> if it is set (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), defaulting to <b>on-demand</b> if unset. When this option is used without any value, it defaults to <b>yes</b>.</p> <p><b>-j</b> <i>&lt;n&gt;</i>, <b>--jobs=</b><i>&lt;n&gt;</i></p>
<p>Parallelize all forms of fetching up to <i>&lt;n&gt;</i> jobs at a time.</p><p>A value of 0 will use some reasonable default.</p>
<p>If the <b>--multiple</b> option was specified, the different remotes will be fetched in parallel. If multiple submodules are fetched, they will be fetched in parallel. To control them independently, use the config settings <b>fetch.parallel</b> and <b>submodule.fetchJobs</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p>Typically, parallel recursive and multi-remote fetches will be faster. By default fetches are performed sequentially, not in parallel.</p> <p><b>--no-recurse-submodules</b></p>
<p>Disable recursive fetching of submodules (this has the same effect as using the <b>--recurse-submodules=no</b> option).</p>
<p><b>--set-upstream</b></p>
<p>If the remote is fetched successfully, add upstream (tracking) reference, used by argument-less <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) and other commands. For more information, see <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> and <b>branch.</b><i>&lt;name&gt;</i><b>.remote</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--submodule-prefix=</b><i>&lt;path&gt;</i></p>
<p>Prepend <i>&lt;path&gt;</i> to paths printed in informative messages such as &quot;Fetching submodule foo&quot;. This option is used internally when recursing over submodules.</p>
<p><b>--recurse-submodules-default=</b>(<b>yes</b>|<b>on-demand</b>)</p>
<p>This option is used internally to temporarily provide a non-negative default value for the <b>--recurse-submodules</b> option. All other methods of configuring fetch’s submodule recursion (such as settings in <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5) and <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)) override this option, as does specifying <b>--</b>[<b>no-</b>]<b>recurse-submodules</b> directly.</p>
<p><b>-u</b>, <b>--update-head-ok</b></p>
<p>By default <b>git</b> <b>fetch</b> refuses to update the head which corresponds to the current branch. This flag disables the check. This is purely for the internal use for <b>git</b> <b>pull</b> to communicate with <b>git</b> <b>fetch</b>, and unless you are implementing your own Porcelain you are not supposed to use it.</p>
<p><b>--upload-pack</b> <i>&lt;upload-pack&gt;</i></p>
<p>When given, and the repository to fetch from is handled by <b>git</b> <b>fetch-pack</b>, <b>--exec=</b><i>&lt;upload-pack&gt;</i> is passed to the command to specify non-default path for the command run on the other end.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Pass <b>--quiet</b> to <b>git-fetch-pack</b> and silence any other internally used git commands. Progress is not reported to the standard error stream.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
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
<p><i>&lt;group&gt;</i></p>
<p>A name referring to a list of repositories as the value of <b>remotes.</b><i>&lt;group&gt;</i> in the configuration file. (See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><i>&lt;refspec&gt;</i></p>
<p>Specifies which refs to fetch and which local refs to update. When no <i>&lt;refspec&gt;</i>s appear on the command line, the refs to fetch are read from <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> variables instead (see CONFIGURED REMOTE-TRACKING BRANCHES below).</p><p>The format of a <i>&lt;refspec&gt;</i> parameter is an optional plus <b>+</b>, followed by the source <i>&lt;src&gt;</i>, followed by a colon <b>:</b>, followed by the destination <i>&lt;dst&gt;</i>. The colon can be omitted when <i>&lt;dst&gt;</i> is empty. <i>&lt;src&gt;</i> is typically a ref, or a glob pattern with a single <b>*</b> that is used to match a set of refs, but it can also be a fully spelled hex object name.</p>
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
When the remote branch you want to fetch is known to be rewound and rebased regularly, it is expected that its new tip will not be a descendant of its previous tip (as stored in your remote-tracking branch the last time you fetched). You would want to use the <b>+</b> sign to indicate non-fast-forward updates will be needed for such branches. There is no way to determine or declare that a branch will be made available in a repository with this behavior; the pulling user simply must know this is the expected usage pattern for a branch.</p> <p><b>--stdin</b></p>
<p>Read refspecs, one per line, from stdin in addition to those provided as arguments. The &quot;tag <i>&lt;name&gt;</i>&quot; format is not supported.</p> <h2>GIT URLS</h2>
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
 <h2>CONFIGURED REMOTE-TRACKING BRANCHES</h2>
<p>You often interact with the same remote repository by regularly and repeatedly fetching from it. In order to keep track of the progress of such a remote repository, <b>git</b> <b>fetch</b> allows you to configure <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> configuration variables.</p>
<p>Typically such a variable may look like this:</p>
 <pre>[remote &quot;origin&quot;]
        fetch = +refs/heads/*:refs/remotes/origin/*</pre> 
<p>This configuration is used in two ways:</p>

<p>•When <b>git</b> <b>fetch</b> is run without specifying what branches and/or tags to fetch on the command line, e.g. <b>git</b> <b>fetch</b> <b>origin</b> or <b>git</b> <b>fetch</b>, <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> values are used as the refspecs—they specify which refs to fetch and which local refs to update. The example above will fetch all branches that exist in the <b>origin</b> (i.e. any ref that matches the left-hand side of the value, <b>refs/heads/*</b>) and update the corresponding remote-tracking branches in the <b>refs/remotes/origin/*</b> hierarchy.</p>

<p>•When <b>git</b> <b>fetch</b> is run with explicit branches and/or tags to fetch on the command line, e.g. <b>git</b> <b>fetch</b> <b>origin</b> <b>master</b>, the <i>&lt;refspec&gt;s</i> given on the command line determine what are to be fetched (e.g. <b>master</b> in the example, which is a short-hand for <b>master:</b>, which in turn means &quot;fetch the <b>master</b> branch but I do not explicitly say what remote-tracking branch to update with it from the command line&quot;), and the example command will fetch <i>only</i> the <b>master</b> branch. The <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> values determine which remote-tracking branch, if any, is updated. When used in this way, the <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> values do not have any effect in deciding <i>what</i> gets fetched (i.e. the values are not used as refspecs when the command-line lists refspecs); they are only used to decide <i>where</i> the refs that are fetched are stored by acting as a mapping.</p>
<p>The latter use of the <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> values can be overridden by giving the <b>--refmap=</b><i>&lt;refspec&gt;</i> parameter(s) on the command line.</p> <h2>PRUNING</h2>
<p>Git has a default disposition of keeping data unless it’s explicitly thrown away; this extends to holding onto local references to branches on remotes that have themselves deleted those branches.</p>
<p>If left to accumulate, these stale references might make performance worse on big and busy repos that have a lot of branch churn, and e.g. make the output of commands like <b>git</b> <b>branch</b> <b>-a</b> <b>--contains</b> <i>&lt;commit&gt;</i> needlessly verbose, as well as impacting anything else that’ll work with the complete set of known references.</p>
<p>These remote-tracking references can be deleted as a one-off with either of:</p>
 <pre># While fetching
$ git fetch --prune &lt;name&gt;
# Only prune, don't fetch
$ git remote prune &lt;name&gt;</pre> 
<p>To prune references as part of your normal workflow without needing to remember to run that, set <b>fetch.prune</b> globally, or <b>remote.</b><i>&lt;name&gt;</i><b>.prune</b> per-remote in the config. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>Here’s where things get tricky and more specific. The pruning feature doesn’t actually care about branches, instead it’ll prune local ←→ remote-references as a function of the refspec of the remote (see <i>&lt;refspec&gt;</i> and CONFIGURED REMOTE-TRACKING BRANCHES above).</p>
<p>Therefore if the refspec for the remote includes e.g. <b>refs/tags/*:refs/tags/*</b>, or you manually run e.g. <b>git</b> <b>fetch</b> <b>--prune</b> <i>&lt;name&gt;</i> &quot;refs/tags/*:refs/tags/*&quot; it won’t be stale remote tracking branches that are deleted, but any local tag that doesn’t exist on the remote.</p>
<p>This might not be what you expect, i.e. you want to prune remote <i>&lt;name&gt;</i>, but also explicitly fetch tags from it, so when you fetch from it you delete all your local tags, most of which may not have come from the <i>&lt;name&gt;</i> remote in the first place.</p>
<p>So be careful when using this with a refspec like <b>refs/tags/*:refs/tags/*</b>, or any other refspec which might map references from multiple remotes to the same local namespace.</p>
<p>Since keeping up-to-date with both branches and tags on the remote is a common use-case the <b>--prune-tags</b> option can be supplied along with <b>--prune</b> to prune local tags that don’t exist on the remote, and force-update those tags that differ. Tag pruning can also be enabled with <b>fetch.pruneTags</b> or <b>remote.</b><i>&lt;name&gt;</i><b>.pruneTags</b> in the config. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>The <b>--prune-tags</b> option is equivalent to having <b>refs/tags/*:refs/tags/*</b> declared in the refspecs of the remote. This can lead to some seemingly strange interactions:</p>
 <pre># These both fetch tags
$ git fetch --no-tags origin 'refs/tags/*:refs/tags/*'
$ git fetch --no-tags --prune-tags origin</pre> 
<p>The reason it doesn’t error out when provided without <b>--prune</b> or its config versions is for flexibility of the configured versions, and to maintain a 1=1 mapping between what the command line flags do, and what the configuration versions do.</p>
<p>It’s reasonable to e.g. configure <b>fetch.pruneTags=true</b> in <b>~/.gitconfig</b> to have tags pruned whenever <b>git</b> <b>fetch</b> <b>--prune</b> is run, without making every invocation of <b>git</b> <b>fetch</b> without <b>--prune</b> an error.</p>
<p>Pruning tags with <b>--prune-tags</b> also works when fetching a URL instead of a named remote. These will all prune tags not found on origin:</p>
 <pre>$ git fetch origin --prune --prune-tags
$ git fetch origin --prune 'refs/tags/*:refs/tags/*'
$ git fetch &lt;url-of-origin&gt; --prune --prune-tags
$ git fetch &lt;url-of-origin&gt; --prune 'refs/tags/*:refs/tags/*'</pre>  <h2>OUTPUT</h2>
<p>The output of &quot;git fetch&quot; depends on the transport method used; this section describes the output when fetching over the Git protocol (either locally or via ssh) and Smart HTTP protocol.</p>
<p>The status of the fetch is output in tabular form, with each line representing the status of a single ref. Each line is of the form:</p>
 <pre> &lt;flag&gt; &lt;summary&gt; &lt;from&gt; -&gt; &lt;to&gt; [&lt;reason&gt;]</pre> 
<p>When using <b>--porcelain</b>, the output format is intended to be machine-parseable. In contrast to the human-readable output formats it thus prints to standard output instead of standard error. Each line is of the form:</p>
 <pre>&lt;flag&gt; &lt;old-object-id&gt; &lt;new-object-id&gt; &lt;local-reference&gt;</pre> 
<p>The status of up-to-date refs is shown only if the <b>--verbose</b> option is used.</p>
<p>In compact output mode, specified with configuration variable fetch.output, if either entire <i>&lt;from&gt;</i> or <i>&lt;to&gt;</i> is found in the other string, it will be substituted with <b>*</b> in the other string. For example, <b>master</b> <b>-</b>&gt; <b>origin/master</b> becomes <b>master</b> <b>-</b>&gt; <b>origin/*</b>.</p>
<p>flag</p>
<p>A single character indicating the status of the ref:</p><p>(space)</p>
<p>for a successfully fetched fast-forward;</p>
<p><b>+</b></p>
<p>for a successful forced update;</p>
<p><b>-</b></p>
<p>for a successfully pruned ref;</p>
<p><b>t</b></p>
<p>for a successful tag update;</p>
<p><b>*</b></p>
<p>for a successfully fetched new ref;</p>
<p>!</p>
<p>for a ref that was rejected or failed to update; and</p>
<p><b>=</b></p>
<p>for a ref that was up to date and did not need fetching.</p> <p>summary</p>
<p>For a successfully fetched ref, the summary shows the old and new values of the ref in a form suitable for using as an argument to <b>git</b> <b>log</b> (this is <i>&lt;old&gt;</i><b>..</b><i>&lt;new&gt;</i> in most cases, and <i>&lt;old&gt;</i><b>...</b><i>&lt;new&gt;</i> for forced non-fast-forward updates).</p>
<p>from</p>
<p>The name of the remote ref being fetched from, minus its <b>refs/</b><i>&lt;type&gt;</i><b>/</b> prefix. In the case of deletion, the name of the remote ref is &quot;(none)&quot;.</p>
<p>to</p>
<p>The name of the local ref being updated, minus its <b>refs/</b><i>&lt;type&gt;</i><b>/</b> prefix.</p>
<p>reason</p>
<p>A human-readable explanation. In the case of successfully fetched refs, no explanation is needed. For a failed ref, the reason for failure is described.</p> <h2>EXAMPLES</h2>
<p>•Update the remote-tracking branches:</p> <pre>$ git fetch origin</pre> <p>The above command copies all branches from the remote <b>refs/heads/</b> namespace and stores them to the local <b>refs/remotes/origin/</b> namespace, unless the <b>remote.</b><i>&lt;repository&gt;</i><b>.fetch</b> option is used to specify a non-default refspec.</p> 
<p>•Using refspecs explicitly:</p> <pre>$ git fetch origin +seen:seen maint:tmp</pre> <p>This updates (or creates, as necessary) branches <b>seen</b> and <b>tmp</b> in the local repository by fetching from the branches (respectively) <b>seen</b> and <b>maint</b> from the remote repository.</p>
<p>The <b>seen</b> branch will be updated even if it does not fast-forward, because it is prefixed with a plus sign; <b>tmp</b> will not be.</p> 
<p>•Peek at a remote’s branch, without configuring the remote in your local repository:</p> <pre>$ git fetch git://git.kernel.org/pub/scm/git/git.git maint
$ git log FETCH_HEAD</pre> <p>The first command fetches the <b>maint</b> branch from the repository at <b>git://git.kernel.org/pub/scm/git/git.git</b> and the second command uses <b>FETCH_HEAD</b> to examine the branch with <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1). The fetched objects will eventually be removed by git’s built-in housekeeping (see <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1)).</p> <h2>SECURITY</h2>
<p>The fetch and push protocols are not designed to prevent one side from stealing data from the other repository that was not intended to be shared. If you have private data that you need to protect from a malicious peer, your best option is to store it in another repository. This applies to both clients and servers. In particular, namespaces on a server are not effective for read access control; you should only grant read access to a namespace to clients that you would trust with read access to the entire repository.</p>
<p>The known attack vectors are as follows:</p>

<p>1.The victim sends &quot;have&quot; lines advertising the IDs of objects it has that are not explicitly intended to be shared but can be used to optimize the transfer if the peer also has them. The attacker chooses an object ID X to steal and sends a ref to X, but isn’t required to send the content of X because the victim already has it. Now the victim believes that the attacker has X, and it sends the content of X back to the attacker later. (This attack is most straightforward for a client to perform on a server, by creating a ref to X in the namespace the client has access to and then fetching it. The most likely way for a server to perform it on a client is to &quot;merge&quot; X into a public branch and hope that the user does additional work on this branch and pushes it back to the server without noticing the merge.)</p>

<p>2.As in #1, the attacker chooses an object ID X to steal. The victim sends an object Y that the attacker already has, and the attacker falsely claims to have X and not Y, so the victim sends Y as a delta against X. The delta reveals regions of X that are similar to Y to the attacker.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>fetch.recurseSubmodules</b></p>
<p>This option controls whether <b>git</b> <b>fetch</b> (and the underlying fetch in <b>git</b> <b>pull</b>) will recursively fetch into populated submodules. This option can be set either to a boolean value or to <b>on-demand</b>. Setting it to a boolean changes the behavior of fetch and pull to recurse unconditionally into submodules when set to true or to not recurse at all when set to false. When set to <b>on-demand</b>, fetch and pull will only recurse into a populated submodule when its superproject retrieves a commit that updates the submodule’s reference. Defaults to <b>on-demand</b>, or to the value of <b>submodule.recurse</b> if set.</p>
<p><b>fetch.fsckObjects</b></p>
<p>If it is set to true, git-fetch-pack will check all fetched objects. See <b>transfer.fsckObjects</b> for what’s checked. Defaults to <b>false</b>. If not set, the value of <b>transfer.fsckObjects</b> is used instead.</p>
<p><b>fetch.fsck.</b><i>&lt;msg-id&gt;</i></p>
<p>Acts like <b>fsck.</b><i>&lt;msg-id&gt;</i>, but is used by <b><a href="/docs/linux/man/1-git-fetch-pack/">git-fetch-pack</a></b>(1) instead of <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1). See the <b>fsck.</b><i>&lt;msg-id&gt;</i> documentation for details.</p>
<p><b>fetch.fsck.skipList</b></p>
<p>Acts like <b>fsck.skipList</b>, but is used by <b><a href="/docs/linux/man/1-git-fetch-pack/">git-fetch-pack</a></b>(1) instead of <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1). See the <b>fsck.skipList</b> documentation for details.</p>
<p><b>fetch.unpackLimit</b></p>
<p>If the number of objects fetched over the Git native transfer is below this limit, then the objects will be unpacked into loose object files. However if the number of received objects equals or exceeds this limit then the received pack will be stored as a pack, after adding any missing delta bases. Storing the pack from a push can make the push operation complete faster, especially on slow filesystems. If not set, the value of <b>transfer.unpackLimit</b> is used instead.</p>
<p><b>fetch.prune</b></p>
<p>If true, fetch will automatically behave as if the <b>--prune</b> option was given on the command line. See also <b>remote.</b><i>&lt;name&gt;</i><b>.prune</b> and the PRUNING section of <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</p>
<p><b>fetch.pruneTags</b></p>
<p>If true, fetch will automatically behave as if the <b>refs/tags/*:refs/tags/*</b> refspec was provided when pruning, if not set already. This allows for setting both this option and <b>fetch.prune</b> to maintain a 1=1 mapping to upstream refs. See also <b>remote.</b><i>&lt;name&gt;</i><b>.pruneTags</b> and the PRUNING section of <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</p>
<p><b>fetch.all</b></p>
<p>If true, fetch will attempt to update all available remotes. This behavior can be overridden by passing <b>--no-all</b> or by explicitly specifying one or more remote(s) to fetch from. Defaults to <b>false</b>.</p>
<p><b>fetch.output</b></p>
<p>Control how ref update status is printed. Valid values are <b>full</b> and <b>compact</b>. Default value is <b>full</b>. See the OUTPUT section in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) for details.</p>
<p><b>fetch.negotiationAlgorithm</b></p>
<p>Control how information about the commits in the local repository is sent when negotiating the contents of the packfile to be sent by the server. Set to <b>consecutive</b> to use an algorithm that walks over consecutive commits checking each one. Set to <b>skipping</b> to use an algorithm that skips commits in an effort to converge faster, but may result in a larger-than-necessary packfile; or set to <b>noop</b> to not send any information at all, which will almost certainly result in a larger-than-necessary packfile, but will skip the negotiation step. Set to <b>default</b> to override settings made previously and use the default behaviour. The default is normally <b>consecutive</b>, but if <b>feature.experimental</b> is <b>true</b>, then the default is <b>skipping</b>. Unknown values will cause <b>git</b> <b>fetch</b> to error out.</p><p>See also the <b>--negotiate-only</b> and <b>--negotiation-restrict</b> options to <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</p> <p><b>fetch.showForcedUpdates</b></p>
<p>Set to <b>false</b> to enable <b>--no-show-forced-updates</b> in <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) and <b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1) commands. Defaults to <b>true</b>.</p>
<p><b>fetch.parallel</b></p>
<p>Specifies the maximal number of fetch operations to be run in parallel at a time (submodules, or remotes when the <b>--multiple</b> option of <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1) is in effect).</p><p>A value of 0 will give some reasonable default. If unset, it defaults to 1.</p>
<p>For submodules, this setting can be overridden using the <b>submodule.fetchJobs</b> config setting.</p> <p><b>fetch.writeCommitGraph</b></p>
<p>Set to true to write a commit-graph after every <b>git</b> <b>fetch</b> command that downloads a pack-file from a remote. Using the <b>--split</b> option, most executions will create a very small commit-graph file on top of the existing commit-graph file(s). Occasionally, these files will merge and the write may take longer. Having an updated commit-graph file helps performance of many Git commands, including <b>git</b> <b>merge-base</b>, <b>git</b> <b>push</b> <b>-f</b>, and <b>git</b> <b>log</b> <b>--graph</b>. Defaults to <b>false</b>.</p>
<p><b>fetch.bundleURI</b></p>
<p>This value stores a URI for downloading Git object data from a bundle URI before performing an incremental fetch from the origin Git server. This is similar to how the <b>--bundle-uri</b> option behaves in <b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1). <b>git</b> <b>clone</b> <b>--bundle-uri</b> will set the <b>fetch.bundleURI</b> value if the supplied bundle URI contains a bundle list that is organized for incremental fetches.</p><p>If you modify this value and your repository has a <b>fetch.bundleCreationToken</b> value, then remove that <b>fetch.bundleCreationToken</b> value before fetching from the new bundle URI.</p> <p><b>fetch.bundleCreationToken</b></p>
<p>When using <b>fetch.bundleURI</b> to fetch incrementally from a bundle list that uses the &quot;<b>creationToken</b>&quot; heuristic, this config value stores the maximum <b>creationToken</b> value of the downloaded bundles. This value is used to prevent downloading bundles in the future if the advertised <b>creationToken</b> is not strictly larger than this value.</p><p>The creation token values are chosen by the provider serving the specific bundle URI. If you modify the URI at <b>fetch.bundleURI</b>, then be sure to remove the value for the <b>fetch.bundleCreationToken</b> value before fetching.</p> <h2>BUGS</h2>
<p>Using <b>--recurse-submodules</b> can only fetch new commits in submodules that are present locally e.g. in <b>$GIT_DIR/modules/</b>. If the upstream adds a new submodule, that submodule cannot be fetched until it is cloned e.g. by <b>git</b> <b>submodule</b> <b>update</b>. This is expected to be fixed in a future Git version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-pull/">git-pull</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
