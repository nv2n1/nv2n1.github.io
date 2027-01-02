---
title: "fnottctl(1)"
name: "fnottctl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fnottctl/"
description: "fnottctl – utility to interact with fnott(1)"
---

<p>fnottctl – utility to interact with <b>fnott</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>fnottctl dismiss [id]
fnottctl dismiss-with-default-action [id]
fnottctl actions [id]
fnottctl list
fnottctl pause
fnottctl unpause
fnottctl quit
fnottctl --version</code></pre><h2>OPTIONS</h2>
<p><b>id</b></p>
<p>The notification ID to dismiss or show actions for. Use <b>fnottctl</b> <b>list</b> to see the IDs of currently active notifications.</p>
<p><b>-v</b>,<b>--version</b></p>
<p>Show the version number and quit</p> <h2>DESCRIPTION</h2>
<p><b>fnottctl</b> is used to interact (dismiss notifications, show and select action for notifications) with <b>fnott</b>(1).</p>
<p>The most common operation is <b>fnottctl dismiss</b>. This will dismiss the highest priority notification. You might want to bind this to a keyboard shortcut in your Wayland compositor configuration. This is the same as right clicking the notification.</p>
<p>To see, and select between, actions associated with the notification, use <b>fnottctl actions</b>. This requires a dmenu-like utility to have been configured in <b>fnott.ini</b>(5).</p>
<p>Finally, you can trigger the notification's default action (an action named <b>default</b>) and dismiss it simultaneously with <b>dismiss-with-default-action</b>. This is the same as left clicking the notification.</p>
<p>You can optionally specify a notification ID, to dismiss (or show actions for) a specific notification instead of the highest priority one.</p>
<p>For <i>dismiss</i>, there is also the special ID <i>all</i> which will, not unsurprisingly, dismiss <b>all</b> notifications.</p> <h2>SEE ALSO</h2>
<p><b>fnott</b>(1), <b>fnott.ini</b>(5)</p>
