---
title: "backuptodo(1)"
name: "backuptodo"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backuptodo/"
description: "backuptodo – Make a backup archive of the todo.txt task file"
---

<p>backuptodo – Make a backup archive of the todo.txt task file</p> <h3>SYNOPSIS</h3>
<p>backuptodo [options]</p> <h3>DESCRIPTION</h3>
<p>This command will make snapshot backups of the todo.txt file to a backup folder.</p>
<p>A specified number of backups will be kept. Older snapshots will be removed.</p>
<p>Hooks are provided that can be run before and after todo.txt file processing. Scripts run before processing are to be stored in <i>/etc/todo.txt-base/prehooks</i>. Scripts run after processing are stored in <i>/etc/todo.txt-base/posthooks</i>. All scripts are run with a single argument defining the location of the todo.txt tasking file.</p> <h3>OPTIONS</h3>
<ul> <li><i>-h</i>, <i>--help</i> - Print help and exit</li> <li><i>-f &lt;FILE&gt;</i> - Use <i>&lt;FILE&gt;</i> as the tasking file</li> <li><i>-b &lt;BACKUPDIR&gt;</i> - Place shapshots in this directory (defaults to Dropbox “todo/backup”).</li> <li><i>-n &lt;NUM&gt;</i> - keep <i></i> snapshots</li> <li><i>-c &lt;CONFIG&gt;</i> - alternate config file location</li>
</ul> <h3>SEE ALSO</h3>
<p>todo.txt(1), tdt(1), todo.txt-base(8), edittodo(1), listtodo(1), cdtodo(1), vitodo(1), justone(1)</p>
