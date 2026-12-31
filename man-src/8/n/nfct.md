---
title: "nfct(8)"
name: "nfct"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfct/"
description: "nfct – command line tool to configure with the connection tracking system"
---

<p>nfct – command line tool to configure with the connection tracking system</p> <h2>SYNOPSIS</h2>
<pre><code>nfct command subsystem [parameters]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfct</b> is the command line tool that allows you to configure the Connection Tracking System.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>list </b></dt> 
<dd>List the existing objects.</dd> 
<dt><b>add </b></dt> 
<dd>Add new object.</dd> 
<dt><b>delete </b></dt> 
<dd>Delete an object.</dd> 
<dt><b>get </b></dt> 
<dd>Get an existing object.</dd> 
<dt><b>flush </b></dt> 
<dd>Flush the accounting object table.</dd> 
<dt><b>disable </b></dt> 
<dd>This command is for the helper subsystem. It allows you to disable enqueueing packets to userspace for helper inspection.</dd> 
<dt><b>default-set </b></dt> 
<dd>This command is for the timeout subsystem. It allows you to set default protocol timeouts.</dd> 
<dt><b>default-get </b></dt> 
<dd>This command is for the timeout subsystem. It allows you to get the default protocol timeouts.</dd>
</dl> <h2>SUBSYS</h2>
<p>By the time this manpage has been written, the supported subsystems are <b>timeout</b> and <b>helper.</b></p>
<dl> 
<dt><b>timeout </b></dt> 
<dd>The timeout subsystem allows you to define fine-grain timeout policies.</dd> 
<dt><b>helper </b></dt> 
<dd>The helper subsystem allows you to configure userspace helpers.</dd> 
<dt><b>version </b></dt> 
<dd>Displays the version information.</dd> 
<dt><b>help </b></dt> 
<dd>Displays the help message.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt><b>nfct add timeout test-tcp inet tcp established 100 close 10 close_wait 10</b></dt> 
 
<dt>This creates a timeout policy for tcp using 100 seconds for the ESTABLISHED state, 10 seconds for CLOSE state and 10 seconds for the CLOSE_WAIT state.</dt> 
 
<dt>Then, you can attach the timeout policy with the iptables CT target:</dt> 
 
<dt><b>iptables -I PREROUTING -t raw -p tcp -j CT --timeout test-tcp</b></dt> 
 
<dt><b>iptables -I OUTPUT -t raw -p tcp -j CT --timeout test-tcp</b></dt> 
 
<dt>You can test that the timeout policy with:</dt> 
 
<dt><b>conntrack -E -p tcp</b></dt> 
 
<dt>It should display:</dt> 
 
<dt><b>[UPDATE] tcp 6 100 ESTABLISHED src=192.168.39.100 dst=57.126.1.20 sport=56463 dport=80 src=57.126.1.20 dst=192.168.39.100 sport=80 dport=56463 [ASSURED]</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8),<b><a href="/docs/linux/man/8-conntrack/">conntrack</a></b>(8)</p> <h2>BUGS</h2>
<p>Please, report them to netfilter-devel@vger.kernel.org or file a bug in Netfilter's bugzilla (https://bugzilla.netfilter.org).</p> <h2>AUTHORS</h2>
<p>Pablo Neira Ayuso wrote and maintains the nfct tool.</p>
<p>Man page written by Pablo Neira Ayuso &lt;pablo@netfilter.org&gt;.</p>
