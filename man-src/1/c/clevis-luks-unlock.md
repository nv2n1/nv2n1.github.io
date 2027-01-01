---
title: "clevis-luks-unlock(1)"
name: "clevis-luks-unlock"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-unlock/"
description: "clevis-luks-unlock – Unlocks a LUKS device bound with a Clevis policy"
---

<p>clevis-luks-unlock – Unlocks a LUKS device bound with a Clevis policy</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks unlock -d DEV [-n NAME] [-t SLT]</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks unlock</b> command unlocks a LUKS device using its already provisioned Clevis policy. For example:</p>
 <pre>$ clevis luks unlock -d /dev/sda</pre> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The LUKS device to unlock</p>

<p>•<b>-n</b> <i>NAME</i> : The name to give the unlocked device node</p>

<p>•<b>-t</b> <i>SLT</i> : Test the passphrase for the given slot without unlocking the device</p>

<p>•<b>-o</b> <i>PARAMS</i> : Pass arbitrary parameters to cryptsetup; quote parameters as necessary</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;</b></p>
