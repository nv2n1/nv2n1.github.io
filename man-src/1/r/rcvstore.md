---

title: "rcvstore(1)"
name: "rcvstore"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcvstore/"
description: "rcvstore – asynchronously incorporate mail into an nmh folder"
---

<p>rcvstore – asynchronously incorporate mail into an nmh folder</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/rcvstore [-help] [-version] [+folder] [-create | -nocreate] [-unseen | -nounseen] [-zero | -nozero] [-sequence name ...] [-public | -nopublic]</code></pre><h2>DESCRIPTION</h2>
<p><b>rcvstore</b> incorporates a message from the standard input into an <b>nmh</b> folder. This command is typically used in conjunction with mail filtering programs such as <b>slocal</b> and <b>procmail</b>, to filter your mail into different folders.</p>
<p>You may specify which folder to use with <i>+folder</i>. If no folder is specified, <b>rcvstore</b> will use the folder given by a non-empty “Inbox:” entry in the user's profile, else it will use the folder named “inbox”.</p>
<p>If the switch <b>-create</b> is given (it is the default) and if the specified (or default) folder does not exist, then it will be created. You may disable this with the <b>-nocreate</b> option. In this case <b>rcvstore</b> will exit if the specified folder does not exist.</p>
<p>When the new message is incorporated into the folder, it is assigned the next highest number for that folder.</p>
<p><b>rcvstore</b> will incorporate anything except zero length messages into the user's <b>nmh</b> folder. It will not change the message in any way.</p>
<p>If the user's profile contains a “<i>Msg-Protect: nnn</i>” entry, it will be used as the mode to use, in octal, on the newly created message, otherwise the <b>nmh</b> default mode of 0600, see <i><a href="/docs/linux/man/1-chmod/">chmod</a></i>(1), will be used (on filesystems that support it). For all subsequent operations on this message, this initially assigned mode will be preserved.</p>
<p>If the switch <b>-unseen</b> is given (it is on by default), and if the profile entry “Unseen-Sequence” is present and non-empty, then <b>rcvstore</b> will add the newly incorporated message to each sequence named by this profile entry. You may use the switch <b>-nounseen</b> to disable this. These sequences will not be zeroed by <b>rcvstore</b> prior to adding the new message.</p>
<p>Furthermore, the incoming messages may be added to additional sequences as they arrive by the use of the <b>-sequence</b> switch. As with the commands <b>pick</b> and <b>mark</b>, you may also use the switches <b>-zero</b> and <b>-nozero</b> to specify whether to zero old sequences or not. Similarly, use of the <b>-public</b> and <b>-nopublic</b> switches may be used to force these sequences to be public or private sequences.</p> <h3>Locking and sequences</h3>
<p>If you use the “Unseen-Sequence” profile entry, or if you use the <b>-sequence</b> argument, <b>rcvstore</b> might try to update its sequence state while another <b>nmh</b> process is also trying to do so. This can cause one of those updates to be lost. To avoid this (just between asynchronous invocations of <b>rcvstore</b>), always use it with an external locking mechanism. A <i><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></i>(5) local lockfile would work, or if not using procmail, then consider using <i><a href="/docs/linux/man/1-dotlockfile/">dotlockfile</a></i>(1) or <i><a href="/docs/linux/man/1-flock/">flock</a></i>(1).</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Folder-Protect:~^To set mode when creating a new folder
^Inbox:~^To find the default inbox
^Msg-Protect:~^To set mode when creating a new message
^Unseen-Sequence:~^To name sequences denoting unseen messages</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5), <i><a href="/docs/linux/man/5-procmailex/">procmailex</a></i>(5), <i><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></i>(5), <i><a href="/docs/linux/man/1-rcvdist/">rcvdist</a></i>(1), <i><a href="/docs/linux/man/1-rcvpack/">rcvpack</a></i>(1), <i><a href="/docs/linux/man/1-rcvtty/">rcvtty</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to “Inbox” profile entry
`<b>-create</b>'
`<b>-unseen</b>'
`<b>-nozero</b>'</pre> <h2>CONTEXT</h2>
<p>No context changes will be attempted, with the exception of sequence manipulation.</p>
