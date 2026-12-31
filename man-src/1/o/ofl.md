---

title: "ofl(1)"
name: "ofl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofl/"
description: "ofl – open file lister"
---

<p>ofl – open file lister</p> <h2>Syntax</h2>
<p><b>ofl</b> [<b>-P</b>] [<b>-k</b> <i>signalspec</i>] <i>path</i>[...]</p> <h2>Description</h2>
<p>Lists all processes that have directories or files open or in use within <i>path</i>. Additionally it can send a signal to these processes to free up a mountpoint for example.</p> <h2>Options</h2>
<dl> 
<dt><b>-k</b> <i>signalspec</i></dt> 
<dd>Send the given signal to all processes that match.</dd> 
<dt><b>-P</b></dt> 
<dd>Show only the PIDs of the processes that matched.</dd>
</dl> <h2>Differences to lsof/fuser</h2>
<ul> <li>`lsof /home/user` and `fuser /home/user` would not list processes that have a descriptor open on /home/user/subdir.</li> <li>`fuser -m /home/subdir` would automatically go down to the root of a vfsmount (e.g. /home) and list all processes, instead of limiting to /home/subdir.</li>
</ul> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
