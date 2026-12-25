---

title: "nvme-security-send(1)"
name: "nvme-security-send"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-security-send/"
description: "nvme-security-send – Security Send command"
---

<p>nvme-security-send – Security Send command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme security-send &lt;device&gt; [--file=&lt;file&gt; | -f &lt;file&gt;]
                        [--secp=&lt;security-protocol&gt; | -p &lt;security-protocol&gt;]
                        [--spsp=&lt;protocol-specific&gt; | -s &lt;protocol-specific&gt;]
                        [--tl=&lt;transfer-length&gt; | -t &lt;transfer-length&gt;]
                        [--nssf=&lt;nvme-specific&gt; | -N &lt;nvme-specific&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Security Send command is used to transfer security protocol data to the controller. The data structure transferred to the controller as part of this command contains security protocol specific commands to be performed by the controller. The data structure transferred may also contain data or parameters associated with the security protocol commands. Status and data that is to be returned to the host for the security protocol commands submitted by a Security Send command are retrieved with the Security Receive command.</p>
<p>The association between a Security Send command and subsequent Security Receive command is Security Protocol field dependent as defined in SPC-4.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Target a specific namespace for this security command.</p>
<p>-N &lt;nssf&gt;, --nssf=&lt;nssf&gt;</p>
<p>NVMe Security Specific field. If using security protocol EAh assigned for NVMe use, the NVMe security specific field indicates which reply memory buffer target.</p>
<p>-f &lt;file&gt;, --file=&lt;file&gt;</p>
<p>Path to file used as the security protocol’s payload. Required argument.</p>
<p>-p &lt;security-protocol&gt;, --secp=&lt;security-protocol&gt;</p>
<p>Security Protocol: This field specifies the security protocol as defined in SPC-4. The controller shall fail the command with Invalid Parameter indicated if a reserved value of the Security Protocol is specified.</p>
<p>-s &lt;security-protocol-specific&gt;, --spsp=&lt;security-protocol-specific&gt;</p>
<p>SP Specific: The value of this field is specific to the Security Protocol as defined in SPC-4.</p>
<p>-t &lt;trans-length&gt;, --tl=&lt;trans-length&gt;</p>
<p>Transfer Length: The value of this field is specific to the Security Protocol as defined in SPC-4.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>--timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No Examples</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
