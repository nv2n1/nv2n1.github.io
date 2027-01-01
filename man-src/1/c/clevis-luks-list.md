---
title: "clevis-luks-list(1)"
name: "clevis-luks-list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-list/"
description: "clevis-luks-list – Lists pins bound to a LUKS device"
---

<p>clevis-luks-list – Lists pins bound to a LUKS device</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks list -d DEV [-s SLT]</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks list</b> command list the pins bound to LUKS device. For example:</p>
 <pre>clevis luks list -d /dev/sda1</pre> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The LUKS device on which to list bound pins</p>

<p>•<b>-s</b> <i>SLT</i> : The slot to use for listing the pin from</p>

<p>•<b>-p</b> : Print only a sorted space-separated list of bound pins</p> <h2>EXAMPLES</h2> <pre>clevis luks list -d /dev/sda1
1: sss '{&quot;t&quot;:1,&quot;pins&quot;:{&quot;tang&quot;:[{&quot;url&quot;:&quot;addr1&quot;},{&quot;url&quot;:&quot;addr2&quot;}],&quot;tpm2&quot;:[{&quot;hash&quot;:&quot;sha256&quot;,&quot;key&quot;:&quot;ecc&quot;}],&quot;sss&quot;:{&quot;t&quot;:1,&quot;pins&quot;:{&quot;tang&quot;:[{&quot;url&quot;:&quot;addr3&quot;}]}}}}'
2: tang '{&quot;url&quot;:&quot;addr&quot;}'
3: tpm2 '{&quot;hash&quot;:&quot;sha256&quot;,&quot;key&quot;:&quot;ecc&quot;,&quot;pcr_bank&quot;:&quot;sha1&quot;,&quot;pcr_ids&quot;:&quot;7&quot;}'</pre>  <pre>clevis luks list -d /dev/sda1 -p
1: sss tang tpm2
2: tang
3: tpm2</pre> <p>As we can see in the example above, <b>/dev/sda1</b> has three slots bound each with a different pin.</p>

<p>•Slot #1 is bound with the <i>sss</i> pin, and uses also tang and tpm2 pins in its policy.</p>

<p>•Slot #2 is bound using the <i>tang</i> pin</p>

<p>•Slot #3 is bound with the <i>tpm2</i> pin</p>
<p>Note that the output of <b>clevis luks list</b> can be used with the <b>clevis luks bind</b> command, such as:</p>
 <pre>clevis luks bind -d /dev/sda1 tpm2 '{&quot;hash&quot;:&quot;sha256&quot;,&quot;key&quot;:&quot;ecc&quot;,&quot;pcr_bank&quot;:&quot;sha1&quot;,&quot;pcr_ids&quot;:&quot;7&quot;}'</pre> <p>And we will bind another slot with a policy similar to the one we have in slot #3. Also note that if you are interested in a particular slot, you can pass the <i>-s SLT</i> argument to <b>clevis luks list</b>:</p>
 <pre>clevis luks list -d /dev/sda1 -s 2
2: tang '{&quot;url&quot;:&quot;addr&quot;}'</pre> <p>In the above example, we listed only the pin bound to slot #2.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-tang</b><i>(1)</i><b> &lt;clevis-encrypt-tang.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-tpm2</b><i>(1)</i><b> &lt;clevis-encrypt-tpm2.1.adoc&gt;,</b> <b></b><i></i><b>clevis-encrypt-sss</b><i>(1)</i><b> &lt;clevis-encrypt-sss.1.adoc&gt;,</b></p>
