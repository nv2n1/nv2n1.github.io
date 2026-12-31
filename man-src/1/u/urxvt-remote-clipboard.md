---

title: "urxvt-remote-clipboard(1)"
name: "urxvt-remote-clipboard"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-remote-clipboard/"
description: "remote-clipboard – manage a shared and possibly remote clipboard"
---

<p>remote-clipboard – manage a shared and possibly remote clipboard</p> <h2>DESCRIPTION</h2>
<p>Somewhat of a misnomer, this extension adds two menu entries to the selection popup that allows one to run external commands to store the selection somewhere and fetch it again.</p>
<p>We use it to implement a &quot;distributed selection mechanism&quot;, which just means that one command uploads the file to a remote server, and another reads it.</p>
<p>The commands can be set using the &quot;URxvt.remote-selection.store&quot; and &quot;URxvt.remote-selection.fetch&quot; resources. The first should read the selection to store from STDIN (always in UTF-8), the second should provide the selection data on STDOUT (also in UTF-8).</p>
<p>The defaults (which are likely useless to you) use rsh and cat:</p>

<pre>   URxvt.remote-selection.store: rsh ruth 'cat &gt;/tmp/distributed-selection'
   URxvt.remote-selection.fetch: rsh ruth 'cat /tmp/distributed-selection'
</pre>
