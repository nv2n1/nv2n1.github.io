---
title: "hub-pr(1)"
name: "hub-pr"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-pr/"
description: "hub-pr – Manage GitHub Pull Requests for the current repository."
---

<p>hub-pr – Manage GitHub Pull Requests for the current repository.</p> <h2>SYNOPSIS</h2>
<pre><code>hub pr list [-s STATE] [-h HEAD] [-b BASE] [-o SORT_KEY [-^]] [-f FORMAT] [-L LIMIT]
hub pr checkout PR-NUMBER [BRANCH]
hub pr show [-uc] [-f FORMAT] [-h HEAD]
hub pr show [-uc] [-f FORMAT] PR-NUMBER</code></pre><h2>COMMANDS</h2>
<p><i>list</i></p>
<p>List pull requests in the current repository.</p>
<p><i>checkout</i></p>
<p>Check out the head of a pull request in a new branch.</p><p>To update the pull request with new commits, use <b>git push</b>.</p> <p><i>show</i></p>
<p>Open a pull request page in a web browser. When no <i>PR-NUMBER</i> is specified, <i>HEAD</i> is used to look up open pull requests and defaults to the current branch name. With <b>--format</b>, print information about the pull request instead of opening it.</p> <h2>OPTIONS</h2>
<p>-s, --state <i>STATE</i></p>
<p>Filter pull requests by <i>STATE</i>. Supported values are: &quot;open&quot; (default), &quot;closed&quot;, &quot;merged&quot;, or &quot;all&quot;.</p>
<p>-h, --head <i>BRANCH</i></p>
<p>Show pull requests started from the specified head <i>BRANCH</i>. The &quot;OWNER:BRANCH&quot; format must be used for pull requests from forks.</p>
<p>-b, --base <i>BRANCH</i></p>
<p>Show pull requests based off the specified <i>BRANCH</i>.</p>
<p>-f, --format <i>FORMAT</i></p>
<p>Pretty print the list of pull requests using format <i>FORMAT</i> (default: &quot;%pC%&gt;(8)%i%Creset %t% l%n&quot;). See the &quot;PRETTY FORMATS&quot; section of <a href="/docs/linux/man/1-git-log/">git-log</a>(1) for some additional details on how placeholders are used in format. The available placeholders are:</p><p>%I: pull request number</p>
<p>%i: pull request number prefixed with &quot;#&quot;</p>
<p>%U: the URL of this pull request</p>
<p>%S: state (&quot;open&quot; or &quot;closed&quot;)</p>
<p>%pS: pull request state (&quot;open&quot;, &quot;draft&quot;, &quot;merged&quot;, or &quot;closed&quot;)</p>
<p>%sC: set color to red or green, depending on state</p>
<p>%pC: set color according to pull request state</p>
<p>%t: title</p>
<p>%l: colored labels</p>
<p>%L: raw, comma-separated labels</p>
<p>%b: body</p>
<p>%B: base branch</p>
<p>%sB: base commit SHA</p>
<p>%H: head branch</p>
<p>%sH: head commit SHA</p>
<p>%sm: merge commit SHA</p>
<p>%au: login name of author</p>
<p>%as: comma-separated list of assignees</p>
<p>%rs: comma-separated list of requested reviewers</p>
<p>%Mn: milestone number</p>
<p>%Mt: milestone title</p>
<p>%cD: created date-only (no time of day)</p>
<p>%cr: created date, relative</p>
<p>%ct: created date, UNIX timestamp</p>
<p>%cI: created date, ISO 8601 format</p>
<p>%uD: updated date-only (no time of day)</p>
<p>%ur: updated date, relative</p>
<p>%ut: updated date, UNIX timestamp</p>
<p>%uI: updated date, ISO 8601 format</p>
<p>%mD: merged date-only (no time of day)</p>
<p>%mr: merged date, relative</p>
<p>%mt: merged date, UNIX timestamp</p>
<p>%mI: merged date, ISO 8601 format</p>
<p>%n: newline</p>
<p>%%: a literal %</p> <p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p>
<p>-o, --sort <i>KEY</i></p>
<p>Sort displayed pull requests by &quot;created&quot; (default), &quot;updated&quot;, &quot;popularity&quot;, or &quot;long-running&quot;.</p>
<p>-^, --sort-ascending</p>
<p>Sort by ascending dates instead of descending.</p>
<p>-L, --limit <i>LIMIT</i></p>
<p>Display only the first <i>LIMIT</i> pull requests.</p>
<p>-u, --url</p>
<p>Print the pull request URL instead of opening it.</p>
<p>-c, --copy</p>
<p>Put the pull request URL to clipboard instead of opening it.</p> <h2>SEE ALSO</h2>
<p>hub-issue(1), hub-pull-request(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
