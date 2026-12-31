---
title: "sepolicy(8)"
name: "sepolicy"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sepolicy/"
description: "sepolicy – SELinux Policy Inspection tool"
---

<p>sepolicy – SELinux Policy Inspection tool</p>
 <h2>SYNOPSIS</h2>
<p>sepolicy [-h] [-P policy_path ] {booleans,communicate,generate,interface,manpage,network,transition} OPTIONS</p><p>Arguments:</p><pre><code>booleans
Query SELinux policy to see description of booleans sepolicy-boolean(8)
communicate
Query SELinux policy to see if domains can communicate with each other sepolicy-communicate(8)
generate
Generate SELinux Policy module template sepolicy-generate(8)
gui
Launch Graphical User Interface for SELinux Policy, requires policycoreutils-gui package. sepolicy-gui(8)
interface
Print SELinux Policy interface information sepolicy-interface(8)
manpage
Generate SELinux man pages sepolicy-manpage(8)
network
Query SELinux policy network information sepolicy-network(8)
transition
Query SELinux Policy to see how a source process domain can transition to the target process domain sepolicy-transition(8)</code></pre><h2>DESCRIPTION</h2>
<p>sepolicy is a tools set that will query the installed SELinux policy and generate useful reports, man pages, or even new policy modules. See the argument specific man pages for options and descriptions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-P, --policy</i></dt> 
<dd>Alternate policy to analyze. (Defaults to currently installed policy /sys/fs/selinux/policy)</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message  </dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-sepolicy-booleans/">sepolicy-booleans</a>(8), <a href="/docs/linux/man/8-sepolicy-communicate/">sepolicy-communicate</a>(8), <a href="/docs/linux/man/8-sepolicy-generate/">sepolicy-generate</a>(8),<a href="/docs/linux/man/8-sepolicy-gui/">sepolicy-gui</a>(8), <a href="/docs/linux/man/8-sepolicy-interface/">sepolicy-interface</a>(8), <a href="/docs/linux/man/8-sepolicy-network/">sepolicy-network</a>(8), <a href="/docs/linux/man/8-sepolicy-manpage/">sepolicy-manpage</a>(8), <a href="/docs/linux/man/8-sepolicy-transition/">sepolicy-transition</a>(8)</p>
