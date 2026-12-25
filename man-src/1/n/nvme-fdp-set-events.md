---
title: "nvme-fdp-set-events(1)"
name: "nvme-fdp-set-events"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-set-events/"
description: "nvme-fdp-set-events – Enable or disable FDP events"
---

<p>nvme-fdp-set-events – Enable or disable FDP events</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp set-events &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--placement-handle=&lt;NUM&gt; | -p &lt;NUM&gt;] [--enable | -e]
                        [--event-types=&lt;NUM,&gt; | -t &lt;NUM,&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, enable or disable a list of event types from being generated for the Reclaim Unit Handle reference by the specified Placement Handle.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Namespace identifier.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
