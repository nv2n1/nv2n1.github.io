---

title: "urxvt-bell-command(1)"
name: "urxvt-bell-command"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-bell-command/"
description: "bell-command – execute a command when the bell rings"
---

<p>bell-command – execute a command when the bell rings</p> <h2>DESCRIPTION</h2>
<p>Runs the command specified by the &quot;URxvt.bell-command&quot; resource when a bell event occurs. For example, the following pops up a notification bubble with the text &quot;Beep, Beep&quot; using notify-send:</p>

<pre>   URxvt.bell-command: notify-send &quot;Beep, Beep&quot;
</pre>
