---

title: "nvme-security-recv(1)"
name: "nvme-security-recv"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-security-recv/"
description: "nvme-security-recv – Security Recv command"
---

<p>nvme-security-recv – Security Recv command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme security-recv &lt;device&gt; [--size=&lt;size&gt; | -x &lt;size&gt;]
                        [--secp=&lt;security-protocol&gt; | -p &lt;security-protocol&gt;]
                        [--spsp=&lt;protocol-specific&gt; | -s &lt;protocol-specific&gt;]
                        [--nssf=&lt;nvme-specific&gt; | -N &lt;nvme-specific&gt;]
                        [--al=&lt;allocation-length&gt; | -t &lt;allocation-length&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Security Receive command transfers the status and data result of one or more Security Send commands that were previously submitted to the controller.</p>
<p>The association between a Security Receive command and previous Security Send commands is dependent on the Security Protocol. The format of the data to be transferred is dependent on the Security Protocol. Refer to SPC-4 for Security Protocol details.</p>
<p>Each Security Receive command returns the appropriate data corresponding to a Security Send command as defined by the rules of the Security Protocol. The Security Receive command data may not be retained if there is a loss of communication between the controller and host, or if a controller reset occurs.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Target a specific namespace for this security command.</p>
<p>-N &lt;nssf&gt;, --nssf=&lt;nssf&gt;</p>
<p>NVMe Security Specific field. If using security protocol EAh assigned for NVMe use, the NVMe security specific field indicates which reply memory buffer target.</p>
<p>-x &lt;size&gt;, --size=&lt;size&gt;</p>
<p>Size of buffer to allocate. One success it will be printed to STDOUT.</p>
<p>-p &lt;security-protocol&gt;, --secp=&lt;security-protocol&gt;</p>
<p>Security Protocol: This field specifies the security protocol as defined in SPC-4. The controller shall fail the command with Invalid Parameter indicated if a reserved value of the Security Protocol is specified.</p>
<p>-s &lt;security-protocol-specific&gt;, --spsp=&lt;security-protocol-specific&gt;</p>
<p>SP Specific: The value of this field is specific to the Security Protocol as defined in SPC-4.</p>
<p>-t &lt;allocation-length&gt;, --al=&lt;allocation-length&gt;</p>
<p>Allocation Length: The value of this field is specific to the Security Protocol as defined in SPC-4.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Defaults to print in hex.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>--timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No Examples</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
