---
title: "termdebug(1)"
name: "termdebug"
section: "1"
letter: "t"
url: "/docs/linux/man/1-termdebug/"
description: "termdebug – utilities for debugging interactive terminal programs."
---

<p>termdebug – utilities for debugging interactive terminal programs.</p> <h2>DESCRIPTION</h2>
<p><b>termdebug</b> is a set of utilities to record and replay the input and output of terminal programs. Its main goal is to aid in developing and debugging terminal programs. Other programs such as termrec/termplay, nethack-recorder/player and script/scriptreplay only record the output. However, when debugging an interactive terminal program, the input is often as important as the output.</p>
<p><b>termdebug</b> consists of the following utilities:</p>
<dl> 
<dt><b>tdrecord</b></dt> 
<dd>Starts a program and records its input and output.</dd> 
<dt><b>tdreplay</b></dt> 
<dd>Starts a program and replays the input of a recording.</dd> 
<dt><b>tdview</b></dt> 
<dd>Shows the output of a recording.</dd> 
<dt><b>tdrerecord</b></dt> 
<dd>Starts a program and replays the input of a recording, recording the input and output to create a new recording.</dd> 
<dt><b>tdcompare</b></dt> 
<dd>Compares two recordings to determine if there are differences. The reported differences can be either on the exact input/output behaviour, or on the visual behaviour.</dd>
</dl> <h2>GRAMMAR</h2>
<p>The recordings made with the <b>termdebug</b> utilities use a simple format. Each recording consists of a set of directives with arguments. White space is not important. The language supports line comments which start at # and run to the end of the line. The only other elements are numbers (a sequence of digits) and strings. Strings start and end with a double qoute, and use C-style escaping. The following directives are known:</p>
<dl> 
<dt><b>env</b> <i>name</i> <i>value</i></dt> 
<dd>Set the value of environment variable <i>name</i> to <i>value</i>. <i>name</i> and <i>value</i> are strings. All env directives must appear before the start directive.</dd> 
<dt><b>window_size</b> <i>columns</i> <i>lines</i> [<i>delay</i> [<b>&gt;</b> <i>min_delay</i>]]</dt> 
<dd>Set the terminal window size to <i>columns</i> by lines_. May be specified both before and after the start directive. On optional <i>delay</i> in milliseconds may be specified. Furthermore, <i>min_delay</i> may be specified to force a wait of at least <i>min_delay</i> milliseconds regardless of program options changing the key delay.</dd> 
<dt><b>start</b> <i>client</i> [<i>argument</i>+]</dt> 
<dd>The start directive indicates the <i>client</i> to start. Zero or more <i>argument</i>s for the <i>client</i> may be specified. <i>client</i> and <i>argument</i> are strings.</dd> 
<dt><b>require_version</b> <i>version</i></dt> 
<dd>Tell the interpreter that the script langauge version must be <i>version</i>. The current version is 1.</dd>
</dl>
<p>The following directives may only appear after the start directive:</p>
<dl> 
<dt><b>expect</b> <i>string</i>+</dt> 
<dd>Indicate what output to expect. One or more <i>string</i>s may be specified.</dd> 
<dt><b>send</b> (<i>delay</i> <i>string</i> [<b>&gt;</b> <i>min_delay</i>)+</dt> 
<dd>Specify one or more key <i>string</i>s to send to the client program. <i>delay</i> is the delay in miliseconds to wait before sending <i>string</i>. Furthermore, <i>min_delay</i> may be specified to force a wait of at least <i>min_delay</i> milliseconds regardless of program options changing the key delay.</dd> 
<dt><b>expect_exit</b> <i>status</i></dt> 
<dd>Signal that the client should stop at this point, returning <i>status</i>.</dd> 
<dt><b>expect_suspend</b></dt> 
<dd>Indicate that the client should suspend itself at this point.</dd> 
<dt><b>interact</b></dt> 
<dd>Indicate the interaction with the user should be started at this point. Any directives after this point will be ignored.</dd>
</dl> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;termdebug@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010,2012 G.P. Halkes <br/> <b>termdebug</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/termdebug.</p> <h2>SEE ALSO</h2>
<p><b>tdrecord</b>(1), <b>tdreplay</b>(1), <b>tdrerecord</b>(1), <b>tdview</b>(1)</p>
