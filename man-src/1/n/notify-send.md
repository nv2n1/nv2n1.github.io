---

title: "notify-send(1)"
name: "notify-send"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notify-send/"
description: "notify-send – a program to send desktop notifications"
---

<p>notify-send – a program to send desktop notifications</p> <h2>SYNOPSIS</h2>
<pre><code>notify-send [OPTIONS] {summary} [body]</code></pre><h2>DESCRIPTION</h2>
<p>With <b>notify-send</b> you can send desktop notifications to the user via a notification daemon from the command line. These notifications can be used to inform the user about an event or display some form of information without getting in the user’s way.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>--help</b></p>
<p>Show help and exit.</p>
<p><b>-a</b>, <b>--app-name</b>=<i>APP_NAME</i></p>
<p>Specifies the app name for the notification.</p>
<p><b>-A</b>, <b>--action</b>=[<i>NAME</i>=]<i>Text...</i></p>
<p>Specifies the actions to display to the user. Implies <b>--wait</b> to wait for user input. May be set multiple times. The <i>NAME</i> of the action is output to stdout. If <i>NAME</i> is not specified, the numerical index of the option is used (starting with 1).</p>
<p><b>--selected-action-fd</b>=<i>FILE_DESCRIPTOR</i></p>
<p>File descriptor where to write the action chosen by the user.</p>
<p><b>--activation-token-fd</b>=<i>FILE_DESCRIPTOR</i></p>
<p>File descriptor where to write the action activation token. The daemon must support it.</p>
<p><b>-u</b>, <b>--urgency</b>=<i>LEVEL</i></p>
<p>Specifies the urgency level (low, normal, critical).</p>
<p><b>-t</b>, <b>--expire-time</b>=<i>TIME</i></p>
<p>The duration, in milliseconds, for the notification to appear on screen.</p><p>Not all implementations use this parameter. GNOME Shell and Notify OSD always ignore it, while Plasma ignores it for notifications with the critical urgency level.</p> <p><b>-i</b>, <b>--icon</b>=<i>ICON</i></p>
<p>Specifies an icon filename or stock icon to display.</p>
<p><b>-n</b>, <b>--app-icon</b>=<i>ICON</i></p>
<p>Specifies an application icon filename or app icon name. The server may or may not display it.</p>
<p><b>-c</b>, <b>--category</b>=<i>TYPE</i>[,<i>TYPE</i>...]</p>
<p>Specifies the notification category.</p>
<p><b>-h</b>, <b>--hint</b>=<i>TYPE</i>:<i>NAME</i>:<i>VALUE</i></p>
<p>Specifies basic extra data to pass. Valid types are BOOLEAN, INT, DOUBLE, STRING, BYTE and VARIANT.</p>
<p><b>-p</b>, <b>--print-id</b></p>
<p>Print the notification ID.</p>
<p><b>--id-fd=</b><b></b><i>FILE_DESCRIPTOR</i></p>
<p>File descriptor where to write the notification ID.</p>
<p><b>-r</b>, <b>--replace-id</b>=<i>REPLACE_ID</i></p>
<p>The ID of the notification to replace.</p>
<p><b>-w</b>, <b>--wait</b></p>
<p>Wait for the notification to be closed before exiting. If the <b>expire-time</b> is set, it will be used as the maximum waiting time.</p>
<p><b>-e</b>, <b>--transient</b></p>
<p>Show a transient notification. Transient notifications by-pass the server's persistence capability, if any. And so it won't be preserved until the user acknowledges it.</p> <h2>SEE ALSO</h2>
<p>The Desktop Notification Spec on <b>https://specifications.freedesktop.org/notification-spec/</b>.</p> <h2>AUTHORS</h2>
<p><b>Andre Filipe de Assuncao e Brito</b> &lt;decko@noisemakers.org&gt;</p>
<p>Original author</p>
<p><b>Paul van Tilburg</b> &lt;paulvt@debian.org&gt;</p>
<p>Original author</p>
<p><b>Riccardo Setti</b> &lt;giskard@debian.org&gt;</p>
<p>Original author</p>
