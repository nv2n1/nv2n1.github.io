---
title: "hub-pull-request(1)"
name: "hub-pull-request"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-pull-request/"
description: "hub-pull-request – Create a GitHub Pull Request."
---

<p>hub-pull-request – Create a GitHub Pull Request.</p> <h2>SYNOPSIS</h2>
<pre><code>hub pull-request [-focpd] [-b BASE] [-h HEAD] [-r REVIEWERS ] [-a ASSIGNEES] [-M MILESTONE] [-l LABELS]
hub pull-request -m MESSAGE [--edit]
hub pull-request -F FILE [--edit]
hub pull-request -i ISSUE</code></pre><h2>OPTIONS</h2>
<p>-f, --force</p>
<p>Skip the check for unpushed commits.</p>
<p>-m, --message <i>MESSAGE</i></p>
<p>The text up to the first blank line in <i>MESSAGE</i> is treated as the pull request title, and the rest is used as pull request description in Markdown format.</p><p>When multiple <b>--message</b> are passed, their values are concatenated with a blank line in-between.</p>
<p>When neither <b>--message</b> nor <b>--file</b> were supplied, a text editor will open to author the title and description in.</p> <p>--no-edit</p>
<p>Use the message from the first commit on the branch as pull request title and description without opening a text editor.</p>
<p>-F, --file <i>FILE</i></p>
<p>Read the pull request title and description from <i>FILE</i>. Pass &quot;-&quot; to read from standard input instead. See <b>--message</b> for the formatting rules.</p>
<p>-e, --edit</p>
<p>Open the pull request title and description in a text editor before submitting. This can be used in combination with <b>--message</b> or <b>--file</b>.</p>
<p>-i, --issue <i>ISSUE</i></p>
<p>Convert <i>ISSUE</i> (referenced by its number) to a pull request.</p><p>You can only convert issues authored by you or that which you have admin rights over. In most workflows it is not necessary to convert issues to pull requests; you can simply reference the original issue in the body of the new pull request.</p> <p>-o, --browse</p>
<p>Open the new pull request in a web browser.</p>
<p>-c, --copy</p>
<p>Put the URL of the new pull request to clipboard instead of printing it.</p>
<p>-p, --push</p>
<p>Push the current branch to <i>HEAD</i> before creating the pull request.</p>
<p>-b, --base <i>BASE</i></p>
<p>The base branch in the &quot;[<i>OWNER</i>:]<i>BRANCH</i>&quot; format. Defaults to the default branch of the upstream repository (usually &quot;master&quot;).</p><p>See the &quot;CONVENTIONS&quot; section of <a href="/docs/linux/man/1-hub/">hub</a>(1) for more information on how hub selects the defaults in case of multiple git remotes.</p> <p>-h, --head <i>HEAD</i></p>
<p>The head branch in &quot;[<i>OWNER</i>:]<i>BRANCH</i>&quot; format. Defaults to the currently checked out branch.</p>
<p>-r, --reviewer <i>USERS</i></p>
<p>A comma-separated list (no spaces around the comma) of GitHub handles to request a review from.</p>
<p>-a, --assign <i>USERS</i></p>
<p>A comma-separated list (no spaces around the comma) of GitHub handles to assign to this pull request.</p>
<p>-M, --milestone <i>NAME</i></p>
<p>The milestone name to add to this pull request. Passing the milestone number is deprecated.</p>
<p>-l, --labels <i>LABELS</i></p>
<p>A comma-separated list (no spaces around the comma) of labels to add to this pull request. Labels will be created if they do not already exist.</p>
<p>-d, --draft</p>
<p>Create the pull request as a draft.</p>
<p>--no-maintainer-edits</p>
<p>When creating a pull request from a fork, this disallows projects maintainers from being able to push to the head branch of this fork. Maintainer edits are allowed by default.</p> <h2>EXAMPLES</h2> <pre>$ hub pull-request
[ opens a text editor for writing title and message ]
[ creates a pull request for the current branch ]
$ hub pull-request --base OWNER:master --head MYUSER:my-branch
[ creates a pull request with explicit base and head branches ]
$ hub pull-request --browse -m &quot;My title&quot;
[ creates a pull request with the given title and opens it in a browser ]
$ hub pull-request -F - --edit &lt; path/to/message-template.md
[ further edit the title and message received on standard input ]</pre> <h2>CONFIGURATION</h2>
<p><b>HUB_RETRY_TIMEOUT</b></p>
<p>The maximum time to keep retrying after HTTP 422 on <b>--push</b> (default: 9).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1), hub-merge(1), hub-checkout(1)</p>
