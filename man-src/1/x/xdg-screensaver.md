---

title: "xdg-screensaver(1)"
name: "xdg-screensaver"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-screensaver/"
description: "xdg-screensaver – command line tool for controlling the screensaver"
---

<p>xdg-screensaver – command line tool for controlling the screensaver</p> <h2>SYNOPSIS</h2>
<p>xdg-screensaver suspend WindowID</p><p>xdg-screensaver resume WindowID</p><p>xdg-screensaver {activate | lock | reset | status}</p><p>xdg-screensaver {--help | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>xdg-screensaver provides commands to control the screensaver.</p>
<p>xdg-screensaver is for use inside a desktop session only. It is not recommended to use xdg-screensaver as root.</p> <h2>COMMANDS</h2>
<p><b>suspend </b><b></b><i>WindowID</i></p>
<p>Suspends the screensaver and monitor power management. <i>WindowID</i> must be the X Window ID of an existing window of the calling application. The window must remain in existence for the duration of the suspension.</p><p>WindowID can be represented as either a decimal number or as a hexadecimal number consisting of the prefix <i>0x</i> followed by one or more hexadecimal digits.</p>
<p>The screensaver can be suspended in relation to multiple windows at the same time. In that case screensaver operation is only restored once the screensaver has been resumed in relation to each of the windows</p> <p><b>resume </b><b></b><i>WindowID</i></p>
<p>Resume the screensaver and monitor power management after being suspended. <i>WindowID</i> must be the same X Window ID that was passed to a previous call of <b>xdg-screensaver suspend</b></p>
<p><b>activate</b></p>
<p>Turns the screensaver on immediately. This may result in the screen getting locked, depending on existing system policies.</p>
<p><b>lock</b></p>
<p>Lock the screen immediately.</p>
<p><b>reset</b></p>
<p>Turns the screensaver off immediately. If the screen was locked the user may be asked to authenticate first.</p>
<p><b>status</b></p>
<p>Prints <i>enabled</i> to stdout if the screensaver is enabled to turn on after a period of inactivity and prints <i>disabled</i> if the screensaver is not enabled.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p> <h2>EXAMPLES</h2> <pre>xdg-screensaver suspend 0x1c00007</pre> <p>Causes the screensaver to be disabled till <b>xdg-screensaver resume 0x1c00007</b> is called. <i>0x1c00007</i> must be the X Window ID of an existing window.</p> <h2>AUTHOR</h2>
<p><b>Bryce Harrington</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006</p>
