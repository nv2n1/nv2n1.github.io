---

title: "urxvt256c-ml-bell-command(1)"
name: "urxvt256c-ml-bell-command"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt256c-ml-bell-command/"
description: "bell-command - execute a command when the bell rings"
---

bell-command - execute a command when the bell rings 

<h2>DESCRIPTION</h2>

 Runs the command specified by the <tt>&quot;URxvt.bell-command&quot;</tt> resource when a bell event occurs. For example, the following pops up a notification bubble with the text ``Beep, Beep'' using notify-send: 

 <pre>
   URxvt.bell-command: notify-send &quot;Beep, Beep&quot;
</pre>
