---
title: "hub-ci-status(1)"
name: "hub-ci-status"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-ci-status/"
description: "hub-ci-status – Display status of GitHub checks for a commit."
---

<p>hub-ci-status – Display status of GitHub checks for a commit.</p> <h2>SYNOPSIS</h2>
<pre><code>hub ci-status [-v] [COMMIT]</code></pre><h2>OPTIONS</h2>
<p>-v, --verbose</p>
<p>Print detailed report of all status checks and their URLs.</p>
<p>-f, --format <i>FORMAT</i></p>
<p>Pretty print all status checks using <i>FORMAT</i> (implies <b>--verbose</b>). See the &quot;PRETTY FORMATS&quot; section of <a href="/docs/linux/man/1-git-log/">git-log</a>(1) for some additional details on how placeholders are used in format. The available placeholders for checks are:</p><p>%U: the URL of this status check</p>
<p>%S: check state (e.g. &quot;success&quot;, &quot;failure&quot;)</p>
<p>%sC: set color to red, green, or yellow, depending on state</p>
<p>%t: name of the status check</p> <p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p>
<p><i>COMMIT</i></p>
<p>A commit SHA or branch name (default: &quot;HEAD&quot;).</p><p>Possible outputs and exit statuses:</p>
<ul> <li>success, neutral: 0  </li> <li>failure, error, action_required, cancelled, timed_out: 1  </li> <li>pending: 2</li>
</ul> <h2>SEE ALSO</h2>
<p>hub-pull-request(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
