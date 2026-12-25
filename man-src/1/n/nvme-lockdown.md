---
title: "nvme-lockdown(1)"
name: "nvme-lockdown"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-lockdown/"
description: "nvme-lockdown – Send an NVMe Lockdown command to prohibit or allow the execution of command"
---

<p>nvme-lockdown – Send an NVMe Lockdown command to prohibit or allow the execution of command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-lockdown &lt;device&gt; [--ofi=&lt;ofi&gt; | -O &lt;ofi&gt;]
                        [--ifc=&lt;ifc&gt; | -f &lt;ifc&gt;]
                        [--prhbt=&lt;prhbt&gt; | -p &lt;prhbt&gt;]
                        [--scp=&lt;scp&gt; | -s &lt;scp&gt;]
                        [--uuid=&lt;UUID_Index&gt; | -U &lt;UUID_Index&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Lockdown command is used to control the Command and Feature Lockdown capability which configures the prohibition or allowance of execution of the specified command or Set Features command targeting a specific Feature Identifier.</p> <h2>OPTIONS</h2>
<p>-O &lt;ofi&gt;, --ofi=&lt;ofi&gt;</p>
<p>Opcode or Feature Identifier(OFI) specifies the command opcode or Set Features Feature Identifier identified by the Scope field.</p>
<p>-f &lt;ifc&gt;, --ifc=&lt;ifc&gt;</p>
<p>Interface (INF) field identifies the interfaces affected by this command.</p>
<p>-p &lt;prhbt&gt;, --prhbt=&lt;prhbt&gt;</p>
<p>Prohibit (PRHBT) bit specifies whether to prohibit or allow the command opcode or Set Features Feature Identifier specified by this command.</p>
<p>-s &lt;scp&gt;, --scp=&lt;scp&gt;</p>
<p>Scope (SCP) field specifies the contents of the Opcode or Feature Identifier field.</p>
<p>-U &lt;UUID_Index&gt;, --uuid=&lt;UUID_Index&gt;</p>
<p>UUID Index - If this field is set to a non-zero value, then the value of this field is the index of a UUID in the UUID List that is used by the command. If this field is cleared to 0h,then no UUID index is specified.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
