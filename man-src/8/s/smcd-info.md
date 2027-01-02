---
title: "smcd-info(8)"
name: "smcd-info"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcd-info/"
description: "smcd-info – Print generic information about SMC"
---

<p>smcd-info – Print generic information about SMC</p>
<p>smcr-info - Print generic information about SMC</p>

 <h2>SYNOPSIS</h2>
<p>smcd [ OPTIONS ] info { show | help }</p><p>smcr [ OPTIONS ] info { show | help }</p><h2>DESCRIPTION</h2>
<p>The <b>smcd info</b> and <b>smcr info</b> commands display generic SMC information from the kernel and the hardware.</p>
 <h3>smcd,smcr info show</h3>
<p>show the information output</p> <h3>Kernel Capabilities</h3>
<p>Shows the Linux kernel's SMC capabilities independent of any hardware prerequisites</p> <h3>Hardware Capabilities</h3>
<p>Shows the hardware's capabilities independent of support in Linux</p>

 <h2>EXAMPLES</h2>
<p>1. Show the SMC information <br/> <b># smcd info</b> <br/> <b># smcr info</b></p>

 <h2>SEE ALSO</h2>
<p><b>smcd</b>(8), <b>smcr</b>(8)</p>
