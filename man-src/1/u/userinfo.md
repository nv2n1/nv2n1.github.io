---

title: "userinfo(1)"
name: "userinfo"
section: "1"
letter: "u"
url: "/docs/linux/man/1-userinfo/"
description: "userinfo – A graphical equivilient to chfn."
---

<p>userinfo – A graphical equivilient to chfn.</p> <h2>SYNOPSIS</h2>
<pre><code>userinfo [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>userinfo</b> is a graphical tool to allow users to conveniently change their finger information.</p> <h2>OPTIONS</h2>
<p>This program has no command line options of its own, but it does take the standard X program options like <b>-display</b> and such. See the <i>X</i>(1) man page for some of the common options.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-chfn/">chfn</a></i>(1), <i><a href="/docs/linux/man/1-finger/">finger</a></i>(1), <i><a href="/docs/linux/man/5-passwd/">passwd</a></i>(5)</p> <h2>BUGS</h2>
<p>Currently doesn't give feedback to the user when the helper fails. (things like incorrect passwords and such) The next iteration should fix this bug.</p> <h2>AUTHOR</h2>
<p>Otto Hammersmith &lt;otto@redhat.com&gt;</p>
