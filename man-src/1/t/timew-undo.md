---
title: "timew-undo(1)"
name: "timew-undo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-undo/"
description: "timew-undo – revert Timewarrior commands"
---

<p>timew-undo – revert Timewarrior commands</p> <h2>SYNOPSIS</h2>
<pre><code>timew undo</code></pre><h2>DESCRIPTION</h2>
<p>The 'undo' command is used to revert the action of Timewarrior commands. Only commands affecting intervals or Timewarrior configuration can be reverted. Timewarrior keeps a journal of changes to the interval database and Timewarrior configuration. A call to 'undo' removes the last entry in the journal and restores the previous state. As long as there are entries in the journal, you can revert the respective action. The 'undo' command itself cannot be undone!</p> <h2>EXAMPLES</h2>
<p>Undo an interval modification</p>  <pre>$ timew split @1
$ timew undo</pre>
