---
title: "hub-issue(1)"
name: "hub-issue"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-issue/"
description: "hub-issue – Manage GitHub Issues for the current repository."
---

<p>hub-issue – Manage GitHub Issues for the current repository.</p> <h2>SYNOPSIS</h2>
<pre><code>hub issue [-a ASSIGNEE] [-c CREATOR] [-@ USER] [-s STATE] [-f FORMAT] [-M MILESTONE] [-l LABELS] [-d DATE] [-o SORT_KEY [-^]] [-L LIMIT]
hub issue show [-f FORMAT] NUMBER
hub issue create [-oc] [-m MESSAGE|-F FILE] [--edit] [-a USERS] [-M MILESTONE] [-l LABELS]
hub issue update NUMBER [-m MESSAGE|-F FILE] [--edit] [-a USERS] [-M MILESTONE] [-l LABELS] [-s STATE]
hub issue labels [--color]
hub issue transfer NUMBER REPO</code></pre><h2>COMMANDS</h2>
<p>With no arguments, show a list of open issues.</p>
<p><i>show</i></p>
<p>Show an existing issue specified by <i>NUMBER</i>.</p>
<p><i>create</i></p>
<p>Open an issue in the current repository.</p>
<p><i>update</i></p>
<p>Update fields of an existing issue specified by <i>NUMBER</i>. Use <b>--edit</b> to edit the title and message interactively in the text editor.</p>
<p><i>labels</i></p>
<p>List the labels available in this repository.</p>
<p><i>transfer</i></p>
<p>Transfer an issue to another repository.</p> <h2>OPTIONS</h2>
<p>-a, --assignee <i>ASSIGNEE</i></p>
<p>In list mode, display only issues assigned to <i>ASSIGNEE</i>.</p>
<p>-a, --assign <i>USERS</i></p>
<p>A comma-separated list of GitHub handles to assign to the created issue.</p>
<p>-c, --creator <i>CREATOR</i></p>
<p>Display only issues created by <i>CREATOR</i>.</p>
<p>-@, --mentioned <i>USER</i></p>
<p>Display only issues mentioning <i>USER</i>.</p>
<p>-s, --state <i>STATE</i></p>
<p>Display issues with state <i>STATE</i> (default: &quot;open&quot;).</p>
<p>-f, --format <i>FORMAT</i></p>
<p>Pretty print the contents of the issues using format <i>FORMAT</i> (default: &quot;%sC%&gt;(8)%i%Creset %t% l%n&quot;). See the &quot;PRETTY FORMATS&quot; section of <a href="/docs/linux/man/1-git-log/">git-log</a>(1) for some additional details on how placeholders are used in format. The available placeholders for issues are:</p><p>%I: issue number</p>
<p>%i: issue number prefixed with &quot;#&quot;</p>
<p>%U: the URL of this issue</p>
<p>%S: state (i.e. &quot;open&quot;, &quot;closed&quot;)</p>
<p>%sC: set color to red or green, depending on issue state.</p>
<p>%t: title</p>
<p>%l: colored labels</p>
<p>%L: raw, comma-separated labels</p>
<p>%b: body</p>
<p>%au: login name of author</p>
<p>%as: comma-separated list of assignees</p>
<p>%Mn: milestone number</p>
<p>%Mt: milestone title</p>
<p>%NC: number of comments</p>
<p>%Nc: number of comments wrapped in parentheses, or blank string if zero.</p>
<p>%cD: created date-only (no time of day)</p>
<p>%cr: created date, relative</p>
<p>%ct: created date, UNIX timestamp</p>
<p>%cI: created date, ISO 8601 format</p>
<p>%uD: updated date-only (no time of day)</p>
<p>%ur: updated date, relative</p>
<p>%ut: updated date, UNIX timestamp</p>
<p>%uI: updated date, ISO 8601 format</p>
<p>%n: newline</p>
<p>%%: a literal %</p> <p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p>
<p>-m, --message <i>MESSAGE</i></p>
<p>The text up to the first blank line in <i>MESSAGE</i> is treated as the issue title, and the rest is used as issue description in Markdown format.</p><p>When multiple <b>--message</b> are passed, their values are concatenated with a blank line in-between.</p>
<p>When neither <b>--message</b> nor <b>--file</b> were supplied to <b>issue create</b>, a text editor will open to author the title and description in.</p> <p>-F, --file <i>FILE</i></p>
<p>Read the issue title and description from <i>FILE</i>. Pass &quot;-&quot; to read from standard input instead. See <b>--message</b> for the formatting rules.</p>
<p>-e, --edit</p>
<p>Open the issue title and description in a text editor before submitting. This can be used in combination with <b>--message</b> or <b>--file</b>.</p>
<p>-o, --browse</p>
<p>Open the new issue in a web browser.</p>
<p>-c, --copy</p>
<p>Put the URL of the new issue to clipboard instead of printing it.</p>
<p>-M, --milestone <i>NAME</i></p>
<p>Display only issues for a GitHub milestone with the name <i>NAME</i>.</p><p>When opening an issue, add this issue to a GitHub milestone with the name <i>NAME</i>. Passing the milestone number is deprecated.</p> <p>-l, --labels <i>LABELS</i></p>
<p>Display only issues with certain labels.</p><p>When opening an issue, add a comma-separated list of labels to this issue.</p> <p>-d, --since <i>DATE</i></p>
<p>Display only issues updated on or after <i>DATE</i> in ISO 8601 format.</p>
<p>-o, --sort <i>KEY</i></p>
<p>Sort displayed issues by &quot;created&quot; (default), &quot;updated&quot; or &quot;comments&quot;.</p>
<p>-^ --sort-ascending</p>
<p>Sort by ascending dates instead of descending.</p>
<p>-L, --limit <i>LIMIT</i></p>
<p>Display only the first <i>LIMIT</i> issues.</p>
<p>--include-pulls</p>
<p>Include pull requests as well as issues.</p>
<p>--color</p>
<p>Enable colored output for labels list.</p> <h2>SEE ALSO</h2>
<p>hub-pr(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
