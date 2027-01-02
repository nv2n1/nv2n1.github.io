---
title: "kitten-notify(1)"
name: "kitten-notify"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-notify/"
description: "kitten-notify – Send notifications to the user"
---

<p>kitten-notify - Send notifications to the user</p> <h2>Overview</h2>
<p>Show pop-up system notifications.</p>
<p>Added in version 0.36.0: The notify kitten</p>

<p>The <b>notify</b> kitten can be used to show pop-up system notifications from the shell. It even works over SSH. Using it is as simple as:</p> 
<pre>kitten notify &quot;Good morning&quot; Hello world, it is a nice day!
</pre>
<p>To add an icon, use:</p> 
<pre>kitten notify --icon-path /path/to/some/image.png &quot;Good morning&quot; Hello world, it is a nice day!
kitten notify --icon firefox &quot;Good morning&quot; Hello world, it is a nice day!
</pre>
<p>To be informed when the notification is activated:</p> 
<pre>kitten notify --wait-for-completion &quot;Good morning&quot; Hello world, it is a nice day!
</pre>
<p>Then, the kitten will wait till the notification is either closed or activated. If activated, a <b>0</b> is printed to <b>STDOUT</b>. You can press the <b>Esc</b> or <b>Ctrl</b>+<b>c</b> keys to abort, closing the notification.</p>
<p>To add buttons to the notification:</p> 
<pre>kitten notify --wait-for-completion --button One --button Two &quot;Good morning&quot; Hello world, it is a nice day!
</pre>
<p><b>Tip:</b></p> <p>Learn about the underlying Desktop notifications escape code protocol.</p><h2>Source code for notify</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/notify&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten notify [options] TITLE [BODY ...]
</pre>
<p>Send notifications to the user that are displayed to them via the desktop environment's notifications service. Works over SSH as well.</p>
<p>To update an existing notification, specify the identifier of the notification with the --identifier option. The value should be the same as the identifier specified for the notification you wish to update.</p>
<p>If no title is specified and an identifier is specified using the --identifier option, then instead of creating a new notification, an existing notification with the specified identifier is closed.</p> <h3>Options</h3> <dl> 
<dt><b>--icon &lt;ICON&gt;, -n &lt;ICON&gt;</b></dt> 
<dd>The name of the icon to use for the notification. An icon with this name will be searched for on the computer running the terminal emulator. Can be specified multiple times, the first name that is found will be used. Standard names: error, file-manager, help, info, question, system-monitor, text-editor, warn, warning</dd>
</dl><dl> 
<dt><b>--icon-path &lt;ICON_PATH&gt;, -p &lt;ICON_PATH&gt;</b></dt> 
<dd>Path to an image file in PNG/JPEG/GIF formats to use as the icon. If both name and path are specified then first the name will be looked for and if not found then the path will be used.</dd>
</dl><dl> 
<dt><b>--app-name &lt;APP_NAME&gt;, -a &lt;APP_NAME&gt;</b></dt> 
<dd>The application name for the notification. Default: <b>kitten-notify</b></dd>
</dl><dl> 
<dt><b>--button &lt;BUTTON&gt;, -b &lt;BUTTON&gt;</b></dt> 
<dd>Add a button with the specified text to the notification. Can be specified multiple times for multiple buttons. If --wait-till-closed is used then the kitten will print the button number to STDOUT if the user clicks a button. 1 for the first button, 2 for the second button and so on.</dd>
</dl><dl> 
<dt><b>--urgency &lt;URGENCY&gt;, -u &lt;URGENCY&gt;</b></dt> 
<dd>The urgency of the notification. Default: <b>normal</b> Choices: <b>critical</b>, <b>low</b>, <b>normal</b></dd>
</dl><dl> 
<dt><b>--expire-after &lt;EXPIRE_AFTER&gt;, -e &lt;EXPIRE_AFTER&gt;</b></dt> 
<dd>The duration, for the notification to appear on screen. The default is to use the policy of the OS notification service. A value of <b>never</b> means the notification should never expire, however, this may or may not work depending on the policies of the OS notification service. Time is specified in the form NUMBER[SUFFIX] where SUFFIX can be <b>s</b> for seconds, <b>m</b> for minutes, <b>h</b> for hours or <b>d</b> for days. Non-integer numbers are allowed. If not specified, seconds is assumed. The notification is guaranteed to be closed automatically after the specified time has elapsed. The notification could be closed before by user action or OS policy.</dd>
</dl><dl> 
<dt><b>--sound-name &lt;SOUND_NAME&gt;, -s &lt;SOUND_NAME&gt;</b></dt> 
<dd>The name of the sound to play with the notification. <b>system</b> means let the notification system use whatever sound it wants. <b>silent</b> means prevent any sound from being played. Any other value is passed to the desktop's notification system which may or may not honor it. Default: <b>system</b></dd>
</dl><dl> 
<dt><b>--type &lt;TYPE&gt;, -t &lt;TYPE&gt;</b></dt> 
<dd>The notification type. Can be any string, it is used by users to create filter rules for notifications, so choose something descriptive of the notification's purpose.</dd>
</dl><dl> 
<dt><b>--identifier &lt;IDENTIFIER&gt;, -i &lt;IDENTIFIER&gt;</b></dt> 
<dd>The identifier of this notification. If a notification with the same identifier is already displayed, it is replaced/updated.</dd>
</dl><dl> 
<dt><b>--print-identifier [=no], -P [=no]</b></dt> 
<dd>Print the identifier for the notification to STDOUT. Useful when not specifying your own identifier via the --identifier option.</dd>
</dl><dl> 
<dt><b>--wait-for-completion [=no], --wait-till-closed [=no], -w [=no]</b></dt> 
<dd>Wait until the notification is closed. If the user activates the notification, &quot;0&quot; is printed to STDOUT before quitting. If a button on the notification is pressed the number corresponding to the button is printed to STDOUT. Press the Esc or Ctrl+C keys to close the notification manually.</dd>
</dl><dl> 
<dt><b>--only-print-escape-code [=no]</b></dt> 
<dd>Only print the escape code to STDOUT. Useful if using this kitten as part of a larger application. If this is specified, the --wait-till-closed option will be used for escape code generation, but no actual waiting will be done.</dd>
</dl><dl> 
<dt><b>--icon-cache-id &lt;ICON_CACHE_ID&gt;, -g &lt;ICON_CACHE_ID&gt;</b></dt> 
<dd>Identifier to use when caching icons in the terminal emulator. Using an identifier means that icon data needs to be transmitted only once using --icon-path. Subsequent invocations will use the cached icon data, at least until the terminal instance is restarted. This is useful if this kitten is being used inside a larger application, with --only-print-escape-code.</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
