---
title: "nvme-disconnect(1)"
name: "nvme-disconnect"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-disconnect/"
description: "nvme-disconnect – Disconnect one or more Fabrics controller(s)."
---

<p>nvme-disconnect – Disconnect one or more Fabrics controller(s).</p> <h2>SYNOPSIS</h2>
<pre><code>nvme disconnect [--nqn=&lt;subnqn&gt; | -n &lt;subnqn&gt;]
                        [--device=&lt;device&gt; | -d &lt;device&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Disconnects and removes one or more existing NVMe over Fabrics controllers. If the --nqn option is specified all controllers connecting to the Subsystem identified by subnqn will be removed. If the --device option is specified the controller specified by the --device option will be removed.</p> <h2>OPTIONS</h2>
<p>-n &lt;subnqn&gt;, --nqn &lt;subnqn&gt;</p>
<p>Indicates that all controllers for the NVMe subsystems specified should be removed.</p>
<p>-d &lt;device&gt;, --device &lt;device&gt;</p>
<p>Indicates that the controller with the specified name should be removed.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Disconnect all controllers for a subsystem named nqn.2014-08.com.example:nvme:nvm-subsystem-sn-d78432:</p> <pre># nvme disconnect --nqn=nqn.2014-08.com.example:nvme:nvm-subsystem-sn-d78432</pre> 
<p>•Disconnect the controller nvme4</p> <pre># nvme disconnect --device=nvme4</pre> <h2>SEE ALSO</h2>
<p>nvme-connect(1)</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
