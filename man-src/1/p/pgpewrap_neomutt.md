---
title: "pgpewrap_neomutt(1)"
name: "pgpewrap_neomutt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpewrap_neomutt/"
description: "pgpewrap – NeoMutt command line munging tool"
---

<p>pgpewrap – NeoMutt command line munging tool</p> <h2>SYNTAX</h2>
<p><b>pgpewrap</b> [ <b>flags</b> ] -- <b>prefix</b> [ <b>recipients</b> ]</p> <h2>DESCRIPTION</h2>
<p>This is a little C program which does some command line munging: The first argument is a command to be executed. When <b>pgpewrap</b> encounters a &quot;--&quot; (dash-dash) argument, it will interpret the next argument as a prefix which is put in front of all following arguments.</p> <h2>EXAMPLE</h2><pre>pgpewrap pgpe file -- -r a b c
</pre><p>will execute:</p>

<pre>pgpe file -r a -r b -r c
</pre><p>This script is needed with PGP 5 and with GPG, since their command line interfaces can't be properly served by neomutt's format mechanism.</p>
