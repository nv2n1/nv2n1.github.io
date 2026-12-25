---
title: "nvme-fdp-events(1)"
name: "nvme-fdp-events"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-events/"
description: "nvme-fdp-events – Get Flexible Data Placement Events"
---

<p>nvme-fdp-events – Get Flexible Data Placement Events</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp events &lt;device&gt; [--endgrp-id=&lt;NUM&gt; | -e &lt;NUM&gt;] [--host-events | -E]
                        [--raw-binary | -b] [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, provide information about events affecting Reclaim Units and media usage in an Endurance Group.</p> <h2>OPTIONS</h2>
<p>-e &lt;NUM&gt;, --endgrp-id=&lt;NUM&gt;</p>
<p>The endurance group identifier to use when requesting the log page.</p>
<p>-E, --host-events</p>
<p>Request the controller to report host events.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
