---
title: "stg-help(1)"
name: "stg-help"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-help/"
description: "stg-help – Print this message or the help of the given subcommand(s)"
---

<p>stg-help – Print this message or the help of the given subcommand(s)</p> <h2>SYNOPSIS</h2>
<pre><code>stg help branch --list
stg help branch --create
stg help branch --clone
stg help branch --rename
stg help branch --protect
stg help branch --unprotect
stg help branch --delete
stg help branch --cleanup
stg help branch --describe
stg help clean
stg help commit
stg help completion bash
stg help completion fish
stg help completion zsh
stg help completion list aliases
stg help completion list commands
stg help completion list commands-and-aliases
stg help completion man
stg help delete
stg help diff
stg help edit
stg help email format
stg help email send
stg help export
stg help files
stg help float
stg help fold
stg help goto
stg help hide
stg help id
stg help import
stg help init
stg help log
stg help name
stg help new
stg help next
stg help patches
stg help pick
stg help pop
stg help prev
stg help pull
stg help push
stg help rebase
stg help redo
stg help refresh
stg help rename
stg help repair
stg help reset
stg help series
stg help show
stg help sink
stg help spill
stg help squash
stg help sync
stg help top
stg help uncommit
stg help undo
stg help unhide
stg help version
stg help help</code></pre><h2>DESCRIPTION</h2>
<p>Print this message or the help of the given subcommand(s)</p> <h2>COMMANDS</h2>
<p>branch --list</p>
<p>List branches in this repository</p>
<p>branch --create</p>
<p>Create and switch to a new branch</p>
<p>branch --clone</p>
<p>Clone the contents of the current branch</p>
<p>branch --rename</p>
<p>Rename an existing branch</p>
<p>branch --protect</p>
<p>Prevent StGit from modifying a branch</p>
<p>branch --unprotect</p>
<p>Allow StGit to modify a previously protected branch</p>
<p>branch --delete</p>
<p>Delete a branch</p>
<p>branch --cleanup</p>
<p>Remove StGit patch stack from branch</p>
<p>branch --describe</p>
<p>Set the branch description</p>
<p>clean</p>
<p>Delete empty patches from the series</p>
<p>commit</p>
<p>Finalize patches to the stack base</p>
<p>completion bash</p>
<p>Generate bash completion script</p>
<p>completion fish</p>
<p>Generate fish shell completion script</p>
<p>completion zsh</p>
<p>Generate zsh completion script</p>
<p>completion list aliases</p>
<p>List aliases</p>
<p>completion list commands</p>
<p>List StGit commands</p>
<p>completion list commands-and-aliases</p>
<p>List StGit commands and aliases</p>
<p>completion man</p>
<p>Generate asciidoc man pages</p>
<p>delete</p>
<p>Delete patches</p>
<p>diff</p>
<p>Show a diff</p>
<p>edit</p>
<p>Edit a patch</p>
<p>email format</p>
<p>Format patches as email files</p>
<p>email send</p>
<p>Send patches as emails</p>
<p>export</p>
<p>Export patches to a directory</p>
<p>files</p>
<p>Show files modified by a patch</p>
<p>float</p>
<p>Push patches to the top, even if applied</p>
<p>fold</p>
<p>Fold diff file into the current patch</p>
<p>goto</p>
<p>Go to patch by pushing or popping as necessary</p>
<p>hide</p>
<p>Hide patches in the series</p>
<p>id</p>
<p>Print git hash of a StGit revision</p>
<p>import</p>
<p>Import patches to stack</p>
<p>init</p>
<p>Initialize a StGit stack on a branch</p>
<p>log</p>
<p>Display or optionally clear the stack changelog</p>
<p>name</p>
<p>Print patch name of a StGit revision</p>
<p>new</p>
<p>Create a new patch at top of the stack</p>
<p>next</p>
<p>Print the name of the next patch</p>
<p>patches</p>
<p>Show patches that modify files</p>
<p>pick</p>
<p>Import a patch from another branch or a commit object</p>
<p>pop</p>
<p>Pop (unapply) one or more applied patches</p>
<p>prev</p>
<p>Print the name of the previous patch</p>
<p>pull</p>
<p>Pull changes from a remote repository</p>
<p>push</p>
<p>Push (apply) one or more unapplied patches</p>
<p>rebase</p>
<p>Move the stack base to another point in history</p>
<p>redo</p>
<p>Undo the last undo operation</p>
<p>refresh</p>
<p>Incorporate worktree changes into current patch</p>
<p>rename</p>
<p>Rename a patch</p>
<p>repair</p>
<p>Repair stack after branch is modified with git commands</p>
<p>reset</p>
<p>Reset the patch stack to an earlier state</p>
<p>series</p>
<p>Display the patch series</p>
<p>show</p>
<p>Show patch commits</p>
<p>sink</p>
<p>Move patches deeper in the stack</p>
<p>spill</p>
<p>Spill changes from the topmost patch</p>
<p>squash</p>
<p>Squash two or more patches into one</p>
<p>sync</p>
<p>Synchronize patches with a branch or a series</p>
<p>top</p>
<p>Print the name of the top patch</p>
<p>uncommit</p>
<p>Convert regular Git commits into StGit patches</p>
<p>undo</p>
<p>Undo the last command</p>
<p>unhide</p>
<p>Unhide hidden patches</p>
<p>version</p>
<p>Print version information and exit</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
