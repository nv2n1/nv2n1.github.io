---
title: "x2gosetkeyboard(8)"
name: "x2gosetkeyboard"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gosetkeyboard/"
description: "x2gosetkeyboard – Allow server-side Keyboard Setting Updates issued by X2Go Client"
---

<p>x2gosetkeyboard – Allow server-side Keyboard Setting Updates issued by X2Go Client</p> <h2>SYNOPSIS</h2>
<pre><code>x2gosetkeyboard</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gosetkeyboard</b> looks for a 'keyboard' file in the X2Go session directory and introspects the X2Go session keyboard settings requested from the client side.</p>
<p>If no 'keyboard' file is present in the X2Go session directory, nothing happens (i.e. no error will be raised).</p> <h2>RETURN VALUES</h2>
<p>If <b>x2gosetkeyboard</b> successfully sets the session's keyboard parameters an exit code of 0 is returned. Also, if the file ${HOME}/.x2go/C-${X2GO_SESSION}/keyboard is not presented at the expected location, a zero-exitcode is returned.</p>
<p>If the command fails on its way, then the exitcode of the failing command is returned.</p> <h2>FILES</h2>
<p>${HOME}/.x2go/C-${X2GO_SESSION}/keyboard</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
