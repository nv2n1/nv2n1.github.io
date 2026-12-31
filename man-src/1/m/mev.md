---

title: "mev(1)"
name: "mev"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mev/"
description: "mev – a program to report mouse events"
---

<p>mev – a program to report mouse events</p> <h2>SYNOPSIS</h2>
<pre><code>mev [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The `mev' program is part of the gpm package. The information below is extracted from the texinfo file, which is the preferred source of information.</p>

<p>The `mev' program is modeled after `xev'. It prints to `stdout' the mouse console events it gets.</p>

<p>`mev''s default behaviour is to get anything, but command line switches can be used to set the various fields in the `Gpm_Connect' structure, in order to customize the program's behaviour. I'm using `mev' to handle mouse events to Emacs.</p>

<p>Command line switches for `mev' are the following:</p>
<dl> 
<dt>-C <i>number</i></dt> 
<dd>Select a virtual console to get events from. This is intended to be used for debugging.</dd> 
<dt>-d <i>number</i></dt> 
<dd>Choose a default mask. By default the server gets any events not belonging to the event mask. The mask can be provided either as a decimal number, or as a symbolic string.</dd> 
<dt>-e <i>number</i></dt> 
<dd>Choose the event mask. By default any event is received. The mask can be provided either as a decimal number, or as a symbolic string.</dd> 
<dt>-E</dt> 
<dd>Enter emacs mode. In emacs mode events are reported as lisp forms rather than numbers. This is the format used by the t-mouse package within emacs.</dd> 
<dt>-f</dt> 
<dd>Fit events inside the screen before reporting them. This options re-fits drag events, which are allowed to exit the screen border,</dd> 
<dt>-i</dt> 
<dd>Interactive. Accepts input from `stdin' to change connection parameters.</dd> 
<dt>-m <i>number</i></dt> 
<dd>Choose the minimum modifier mask. Any event with fewer modifiers will not be reported to `mev'. It defaults to `0'. The mask must be provided either as a decimal number, or as a symbolic string.</dd> 
<dt>-M <i>number</i></dt> 
<dd>Choose the maximum modifier mask. Any event with more modifier than specified will not be reported to `mev'. It defaults to ` ~0', i.e. all events are received. The mask must be provided either as a decimal number, or as a symbolic string.</dd> 
<dt>-p</dt> 
<dd>Requests to draw the pointer during drags. This option is used by emacs to avoid invoking `ioctl()' from lisp code.  </dd>
</dl>
<p>When the arguments are not decimal integers, they are considered lists of alphanumeric characters, separated by a single non-alphanumeric character. I use the comma (`,'), but any will do.</p>

<p>Allowed names for events are `move', `drag', `down' or `press', `up' or `release', `motion' (which is both `move' and `drag'), and `hard'.</p>

<p>Allowed names for modifiers are `shift', `leftAlt', `rightAlt', `anyAlt' (one or the other), `control'.</p>

<p>When the `-i' switch is specified, `mev' looks at its standard input as command lines rather than events. The input lines are parsed, and the commands `push' and `pop' are recognized.</p>

<p>The `push' command, then, accepts the options `-d', `-e', `-m' and `-M', with the same meaning described above. Unspecified options retain the previous value and the resulting masks are used to reopen the connection with the server. `pop' is used to pop the connection stack. If an empty stack is popped the program exits.</p>

<p>Other commands recognized are `info', used to return the stack depth; `quit' to prematurely terminate the program; and `snapshot' to get some configuration information from the server.</p>
 <h2>BUGS</h2>
<p>Beginning with release 1.16, <b>mev</b> no longer works under xterm. Please use the <b>rmev</b> program (provided in the <b>sample</b> directory) to watch gpm events under xterm or rxvt. <b>rmev</b> also displays keyboard events besides mouse events.</p>
 <h2>AUTHOR</h2>
<p>Alessandro Rubini &lt;rubini@linux.it&gt; <br/> Ian Zimmerman &lt;itz@speakeasy.org&gt;</p>
 <h2>FILES</h2>
<pre>/dev/gpmctl The socket used to connect to gpm.</pre>
 <h2>SEE ALSO</h2>
<pre><b> gpm(8) </b>      The mouse server
</pre>
<p>The info file about `gpm', which gives more complete information and explains how to write a gpm client.</p>
