---

title: "iproxy(1)"
name: "iproxy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iproxy/"
description: "iproxy – proxy that enables tcp service access to iPhone/iPod"
---

<p>iproxy – proxy that enables tcp service access to iPhone/iPod</p> <h2>SYNOPSIS</h2>
<pre><code>iproxy [LOCAL_TCP_PORT] [DEVICE_TCP_PORT]</code></pre><h2>DESCRIPTION</h2>
<p>iproxy allows you to forward localhost ports to the device---allows SSH over USB on jailbroken devices, or allowing access the lockdown daemon (and then to all of the file access, sync, notification and backup services running on the device).</p>
<p>Example : <br/> ./iproxy 2222 22 &amp; <br/> ssh -p 2222 root@localhost</p>
 <h2>AUTHORS</h2>
<p>Nikias Bassen &lt;nikias@gmx.li&gt;</p>
<p>Paul Sladen &lt;libiphone@paul.sladen.org&gt;</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
