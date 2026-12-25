---

title: "nvme-dsm(1)"
name: "nvme-dsm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-dsm/"
description: "nvme-dsm – Send NVMe Data Set Management, return results"
---

<p>nvme-dsm – Send NVMe Data Set Management, return results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme dsm &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--ctx-attrs=&lt;attribute-list,&gt; | -a &lt;attribute-list,&gt;]
                        [--blocks=&lt;nlb-list,&gt; | -b &lt;nlb-list,&gt;]
                        [--slbs=&lt;slba-list,&gt; | -s &lt;slba-list,&gt;]
                        [--ad=&lt;deallocate&gt; | -d &lt;deallocate&gt;]
                        [--idw=&lt;write&gt; | -w &lt;write&gt;] [--idr=&lt;read&gt; | -r &lt;read&gt;]
                        [--cdw11=&lt;cdw11&gt; | -c &lt;cdw11&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a Data Set Management command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If the character device is given, the '--namespace-id' option is mandatory, otherwise it will use the ns-id of the namespace for the block device you opened. For block devices, the ns-id used can be overridden with the same option.</p>
<p>You must specify at least one of the values for range list. If the range lists provided do not list the same number of elements, the default values for the remaining in the range will be set to 0.</p>
<p>The command dword 11 may be provided at the command line. For convenience, the current defined attributes (discard, integral read/write) for a data-set management have flags. If cdw11 is specified, this will override any settings from the flags may have provided.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Sends the command with the requested nsid. This is required for the character devices, or overrides the block nsid if given.</p>
<p>-a &lt;attribute-list,&gt;, --ctx-attrs=&lt;attribute-list&gt;</p>
<p>Comma separated list of the context attributes in each range</p>
<p>-b &lt;nlb-list,&gt;, --blocks=&lt;nlb-list,&gt;</p>
<p>Comma separated list of the number of blocks in each range</p>
<p>-s &lt;slba-list,&gt;, --slbs=&lt;slba-list,&gt;</p>
<p>Comma separated list of the starting block in each range</p>
<p>-d &lt;deallocate&gt;, --ad=&lt;deallocate&gt;</p>
<p>Attribute Deallocate.</p>
<p>-w &lt;write&gt;, --idw=&lt;write&gt;</p>
<p>Attribute Integral Dataset for Write.</p>
<p>-r &lt;read&gt;, --idr=&lt;read&gt;</p>
<p>Attribute Integral Dataset for Read.</p>
<p>-c &lt;cdw11&gt;, --cdw11=&lt;cdw11&gt;</p>
<p>All the command command dword 11 attributes. Use exclusive from specifying individual attributes</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
