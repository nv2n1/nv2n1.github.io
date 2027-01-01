---
title: "if_enc(4)"
name: "if_enc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_enc/"
description: "enc – Encapsulating Interface"
---

<p><code>enc</code> – Encapsulating Interface</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device enc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_enc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>enc</code> interface is a software loopback mechanism that allows hosts or firewalls to filter ipsec(4) traffic using any firewall package that hooks in via the pfil(9) framework.</p>
<p>The <code>enc</code> interface allows an administrator to see incoming and outgoing packets before and after they will be or have been processed by ipsec(4) via tcpdump(1).</p>
<p>The “<code>enc0</code>” interface inherits all IPsec traffic. Thus all IPsec traffic can be filtered based on “<code>enc0</code>”, and all IPsec traffic could be seen by invoking tcpdump(1) on the “<code>enc0</code>” interface.</p>
<p>What can be seen with tcpdump(1) and what will be passed on to the firewalls via the pfil(9) framework can be independently controlled using the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables:</p>
<table> <tr> <td><b>Name</b></td> <td>Defaults</td> <td>Suggested</td> </tr> <tr> <td>net.enc.out.ipsec_bpf_mask</td> <td>0x00000003</td> <td>0x00000001</td> </tr> <tr> <td>net.enc.out.ipsec_filter_mask</td> <td>0x00000001</td> <td>0x00000001</td> </tr> <tr> <td>net.enc.in.ipsec_bpf_mask</td> <td>0x00000001</td> <td>0x00000002</td> </tr> <tr> <td>net.enc.in.ipsec_filter_mask</td> <td>0x00000001</td> <td>0x00000002</td> </tr>
</table>
<p>For the incoming path a value of <code>0x1</code> means “<code>before stripping off the outer header</code>” and <code>0x2</code> means “<code>after stripping off the outer header</code>”. For the outgoing path <code>0x1</code> means “<code>with only the inner header</code>” and <code>0x2</code> means “<code>with outer and inner headers</code>”.</p> <pre>incoming path                                          |------|
---- IPsec processing ---- (before) ---- (after) ----&gt; |      |
                                                       | Host |
&lt;--- IPsec processing ---- (after) ----- (before) ---- |      |
outgoing path                                          |------|</pre> <p>Most people will want to run with the suggested defaults for <code>ipsec_filter_mask</code> and rely on the security policy database for the outer headers.</p>
<p>Note that packets are captured by BPF before firewall processing. The special value 0x4 can be configured in the <var>ipsec_bpf_mask</var> and packets will be also captured after firewall processing.</p> <h2>EXAMPLES</h2>
<p>To see the packets the processed via ipsec(4), adjust the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables according to your need and run:</p>

<p><code>tcpdump -i enc0</code></p> <h2>SEE ALSO</h2>
<p>tcpdump(1), bpf(4), ipf(4), ipfw(4), ipsec(4), pf(4)</p>
