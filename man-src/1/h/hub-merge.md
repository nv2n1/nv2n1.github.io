---
title: "hub-merge(1)"
name: "hub-merge"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-merge/"
description: "hub-merge – Merge a pull request locally with a message like the GitHub Merge Button."
---

<p>hub-merge – Merge a pull request locally with a message like the GitHub Merge Button.</p> <h2>SYNOPSIS</h2>
<p>hub merge PULLREQ-URL</p><p>This creates a local merge commit in the current branch, but does not actually change the state of the pull request. However, the pull request will get auto-closed and marked as "merged" as soon as the newly created merge commit is pushed to the default branch of the remote repository.</p><h2>EXAMPLES</h2> <pre>$ hub merge https://github.com/jingweno/gh/pull/73
&gt; git fetch origin refs/pull/73/head
&gt; git merge FETCH_HEAD --no-ff -m &quot;Merge pull request #73 from jingweno/feature...&quot;</pre> <h2>SEE ALSO</h2>
<p>hub-checkout(1), <a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-merge/">git-merge</a>(1)</p>
