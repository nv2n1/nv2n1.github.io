---

title: "rmf(1)"
name: "rmf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmf/"
description: "rmf – remove an nmh folder"
---

<p>rmf – remove an nmh folder</p> <h2>SYNOPSIS</h2>
<pre><code>rmf [-help] [-version] [+folder] [-interactive | -nointeractive]</code></pre><h2>DESCRIPTION</h2>
<p><b>rmf</b> removes all of the messages (files) within the specified (or default) folder, and then removes the folder (directory) itself.</p>
<p>If there are any files within the folder which are not a part of <b>nmh</b>, they will <i>not</i> be removed, and an error will be produced. If the folder is given explicitly, or the <b>-nointeractive</b> option is given, then the folder will be removed without confirmation. Otherwise, the user will be asked for confirmation. If <b>rmf</b> can't, for some reason, find the current folder the folder to be removed defaults to `+inbox' (unless overridden by the user's profile entry “Inbox”), with confirmation.</p>
<p>If the folder being removed is a subfolder, the parent folder will become the new current folder, and <b>rmf</b> will produce a message telling the user this has happened. This provides an easy mechanism for selecting a set of messages, operating on the list, then removing the list and returning to the current folder, from which the list was extracted.</p>
<p>If <b>rmf</b> is used on a read-only folder, it will delete all the private sequences (i.e., .RI “atr- seq - folder ” entries) for this folder from your context without affecting the folder itself.</p>
<p><b>rmf</b> irreversibly deletes messages that don't have other links, so use it with caution.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^Inbox:~^To find the default inbox</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1), <i><a href="/docs/linux/man/1-rmm/">rmm</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder, usually with confirmation
`<b>-interactive</b>' if +folder' not given, `-nointeractive' otherwise</pre> <h2>CONTEXT</h2>
<p><b>rmf</b> will set the current folder to the parent folder if a subfolder is removed; or if the current folder is removed, it will make “inbox” current. Otherwise, it doesn't change the current folder or message.</p> <h2>BUGS</h2>
<p>Although intuitively one would suspect that <b>rmf</b> works recursively, it does not. Hence, if you have a sub-folder within a folder, in order to <b>rmf</b> the parent, you must first <b>rmf</b> each of the children.</p>
