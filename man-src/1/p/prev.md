---

title: "prev(1)"
name: "prev"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prev/"
description: "prev – show the previous nmh message"
---

<p>prev – show the previous nmh message</p> <h2>SYNOPSIS</h2>
<pre><code>prev [-help] [-version] [+folder] [-showproc program] [-showmimeproc program] [-header | -noheader] [-checkmime | -nocheckmime] [switches for showproc or showmimeproc]</code></pre><h2>DESCRIPTION</h2>
<p><b>prev</b> performs a <b>show</b> on the previous message in the specified (or current) folder. Like <b>show</b>, it passes any switches on to the program named by <i>showproc</i> or <i>showmimeproc</i>, which is called to list the message. This command is almost exactly equivalent to “<b>show prev</b>”. Consult the manual entry for <i><a href="/docs/linux/man/1-show/">show</a></i>(1) for all the details.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^showproc:~^Program to show non-MIME messages
^showmimeproc:~^Program to show MIME messages</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-next/">next</a></i>(1), <i><a href="/docs/linux/man/1-show/">show</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>-checkmime</b>'
`<b>-header</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is specified, it will become the current folder. The message that is shown (i.e., the previous message in sequence) will become the current message.</p> <h2>BUGS</h2>
<p><b>prev</b> is really a link to the <b>show</b> program. As a result, if you make a link to <b>prev</b> and that link is not called <b>prev</b>, your link will act like <b>show</b> instead. To circumvent this, add a profile-entry for the link to your <b>nmh</b> profile and add the argument <b>prev</b> to the entry.</p>
