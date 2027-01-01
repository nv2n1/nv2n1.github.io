---
title: "git-dag(1)"
name: "git-dag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-dag/"
description: "git-dag – The sleek and powerful Git history browser"
---

<p>git-dag – The sleek and powerful Git history browser</p> <h2>SYNOPSIS</h2>
<pre><code>git dag [options] [&lt;revision-range&gt;] [[--] [&lt;path&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p><i>git-dag</i> is an advanced Git history visualizer that presents <b>git log</b>'s powerful features in an easy to use graphical interface.</p> <h2>OPTIONS</h2> <h3><b>&lt;revision-range&gt;</b></h3>
<p>Show only commits in the specified revision range. When no <b>&lt;revision-range&gt;</b> is specified, it defaults to <b>HEAD</b> (i.e. the whole history leading to the current commit).</p>
<p><b>origin..HEAD</b> specifies all the commits reachable from the current commit (i.e. <b>HEAD</b>), but not from <b>origin</b>.</p>
<p>For a complete list of ways to spell <b>&lt;revision-range&gt;</b>, see the Specifying Ranges section of <a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a>(7) &lt;https://git-scm.com/docs/gitrevisions&gt; (<b>man gitrevisions</b>).</p> <h3><b>--prompt</b></h3>
<p>Prompt for a Git repository instead of using the current directory.</p> <h3><b>-r,</b> <b>--repo</b> <b>&lt;path&gt;</b></h3>
<p>Open the git repository located at <b>&lt;path&gt;</b>. Defaults to the current directory.</p> <h3><b>--version</b></h3>
<p>Print the version number and exit.</p> <h3><b>-h,</b> <b>--help</b></h3>
<p>Show usage and optional arguments.</p> <h2>LOG ARGUMENTS</h2>
<p>The <b>Log</b> text field allows you to pass arguments to <i>git log</i>. This can be used to filter the displayed history, for example entering <i>main -- Makefile</i> will display only commits on the <i>main</i> branch that touch the <i>Makefile</i>.</p>
<p>The <i>Log</i> text field lets you interactively edit and replace the <b>[&lt;revision-range&gt;] [[--] [&lt;path&gt;...]]</b> arguments that were initially specified on the command-line.</p> <h2>CONTEXT-MENU ACTIONS</h2>
<p>The right-click menu can be used to perform various actions. All actions operate on the selected commit.</p>
<p>You can create branches and tags, cherry-pick commits, save patches, export tarballs, and grab files from older commits using the context menu.</p> <h2>DIFF COMMITS</h2>
<p>You can diff arbitrary commits. Select a single commit in either the list view or the graph view and then right-click on a second commit.</p>
<p>A menu will appear allowing you to diff the two commits.</p> <h2>SHORTCUTS</h2>
<p>You can run commands using dedicated shortcuts. Select a single commit and then press <i>Ctrl-Alt-c</i> to copy sha1 or <i>Ctrl-d</i> to run diff tool.</p>
<p>You can read more about hotkeys from 'keyboard shortcuts' window or context menu.</p> <h2>CONFIGURATION VARIABLES</h2> <h3>log.date</h3>
<p>Set the default date-time format for the 'Date' field. Setting a value for log.date is similar to using <i>git log</i>'s <i>--date</i> option. Possible values are <i>relative</i>, <i>local</i>, <i>default</i>, <i>iso</i>, <i>rfc</i>, and <i>short</i>; see <a href="/docs/linux/man/1-git-log/">git-log</a>(1) for details.</p> <h2>Author</h2>
<p>David Aguilar and contributors</p>
