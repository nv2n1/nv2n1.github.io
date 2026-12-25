---
title: "nvme-persistent-event-log(1)"
name: "nvme-persistent-event-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-persistent-event-log/"
description: "nvme-persistent-event-log – Send NVMe persistent event log page request, returns result and log"
---

<p>nvme-persistent-event-log – Send NVMe persistent event log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme persistent-event-log &lt;device&gt; [--action=&lt;action&gt; | -a &lt;action&gt;]
                        [--log-len=&lt;log-len&gt; | -l &lt;log-len&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe persistent event log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned persistent event log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-a &lt;action&gt;, --action=&lt;action&gt;</p>
<p>While try to retrieve this log action the controller shall take during processing this persistent log page command. This mandatory field, based on the value issued it may Read Log Data, Establish Context and Read Log Data or Release Context can occur. For More details see NVM Express 1.4 Spec. Section 5.14.1.13 Persistent Event Log (Log Identifier 0Dh)</p>
<p>-l &lt;log-len&gt;, --log-len=&lt;log-len&gt;</p>
<p>Allocates a buffer of &lt;log-len&gt; bytes size and requests this many bytes be returned in the constructed NVMe command. This param is mandatory. If &lt;log-len&gt; given is 0 and action is 0, it will read the Total Log Length(TLL) of the page.</p>
<p>-b, --raw-binary</p>
<p>Print the raw persistent event log buffer to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the persistent event log page in a human readable format:</p> <pre># nvme persistent-event-log /dev/nvme0</pre> 
<p>•Print the raw persistent event log to a file:</p> <pre># nvme persistent-event-log /dev/nvme0 --raw-binary &gt; persistent_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
