---
title: "pauseme(1)"
name: "pauseme"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pauseme/"
description: "pauseme – execute a command a pause afterwards"
---

<p>pauseme – execute a command a pause afterwards</p> <h2>SYNOPSIS</h2>
<pre><code>pauseme command [ arg ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pauseme</b> is a (very) simple script that simply executes the command given it with the given arguments. After the command completes, <b>pauseme</b> displays a prompt to press return, and after the user presses return, exits.</p>
<p>It is intended to allow the user to examine output from a command that is invoked in a separate terminal window.</p> <h2>OPTIONS</h2>
<p>This command takes no options</p> <h2>SEE ALSO</h2>
<p>tkdesk(1), cd-tkdesk(1), ed-tkdesk(1), od-tkdesk(1)</p> <h2>AUTHOR</h2>
<p>Christian Bolik (Christian.Bolik@mainz.netsurf.de) wrote the script, Daniel Martin (fizbin@debian.org) wrote the manpage for the Debian Linux distribution.</p>
