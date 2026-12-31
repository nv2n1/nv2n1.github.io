---

title: "packf(1)"
name: "packf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-packf/"
description: "packf – pack messages in nmh folder into a single file"
---

<p>packf – pack messages in nmh folder into a single file</p> <h2>SYNOPSIS</h2>
<pre><code>packf [-help] [-version] [+folder] [msgs] [-file name] [-mbox] [-mmdf]</code></pre><h2>DESCRIPTION</h2>
<p><b>packf</b> will pack copies of messages from a folder, into a single file.</p>
<p>If the <b>-mbox</b> switch is given (the default), then the messages are separated using mbox (uucp) style delimiters. This is the format used by most mail clients (elm, mailx, etc.).</p>
<p>If the <b>-mmdf</b> switch is given, then the messages are separated by mmdf style delimiters. Each message in the file is separated by four CTRL-A's and a newline.</p>
<p>You may specify the name of the file in which to pack messages with the <b>-file</b> <i>name</i> switch. If you do not specify the name of the file, it will default to “<i>msgbox</i>”.</p>
<p>If the given file name points to an existing file, then the specified messages will be appended to the end of the file, otherwise the file will be created and the messages appended.</p>
<p><b>packf</b> makes an mbox-style delimiter by examining the first line of the message. If the first line is a “Return-Path” field, its address and the current date and time are used. Otherwise, if the first line has an “X-Envelope-From” field, its contents (which should already be in the correct format) are used. Otherwise, a dummy address and the current date and time are used.</p>
<p>Messages that are packed by <b>packf</b> can be unpacked using <b>inc</b>.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^Msg-Protect:~^To set mode when creating a new `file'</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-inc/">inc</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to all
`<b>-mbox</b>'
`<b>-file ./msgbox</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The first message packed will become the current message.</p>
