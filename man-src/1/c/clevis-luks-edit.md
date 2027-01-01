---
title: "clevis-luks-edit(1)"
name: "clevis-luks-edit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-edit/"
description: "clevis-luks-edit – Edit a binding from a clevis-bound slot in a LUKS device"
---

<p>clevis-luks-edit – Edit a binding from a clevis-bound slot in a LUKS device</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks edit [-f] -d DEV -s SLT [-c CONFIG]</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks edit</b> command edits clevis bindings from a LUKS device. For example:</p>
 <pre>clevis luks edit -d /dev/sda1 -s 1</pre> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The LUKS device to edit clevis-bound pins</p>

<p>•<b>-s</b> <i>SLT</i> : The slot to use when editing the clevis binding</p>

<p>•<b>-f</b> : Proceed with the edit operation even if the config is unchanged</p>

<p>•<b>-c</b> <i>CONFIG</i> : The updated config to use</p> <h2>EXAMPLES</h2> <pre>clevis luks list -d /dev/sda1
1: tang '{&quot;url&quot;:&quot;addr&quot;}'</pre> <p>As we can see in the example above, <b>/dev/sda1</b> has one slots bound, in this case, to a <i>tang</i> pin.</p>
<p>We can edit this binding by issuing the following command:</p>
 <pre>clevis luks edit -d /dev/sda1 -s 1</pre> <p>This will open a text editor — the one set in the $EDITOR environment variable, or <i>vi</i>, as a fallback — with the current configuration of this binding to be edited. In this case, we should have the following:</p>
 <pre>{
    &quot;url&quot;: &quot;addr&quot;
}</pre> <p>Once at the editor, we can edit the pin configuration. For <i>tang</i>, we could edit the <i>url</i>, for instance. After completing the change, save the file and exit. The updated configuration will be validated for JSON, and if there are no errors, you will be shown the updated configuration and prompted whether to proceed.</p>
<p>By proceeding, the binding will be updated. There may be required to provide a valid LUKS passphrase for the device.</p>
<p>In the second example, we will update the same device and slot, but we will be providing the updated configuration as well:</p>
 <pre>clevis luks edit -d /dev/sda1 -s 1 -c '{&quot;url&quot;:&quot;new-addr-here&quot;}'</pre> <p>In this case, the binding update will be done in non-interactive mode. Note that it may also be required to provide a LUKS passphrase for the device.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-list</b><i>(1)</i><b> &lt;clevis-luks-list.1.adoc&gt;,</b></p>
