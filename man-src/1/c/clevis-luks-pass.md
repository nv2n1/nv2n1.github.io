---
title: "clevis-luks-pass(1)"
name: "clevis-luks-pass"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-pass/"
description: "clevis-luks-pass – Extracts the passphrase used for binding a particular slot in a LUKS device"
---

<p>clevis-luks-pass – Extracts the passphrase used for binding a particular slot in a LUKS device</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks pass -d DEV -s SLT</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks pass</b> command extracts the passphrase used for binding a particular slot in a LUKS device. For example:</p>
 <pre>clevis luks pass -d /dev/sda1 -s 1</pre> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The LUKS device on which to extract a passphrase from</p>

<p>•<b>-s</b> <i>SLT</i> : The slot to use for extracting the passphrase</p> <h2>EXAMPLE</h2> <pre>clevis luks pass -d /dev/sda1 -s 1
&lt;passphrase here&gt;</pre> <p>Note that the output of <b>clevis luks pass</b> might be non-printable, in which case it would be better to redirect its output to a file and use it as a key file together with cryptsetup. For instance:</p>
 <pre>clevis luks pass -d /dev/sda1 -s 1 &gt; slot1-passphrase</pre> <p>And the file slot1-passphrase will contain the passphrase associated with slot #1 in /dev/sda1.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-unlock</b><i>(1)</i><b> &lt;clevis-luks-unlock.1.adoc&gt;,</b></p>
