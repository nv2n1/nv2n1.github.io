---

title: "nvme-write-uncor(1)"
name: "nvme-write-uncor"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-write-uncor/"
description: "nvme-write-uncor – Send an NVMe write uncorrectable command, return results"
---

<p>nvme-write-uncor – Send an NVMe write uncorrectable command, return results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-write-uncor &lt;device&gt; [--start-block=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--block-count=&lt;nlb&gt; | -c &lt;nlb&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--dir-type=&lt;dtype&gt; | -T &lt;dtype&gt;]
                        [--dir-spec=&lt;dspec&gt; | -S &lt;dspec&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Write Uncorrectable command is used to invalidate a range of logical blocks.</p> <h2>OPTIONS</h2>
<p>-s &lt;slba&gt;, --start-block=&lt;slba&gt;</p>
<p>Start block.</p>
<p>-c, --block-count=&lt;nlb&gt;</p>
<p>Number of logical blocks to write uncorrectable.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Namespace ID use in the command.</p>
<p>-T &lt;dtype&gt;, --dir-type=&lt;dtype&gt;</p>
<p>Directive type</p>
<p>-S &lt;dspec&gt;, --dir-spec=&lt;dspec&gt;</p>
<p>Directive specific</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
