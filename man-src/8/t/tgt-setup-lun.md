---
title: "tgt-setup-lun(8)"
name: "tgt-setup-lun"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tgt-setup-lun/"
description: "tgt-setup-lun – Helper script that creates a target, adds a device to the target, and defines initiators that can connect to the target"
---

<p>tgt-setup-lun – Helper script that creates a target, adds a device to the target, and defines initiators that can connect to the target</p> <h2>SYNOPSIS</h2>
<pre><code>tgt-setup-lun -d &lt;device&gt; -n &lt;targetname&gt; [-b &lt;bsname&gt;] [-t &lt;transport&gt;] [-C &lt;control_port&gt;] [initiator_IP...] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a target according to the supplied target_name. tgtd must be running. The format of the default IQN generated from the target name is: &quot;iqn.2001-04.com.&lt;hostname&gt;-&lt;target_name&gt;&quot;, or a complete IQN may be given. The target name must be unique.</p>
<p>The script then adds the requested device to the target. If specific IP addresses are defined, it adds them to the list of allowed initiators for that target. If no IP addresses is defined, it defines that the target accepts any initiator.</p> <h2>EXAMPLES</h2>
<p>Create a target that uses /dev/sdb1 and allows connections only from 192.168.10.81:</p>
 <pre>      tgt-setup-lun -d /dev/sdb1 -n my_target 192.168.10.81
    </pre> <p>Create a target that uses /dev/sdb1 and allows connections only from 192.168.10.81 and 192.168.10.82:</p>
 <pre>      tgt-setup-lun -d /dev/sdb1 -n my_target 192.168.10.81 192.168.10.82
    </pre> <p>Create a target that uses /dev/sdb1 and allows connections from any initiator:</p>
 <pre>      tgt-setup-lun -d /dev/sdb1 -n my_target
    </pre> <p>Display help:</p>
 <pre>      tgt-setup-lun -h
    </pre> <h2>AUTHOR</h2>
<p>Written by Erez Zilber</p> <h2>SEE ALSO</h2>
<p>targets.conf(5), tgtd(8), tgtadm(8), tgtimg(8), tgt-admin(8). <b>https://github.com/fujita/tgt</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;stgt@vger.kernel.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright ï¿½ Voltaire Ltd. 2008.</p>
