---
title: "gcli-pulls(1)"
name: "gcli-pulls"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-pulls/"
description: "gcli pulls – Manage Pull Requests on Git Forges"
---

<p><code>gcli pulls</code> – Manage Pull Requests on Git Forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli pulls</code></td> <td>[<var>forge-path</var>] [<code>-a</code>] [<code>-A</code> <var>author</var>] [<code>-L</code> <var>label</var>] [<code>-M</code> <var>milestone</var>] [<code>-s</code>] [<code>-n</code> <var>n</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<var>search-terms...</var>]</td> </tr>
</table><table> <tr> <td><code>gcli pulls</code></td> <td>[<var>forge-path</var>] <code>-i</code> <var>pr</var> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <var>actions...</var></td> </tr>
</table><table> <tr> <td><code>gcli pulls</code></td> <td>[<var>forge-path</var>] <code>create</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-t</code> <var>branch</var>] [<code>-f</code> <var>owner:branch</var>] [<code>-y</code>] [<code>-R</code> <var>reviewer</var>] [<code>-T</code> <var>template</var>] [<var>PR title...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli pulls</code> to list, create, edit or delete Pull Requests (PRs) in repositories on various <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitLab, Gitea or GitHub. Without any action specified, <code>gcli pulls</code> will list open PRs in the given or auto-detected repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>List PRs in the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>List PRs in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-A</code>, <code>--author</code> <var>author</var></dt> 
<dd>Filter pull requests by the given author. <p>Note that the implementation is somewhat limited on GitHub and Gitea since the respective API does not allow off-loading the filtering to its side. Due to this fact using this option may take an increased amount of time because <code>gcli pulls</code> needs to iterate all the fetched data and filter out the requested information.</p> </dd> 
<dt><code>-L</code>, <code>--label</code> <var>label</var></dt> 
<dd>Filter pull requests by the given label. See the notes about the <code>-A</code> option above - the same reasoning applies to this option.</dd> 
<dt><code>-M</code>, <code>--milestone</code> <var>milestone</var></dt> 
<dd>Filter pull requests by the given milestone. See the notes about the <code>-A</code> option above - the same reasoning applies to this option.</dd> 
<dt><code>-a</code></dt> 
<dd>List all PRs, including closed and merged ones. Cannot be combined with actions. This does not affect the <code>-n</code> option. Note that this flag has a different meaning in the <code>create</code> subcommand. See SUBCOMMANDS for more information.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> pull requests. Default: 30. If <var>n</var> is set to -1 this will fetch all pull requests. Note that on large repositories fetching all pull requests can take a considerable amount of time and may result in rate limiting by the respective API.</dd> 
<dt><code>-i</code>, <code>--id</code> <var>PR</var></dt> 
<dd>execute the given <var>actions</var> on the specified <var>PR</var>.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Create a new PR in the given or auto-detected repository. The editor will come up and ask you to enter the PR message. <p>If the pull request submission has failed, gcli will store the entered message in a file called gcli_message. Whenever this file exists in the current working directory, gcli will ask you whether you wish to recall its contents for the pull request message.</p> <p>When the title is omitted gcli will interactively prompt the various options listed below, including the title.</p> <p>The following flags can be specified:</p> <dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Specify the owner of the repository where the PR is to be created.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repository</var></dt> 
<dd>Specify the name of the repository where the PR is to be created.</dd> 
<dt><code>-t</code>, <code>--to</code> <var>branch</var></dt> 
<dd>The target (base) branch of the PR. This is the branch the commits are to be merged into. You may omit this flag if you have set pr.base in your .gcli config file.</dd> 
<dt><code>-f</code>, <code>--from</code> <var>owner:branch</var></dt> 
<dd>The source (head) branch of the PR. This is the branch that contains the commits that are to be merged into the target repository. You may omit this flag and gcli will try to infer this information.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before creating the PR. Assume yes.</dd> 
<dt><code>-a</code>, <code>--automerge</code></dt> 
<dd>Enable the automerge feature when creating the PR.</dd> 
<dt><code>-R</code>, <code>--reviewer</code> <var>reviewer</var></dt> 
<dd>Add the given <var>reviewer</var> as a reviewer for the pull request that is to be created. To add multiple people as reviewers specify this option more than once, one for each reviewer.</dd> 
<dt><code>-T</code>, <code>--template</code> <var>template</var></dt> 
<dd>Use the provided <var>template</var> as a template for the PR message. The template file is going to be loaded into the editor to let you edit it further.</dd> 
<dt><var>PR Title...</var></dt> 
<dd>The title of the Pull Request or Merge Request.</dd> </dl> </dd>
</dl> <h2>ACTIONS</h2>
<p><var>actions...</var> may be one or more of the following:</p>
<dl> 
<dt><code>all</code></dt> 
<dd>Get all the relevant information about a PR. The following actions are implied: <code>status</code>, <code>op</code>, <code>commits and</code> <code>ci</code>.</dd> 
<dt><code>checkout</code></dt> 
<dd>Do a git checkout of the head branch associated with this pull request. This requires that <a href="/docs/linux/man/1-git/">git</a>(1) is available in the <code>PATH</code> and that the current working directory resides within a clone of the target repository.</dd> 
<dt><code>commits</code></dt> 
<dd>Print the list of commits associated with the Pull Requests.</dd> 
<dt><code>comments</code></dt> 
<dd>Print a list of comments under the PR.</dd> 
<dt><code>status</code></dt> 
<dd>Print metadata of the commit such as the ID, head and base branch etc.</dd> 
<dt><code>op</code></dt> 
<dd>Print the original post of the Pull Request.</dd> 
<dt><code>ci</code></dt> 
<dd>Print a list of checks that ran on the PR (GitLab Pipelines and GitHub CI).</dd> 
<dt><code>diff</code></dt> 
<dd>Print a diff of the changes attached to the PR. This can be piped into <a href="/docs/linux/man/1-patch/">patch</a>(1) or <a href="/docs/linux/man/1-git-apply/">git-apply</a>(1).</dd> 
<dt><code>close</code></dt> 
<dd>Close the PR.</dd> 
<dt><code>reopen</code></dt> 
<dd>Reopen a closed PR.</dd> 
<dt><code>merge</code> [<var>options</var>]</dt> 
<dd>Merge the PR. The source branch is deleted by default unless you set the “pr.inhibit-delete-source-branch” option to yes in your .gcli file. You may supply the following options: <dl> 
<dt><code>--squash</code>, <code>-s</code></dt> 
<dd>Squash the commits before merging.</dd> 
<dt><code>--inhibit-delete</code>, <code>-D</code></dt> 
<dd>Delete the source branch after merging.</dd> </dl> </dd> 
<dt><code>milestone</code> <var>milestone-id</var></dt> 
<dd>Assign the pull request to the given <var>milestone-id</var>.</dd> 
<dt><code>milestone</code> <code>-d</code></dt> 
<dd>Clear a set milestone on the pull request.</dd> 
<dt><code>notes</code></dt> 
<dd>Alias for the <code>comments</code> action that prints a list of comments associated with the PR.</dd> 
<dt><code>labels</code> [<var>options</var>]</dt> 
<dd>The following options can be specified more than once: <dl> 
<dt>add <var>label</var></dt> 
<dd>Add the given label to the pull request.</dd> 
<dt>remove <var>label</var></dt> 
<dd>Remove the given label from the pull request.</dd> </dl> </dd> 
<dt><code>title</code> <var>new-title</var></dt> 
<dd>Change the title of the pull request to <var>new-title</var>.</dd> 
<dt><code>review</code></dt> 
<dd>Review the pull request. See gcli-pulls-review(1) for more details on this action.</dd> 
<dt><code>assign</code> <var>user</var></dt> 
<dd>Assign the pull request to the given <var>user</var>.</dd> 
<dt><code>open</code></dt> 
<dd>Open the PR in a web browser using <a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1).</dd> 
<dt><code>reviews</code></dt> 
<dd>List reviews of this pull request.</dd> 
<dt><code>discussions</code></dt> 
<dd>Print the review discussions in a threaded form. This is currently only implemented for GitHub.</dd> 
<dt><code>approve</code> [<var>options</var>]</dt> 
<dd>Give your approval on the pull request. You may supply the following options: <dl> 
<dt><code>--yes</code>, <code>-y</code></dt> 
<dd>Do not ask for confirmation.</dd> 
<dt><code>--template</code>, <code>-T</code> <var>file</var></dt> 
<dd>Use the <var>file</var> as a template for the approval message. When used with <code>--yes</code> this will make the approval non-interactive.</dd> </dl> </dd> 
<dt><code>unapprove</code> [<var>options</var>]</dt> 
<dd>Revoke your approval on the pull request. For allowed options see <code>approve</code>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of open PRs in the current project:</p> <pre>$ gcli pulls</pre> <p>Create a new PR and let gcli interactively prompt you for details:</p> <pre>$ gcli pr create</pre> <p>Create a new PR in the current Project, the head is the currently checked out branch of git. See <a href="/docs/linux/man/1-git-status/">git-status</a>(1) The base will be what pr.base in .gcli is set to.</p> <pre>$ gcli pulls create &quot;summary here&quot;</pre> <p>Print both a summary and comments of PR 11 in herrhotzenplotz/gcli:</p> <pre>$ gcli pulls -o herrhotzenplotz -r gcli -i 11 all comments</pre> <p>Merge PR 42 in the upstream repository:</p> <pre>$ gcli pulls -i 42 merge</pre> <p>Note that you could also pull the PR head and merge it manually into the base branch. Assuming trunk is the base branch:</p> <pre>$ git fetch upstream pull/42/head:42-review
$ git checkout 42-review
$ &lt;make etc&gt;
$ git checkout trunk
$ git merge --no-ff 42-review</pre> <p>List pull requests that have the “bug” label:</p> <pre>$ gcli pulls -L bug</pre> <p>List pull requests that are associated with the milestone “version420”:</p> <pre>$ gcli pulls -M version420</pre> <p>Change the title of pull request #42 on GitHub to “This is the new title”:</p> <pre>$ gcli -t github pulls -i 42 title &quot;This is the new title&quot;</pre> <p>Same command as above, but with abbreviated pulls subcommand:</p> <pre>$ gcli -t github pu -i 42 title &quot;This is the new title&quot;</pre> <p>List open PRs in herrhotzenplotz/gcli on GitHub using the forge path shorthand:</p> <pre>$ gcli pulls gh:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), <a href="/docs/linux/man/1-git-merge/">git-merge</a>(1), <a href="/docs/linux/man/1-git-branch/">git-branch</a>(1), gcli(1), <a href="/docs/linux/man/1-patch/">patch</a>(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
