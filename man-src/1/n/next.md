---

title: "next(1)"
name: "next"
section: "1"
letter: "n"
url: "/docs/linux/man/1-next/"
description: "next – show the next nmh message"
---

<p>next – show the next nmh message</p> <h2>SYNOPSIS</h2>
<pre><code>next [-help] [-version] [+folder] [-showproc program] [-showmimeproc program] [-header | -noheader] [-checkmime | -nocheckmime] [switches for showproc or showmimeproc]</code></pre><h2>DESCRIPTION</h2>
<p><b>next</b> performs a <b>show</b> on the next message in the specified (or current) folder. Like <b>show</b>, it passes any switches on to the program <i>showproc</i> or <i>showmimeproc</i>, which is called to list the message. This command is almost exactly equivalent to “<b>show</b> <b>next</b>”. Consult the manual entry for <i><a href="/docs/linux/man/1-show/">show</a></i>(1) for all the details.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user profile</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder</dd> 
<dt>showproc:</dt> 
<dd>Program to show non-MIME messages</dd> 
<dt>showmimeproc:</dt> 
<dd>Program to show MIME messages</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-prev/">prev</a></i>(1), <i><a href="/docs/linux/man/1-show/">show</a></i>(1)</p> <h2>DEFAULTS</h2>
<dl> 
<dt>+folder</dt> 
<dd>The current folder.</dd> 
<dt>-checkmime</dt> 
 
<dt>-header</dt> 

</dl> <h2>CONTEXT</h2>
<p>If a folder is specified, it will become the current folder. The message that is shown (i.e., the next message in sequence) will become the current message.</p> <h2>BUGS</h2>
<p><b>next</b> is really a link to the <b>show</b> program. As a result, if you make a link to <b>next</b> and that link is not called <b>next</b>, your link will act like <b>show</b> instead. To circumvent this, add a profile-entry for the link to your <b>nmh</b> profile and add the argument <i>next</i> to the entry.</p>
