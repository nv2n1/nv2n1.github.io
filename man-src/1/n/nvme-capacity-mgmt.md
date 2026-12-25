---
title: "nvme-capacity-mgmt(1)"
name: "nvme-capacity-mgmt"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-capacity-mgmt/"
description: "nvme-capacity-mgmt – Send capacity management command to configure/create/delete Endurance Groups or NVM Sets, returns results."
---

<p>nvme-capacity-mgmt – Send capacity management command to configure/create/delete Endurance Groups or NVM Sets, returns results.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme capacity-mgmt &lt;device&gt; [--operation=&lt;operation&gt; | -O &lt;operation&gt;]
                        [--element-id=&lt;element-id&gt; | -i &lt;element-id&gt;]
                        [--cap-lower=&lt;cap-lower&gt; | -l &lt;cap-lower&gt;]
                        [--cap-upper=&lt;cap-upper&gt; | -u &lt;cap-upper&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a capacity management command to configure/create/delete the Endurance Groups or NVM Sets with the requested operation and element_id. On success, if the Operation is Create Endurance group or NVM Set, CQE CDW0 contains Created element identifier else CQE CDW0 is reserved.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-O &lt;operation&gt;, --operation=&lt;operation&gt;</p>
<p>Operation to be performed by the controller</p>
<p>-i &lt;element-id&gt;, --element-id=&lt;element-id&gt;</p>
<p>Value specific to the value of the Operation field.</p>
<p>-l &lt;cap-lower&gt;, --cap-lower=&lt;cap-lower&gt;</p>
<p>Least significant 32 bits of the capacity in bytes of the Endurance Group or NVM Set to be created</p>
<p>-u &lt;cap-upper&gt;, --cap-upper=&lt;cap-upper&gt;</p>
<p>Most significant 32 bits of the capacity in bytes of the Endurance Group or NVM Set to be created</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples provided yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
