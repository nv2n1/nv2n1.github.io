---

title: "nvme-create-ns(1)"
name: "nvme-create-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-create-ns/"
description: "nvme-create-ns – Send NVMe Namespace management command to create namespace, returns results."
---

<p>nvme-create-ns – Send NVMe Namespace management command to create namespace, returns results.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme create-ns &lt;device&gt; [--nsze=&lt;nsze&gt; | -s &lt;nsze&gt;]
                        [--ncap=&lt;ncap&gt; | -c &lt;ncap&gt;]
                        [--flbas=&lt;flbas&gt; | -f &lt;flbas&gt;]
                        [--dps=&lt;dps&gt; | -d &lt;dps&gt;]
                        [--nmic=&lt;nmic&gt; | -m &lt;nmic&gt;]
                        [--anagrp-id=&lt;anagrpid&gt; | -a &lt;anagrpid&gt;]
                        [--nvmset-id=&lt;nvmsetid&gt; | -i &lt;nvmsetid&gt;]
                        [--endg-id=&lt;endgid&gt; | -e &lt;endgid&gt;]
                        [--csi=&lt;command_set_identifier&gt; | -y &lt;command_set_identifier&gt;]
                        [--lbstm=&lt;lbstm&gt; | -l &lt;lbstm&gt;]
                        [--nphndls=&lt;nphndls&gt; | -n &lt;nphndls&gt;]
                        [--block-size=&lt;block-size&gt; | -b &lt;block-size&gt;]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]
                        [--nsze-si=&lt;nsze-si&gt; | -S &lt;nsze-si&gt;]
                        [--ncap-si=&lt;ncap-si&gt; | -C &lt;ncap-si&gt;]
                        [--azr | -z]
                        [--rar=&lt;rar&gt; | -r &lt;rar&gt;]
                        [--ror=&lt;ror&gt; | -O &lt;ror&gt;]
                        [--rnumzrwa=&lt;rnumzrwa&gt; | -u &lt;rnumzrwa&gt;]
                        [--phndls=&lt;placement-handle-list,&gt; | -p &lt;placement-handle-list,&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a namespace management command to create the namespace with the requested settings. On success, the namespace identifier assigned by the controller is returned.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-s, --nsze</p>
<p>The namespace size.</p>
<p>-c, --ncap</p>
<p>The namespace capacity.</p>
<p>-f, --flbas</p>
<p>The namespace formatted logical block size setting. Conflicts with --block-size argument.</p>
<p>-d, --dps</p>
<p>The data protection settings.</p>
<p>-m, --nmic</p>
<p>Namespace multipath and sharing capabilities.</p>
<p>-a, --anagrp-id</p>
<p>ANA Group Identifier. If this value is 0h specifies that the controller determines the value to use</p>
<p>-i &lt;nvmsetid&gt;, --nvmset-id=&lt;nvmsetid&gt;</p>
<p>This field specifies the identifier of the NVM Set.</p>
<p>-e &lt;endgid&gt;, --endg-id=&lt;endgid&gt;</p>
<p>This field specifies the identifier of the endurance group.</p>
<p>-y &lt;command_set_identifier&gt;, --csi=&lt;command_set_identifier&gt;</p>
<p>This field specifies the identifier of command set. if not issued, NVM Command Set will be selected.</p>
<p>-l &lt;lbstm&gt;, --lbstm=&lt;lbstm&gt;</p>
<p>Logical Block Storage Tag Mask for end-to-end protection.</p>
<p>-n &lt;nphndls&gt;, --nphndls=&lt;nphndls&gt;</p>
<p>Number of Placement Handle included in the Placement Handle List. If the Flexible Data Placement capability is not supported or not enabled in specified Endurance Group, then the controller shall ignore this field.</p>
<p>-b, --block-size</p>
<p>Target block size the new namespace should be formatted as. Potential FLBAS values will be values will be scanned and the lowest numbered will be selected for the create-ns operation. Conflicts with --flbas argument.</p>
<p>-S, --nsze-si</p>
<p>The namespace size (NSZE) in standard SI units (aligned on 1Mib boundaries, unless the controller recommends a different value, see namespace granularity). The value SI suffixed is divided by the namespace LBA size to set as NSZE. If the value not suffixed it is set as same with the nsze option.</p>
<p>-C, --ncap-si</p>
<p>The namespace capacity (NCAP) in standard SI units (aligned on 1Mib boundaries, unless the controller recommends a different value, see namespace granularity). The value SI suffixed is divided by the namespace LBA size to set as NCAP. If the value not suffixed it is set as same with the ncap option.</p>
<p>-z, --azr</p>
<p>Allocate ZRWA Resources. If set to 1, then the namespace is to be created with the number of ZRWA resource specified in the RNUMZRWA field of this data structure. If cleared to 0, then no ZRWA resources are allocated to the namespace to be created.</p>
<p>-r &lt;rar&gt;, --rar=&lt;rar&gt;</p>
<p>Requested Active Resources. This field specifies the number of active resources to be allocated to the created namespace.</p>
<p>-O &lt;ror&gt;, --ror=&lt;ror&gt;</p>
<p>Requested Open Resources. This field specifies the number of open resources to be allocated to the created namespace.</p>
<p>-u &lt;rnumzrwa&gt;, --rnumzrwa=&lt;rnumzrwa&gt;</p>
<p>Requested Number of ZRWA Resources. This field specifies the number of ZRWA resources to be allocated to the created namespace.</p>
<p>-p &lt;placement-handle-list,&gt;, --phndls=&lt;placement-handle-list,&gt;</p>
<p>The comma separated list of Reclaim Unit Handle Identifier to be associated with each Placement Handle.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value 120,000. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Create a namespace:</p> <pre># nvme create-ns /dev/nvme0 --nsze 11995709440 --ncap 1199570940 --flbas 0 --dps 0 --nmic 0
# nvme create-ns /dev/nvme0 --nsze-si 6.14T --ncap 1199570940 --flbas 0 --dps 0 --nmic 0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
