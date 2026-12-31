---

title: "prompter(1)"
name: "prompter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prompter/"
description: "prompter – nmh's prompting editor front-end"
---

<p>prompter – nmh's prompting editor front-end</p> <h2>SYNOPSIS</h2>
<pre><code>prompter [-help] [-version] [-erase chr] [-kill chr] [-prepend | -noprepend] [-rapid | -norapid] [-doteof | -nodoteof] file</code></pre><h2>DESCRIPTION</h2>
<p><b>prompter</b> is an editor front-end for <b>nmh</b> which allows rapid composition of messages. This program is not normally invoked directly by users but takes the place of an editor and acts as an editor front-end. It operates on an RFC 822-style message draft skeleton specified by <i>file</i>, normally provided by the <b>nmh</b> commands <b>comp</b>, <b>dist</b>, <b>forw</b>, or <b>repl</b>.</p>
<p><b>prompter</b> is particularly useful when composing messages over slow network or modem lines. It is an <b>nmh</b> program in that it can have its own profile entry with switches, but it is not invoked directly by the user. The commands <b>comp</b>, <b>dist</b>, <b>forw</b>, and <b>repl</b> invoke <b>prompter</b> as an editor, either when invoked with <b>-editor</b> <i>prompter</i>, or by the profile entry “Editor: prompter”, or when given the command <b>edit</b> <b>prompter</b> at the “What now?” prompt.</p>
<p>For each empty component <b>prompter</b> finds in the draft, the user is prompted for a response; A &lt;RETURN&gt; will cause the whole component to be left out. Otherwise, a `\' preceding a &lt;RETURN&gt; will continue the response on the next line, allowing for multiline components. Continuation lines <i>must</i> begin with a space or tab.</p>
<p>Each non-empty component is copied to the draft and displayed on the terminal.</p>
<p>The start of the message body is denoted by a blank line or a line of dashes. If the body is non-empty, the prompt, which isn't written to the file, is</p>

<p>--------Enter additional text</p>
<p>or (if <b>-prepend</b> was given)</p>

<p>--------Enter initial text</p>
<p>Message-body typing is terminated with an end-of-file (usually CTRL-D). With the <b>-doteof</b> switch, a period on a line all by itself also signifies end-of-file. At this point control is returned to the calling program, where the user is asked “What now?”. See <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1) for the valid options to this query.</p>
<p>By using the <b>-prepend</b> switch, the user can add type-in to the beginning of the message body and have the rest of the body follow. This is useful for the <b>forw</b> command.</p>
<p>By using the <b>-rapid</b> switch, if the draft already contains text in the message-body, it is not displayed on the user's terminal. This is useful for low-speed terminals.</p>
<p>The line editing characters for kill and erase may be specified by the user via the arguments <b>-kill</b> <i>chr</i> and <b>-erase</b> <i>chr</i>, where <i>chr</i> may be a character; or `\nnn', where “nnn” is the octal value for the character.</p>
<p>An interrupt (usually CTRL-C) during component typing will abort <b>prompter</b> and the <b>nmh</b> command that invoked it. An interrupt during message-body typing is equivalent to CTRL-D, for historical reasons. This means that <b>prompter</b> should finish up and exit.</p>
<p>The first non-flag argument to <b>prompter</b> is taken as the name of the draft file, and subsequent non-flag arguments are ignored.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile
^/tmp/prompter*~^Temporary copy of message</pre> <h2>PROFILE COMPONENTS</h2>
<pre>prompter-next:	To name the editor to be used on exit from .B prompter
^Msg-Protect:~^To set mode when creating a new draft</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-comp/">comp</a></i>(1), <i><a href="/docs/linux/man/1-dist/">dist</a></i>(1), <i><a href="/docs/linux/man/1-forw/">forw</a></i>(1), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1), <i><a href="/docs/linux/man/1-whatnow/">whatnow</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>-prepend</b>'
`<b>-norapid</b>'
`<b>-nodoteof</b>'</pre> <h2>CONTEXT</h2>
<p>None</p> <h2>HELPFUL HINTS</h2>
<p>The <b>-rapid</b> option is particularly useful with <b>forw</b>, and <b>-noprepend</b> is useful with <b>comp</b> <b>-use</b>.</p>
<p>The user may wish to link <b>prompter</b> under several names (e.g., “rapid”) and give appropriate switches in the profile entries under these names (e.g., “rapid: -rapid”). This facilitates invoking prompter differently for different <b>nmh</b> commands (e.g., “forw: -editor rapid”).</p> <h2>BUGS</h2>
<p><b>prompter</b> uses <i><a href="/docs/linux/man/3-stdio/">stdio</a></i>(3), so it will lose if you edit files with nulls in them.</p>
