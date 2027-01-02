---
title: "obexpush_atd(1)"
name: "obexpush_atd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obexpush_atd/"
description: "obexpush_atd – Simulate an AT modem to use obexpushd with serial lines"
---

<p>obexpush_atd – Simulate an AT modem to use obexpushd with serial lines</p> <h2>SYNOPSIS</h2>
<pre><code>obexpush_atd [-S ttyPort] [-X subOption] [-d] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>To use obexpushd over simple serial lines, obexpush_atd handles the standard AT command set to let programs switch to OBEX mode transparently.</p> <h2>OPTIONS</h2>
<p><b>-S</b></p>
<p>Use serial line <i>ttyPort</i> for input and output.</p>
<p><b>-X</b></p>
<p>Add additional option to submode handlers. The format for <i>subOption</i> is &quot;<i>mode</i>,<i>option</i>&quot;. The only available mode is currently &quot;o&quot; for the OBEX mode, realized by obexpushd.</p><p>Example (for enabling FBS): -Xo,-t -Xo,FTP</p> <p><b>-d</b></p>
<p>Show debug output.</p>
<p><b>-v</b></p>
<p>Show versions.</p>
<p><b>-h</b></p>
<p>Show the help message.</p> <h2>AUTHORS</h2>
<p><b>Hendrik Sattler</b> &lt;post@hendrik-sattler.de&gt;</p>
<p>conversion to docbook, all other changes</p>
<p><b>Eugeniy Meshcheryakov</b> &lt;eugen@debian.org&gt;</p>
<p>texted the first version of the obexpushd manpage</p>
