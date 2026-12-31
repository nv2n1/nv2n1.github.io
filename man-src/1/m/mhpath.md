---

title: "mhpath(1)"
name: "mhpath"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhpath/"
description: "mhpath – print full pathnames of nmh messages and folders"
---

<p>mhpath – print full pathnames of nmh messages and folders</p> <h2>SYNOPSIS</h2>
<pre><code>mhpath [-help] [-version] [+folder] [msgs]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhpath</b> expands and sorts the message list `msgs' and writes the full pathnames of the messages to the standard output, separated by newlines. If no `msgs' are specified, <b>mhpath</b> outputs the current mail folder's pathname instead. If the only argument is `+', your <b>nmh</b> “Path” is output; this can be useful in shell scripts.</p>
<p>In contrast with other <b>nmh</b> commands, a message argument to <b>mhpath</b> may often be intended for writing. Because of this:</p>
<dl> 
<dt>1)</dt> 
<dd>the name “new” has been added to <b>mhpath</b>'s list of reserved message names (the others are “first”, “last”, “prev”, “next”, “cur”, and “all”). The new message is equivalent to the message after the last message in a folder (and equivalent to 1 in a folder without messages). The “new” message may not be used as part of a message range.</dd> 
<dt>2)</dt> 
<dd>Within a message list, the following designations may refer to messages that do not exist: a single numeric message name, the single message name “cur”, and (obviously) the single message name “new”. All other message designations must refer to at least one existing message, if the folder contains messages.</dd> 
<dt>3)</dt> 
<dd>An empty folder is not, in itself, an error.</dd>
</dl>
<p>A message number less than that of the smallest existing message in a folder is treated as if the message already exists. A message number greater than that of the highest existing message in a folder causes an “out of range” error message to be displayed.</p>
<p>As part of a range designation that contains messages that do exist, message numbers less than the smallest, or greater than the highest, existing message in a folder are ignored.</p>
<p>Examples: The current folder foo contains messages 3 5 6. Cur is 4.</p>
 <pre>$ mhpath
/r/phyl/Mail/foo
$ mhpath all
/r/phyl/Mail/foo/3
/r/phyl/Mail/foo/5
/r/phyl/Mail/foo/6
$ mhpath 2001
mhpath: message 2001 out of range 1-6
$ mhpath 1-2001
/r/phyl/Mail/foo/3
/r/phyl/Mail/foo/5
/r/phyl/Mail/foo/6
$ mhpath new
/r/phyl/Mail/foo/7
$ mhpath last new
/r/phyl/Mail/foo/6
/r/phyl/Mail/foo/7
$ mhpath last-new
mhpath: bad message list last-new
$ mhpath cur
/r/phyl/Mail/foo/4
$ mhpath 1-2
mhpath: no messages in range 1-2
$ mhpath first:2
/r/phyl/Mail/foo/3
/r/phyl/Mail/foo/5
$ mhpath 1 2
/r/phyl/Mail/foo/1
/r/phyl/Mail/foo/2</pre> <p><b>mhpath</b> is also useful in backquoted operations:</p>
 <pre>$ cd `mhpath +inbox`
$ echo `mhpath +`
/r/phyl/Mail</pre> <p>Because <b>mhpath</b> expands and sorts [<i>msgs</i>]. the command</p>
 <pre>mv `mhpath 501 500`</pre> <p>to will not move 501 to 500; quite the reverse. But</p>
 <pre>mv `mhpath 501` `mhpath 500`</pre> <p>will do the trick.</p>
<p>Out-of-range message 0 produces a different error message than large out-of-range message numbers. But both cause <b>mhpath</b> to exit with non-zero status.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-folder/">folder</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to none</pre> <h2>CONTEXT</h2>
<p>None</p>
