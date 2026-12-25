---
title: "nvme-fdp-feature(1)"
name: "nvme-fdp-feature"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-feature/"
description: "nvme-fdp-feature – Show or change Flexible Data Placement (FDP) Feature"
---

<p>nvme-fdp-feature – Show or change Flexible Data Placement (FDP) Feature</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp &lt;device&gt; [--endgrp-id=&lt;NUM&gt; | -e &lt;NUM&gt;]
                [--enable-conf-idx=&lt;NUM&gt; | -c &lt;NUM&gt;]
                [--disable | -d]
                [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, configure and manage the Flexible Data Placement (FDP) feature.</p>
<p>This command can be used to either show the current FDP feature configuration or change it.</p>
 <pre> If no `--enable-conf-idx` or `--disable` options are provided, the current configuration is
displayed.</pre> <p>If the --enable-conf-idx or --disable options are provided, configuration is changed accordingly. Device may refuse the change if there is a namespace.</p>
<p>The &lt;device&gt; parameter is mandatory and must be a NVMe character device (ex: /dev/nvme0)</p> <h2>OPTIONS</h2>
<p>-e &lt;NUM&gt;, --endgrp-id=&lt;NUM&gt;</p>
<p>Specify the endurance group ID. This option is mandatory if device supports endurance groups.</p>
<p>-c &lt;NUM&gt;, --enable-conf-idx=&lt;NUM&gt;</p>
<p>Enable FDP feature with the specified configuration. The configuration index matches position listed by nvme-fdp-config(1).</p>
<p>-d, --disable</p>
<p>Disable the current FDP feature configuration.</p>
<p>-v, --verbose</p>
<p>Increase verbosity of the output.</p> <h2>SEE ALSO</h2>
<p>nvme-list-endgrp(1) nvme-fdp-config(1)</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
