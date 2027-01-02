---
title: "exec-on-click(1)"
name: "exec-on-click"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exec-on-click/"
description: "exec-on-click – simple tool that executes command when a left mouse-click is detected"
---

<p>exec-on-click – simple tool that executes command when a left mouse-click is detected</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>exec-on-click &lt;command&gt;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>exec-on-click is a simple tool that waits for a left mouse click and then executes whatever parameters the script has been called with.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>echo -n &quot;hello world&quot; |  exec-on-click xdotool type --clearmodifiers '$(cat)'
    </pre> </dd>
</dl>
<p>Types hello world into the current window using <a href="https://github.com/jordansissel/xdotool">xdotool</a>, a program that lets you simulate keyboard input and mouse activity.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1)</p>
