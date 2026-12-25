---

title: "nvme-get-log(1)"
name: "nvme-get-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-get-log/"
description: "nvme-get-log – Retrieves a log page from an NVMe device"
---

<p>nvme-get-log – Retrieves a log page from an NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme get-log &lt;device&gt; [--log-id=&lt;log-id&gt; | -i &lt;log-id&gt;]
                        [--log-len=&lt;log-len&gt; | -l &lt;log-len&gt;]
                        [--aen=&lt;aen&gt; | -a &lt;aen&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--raw-binary | -b]
                        [--lpo=&lt;offset&gt; | -L &lt;offset&gt;]
                        [--lsp=&lt;field&gt; | -s &lt;field&gt;]
                        [--lsi=&lt;field&gt; | -S &lt;field&gt;]
                        [--rae | -r]
                        [--csi=&lt;command_set_identifier&gt; | -y &lt;command_set_identifier&gt;]
                        [--ot=&lt;offset_type&gt; | -O &lt;offset_type&gt;]
                        [--xfer-len=&lt;length&gt; | -x &lt;length&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves an arbitrary NVMe log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned log structure may be returned in one of several ways depending on the option flags; the structure may be displayed in hex by the program or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-l &lt;log-len&gt;, --log-len=&lt;log-len&gt;</p>
<p>Allocates a buffer of &lt;log-len&gt; bytes size and requests this many bytes be returned in the constructed NVMe command. This param is mandatory.</p>
<p>-i &lt;log-id&gt;, --log-id=&lt;log-id&gt;</p>
<p>Sets the commands requested log-id to &lt;log-id&gt;. Defaults to 0.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0x00 | <i>supported-log-pages</i></td> <td style="vertical-align: top;">Supported Log Pages</td> </tr> <tr> <td style="vertical-align: top;">0x01 | <i>error</i></td> <td style="vertical-align: top;">Error Information</td> </tr> <tr> <td style="vertical-align: top;">0x02 | <i>smart</i></td> <td style="vertical-align: top;">SMART / Health Information</td> </tr> <tr> <td style="vertical-align: top;">0x03 | <i>fw-slot</i></td> <td style="vertical-align: top;">Firmware Slot Information</td> </tr> <tr> <td style="vertical-align: top;">0x04 | <i>changed-ns</i></td> <td style="vertical-align: top;">Changed Namespace List</td> </tr> <tr> <td style="vertical-align: top;">0x05 | <i>cmd-effects</i></td> <td style="vertical-align: top;">Commands Supported and Effects</td> </tr> <tr> <td style="vertical-align: top;">0x06 | <i>device-self-test</i></td> <td style="vertical-align: top;">Device Self-test</td> </tr> <tr> <td style="vertical-align: top;">0x07 | <i>telemetry-host</i></td> <td style="vertical-align: top;">Telemetry Host-Initiated</td> </tr> <tr> <td style="vertical-align: top;">0x08 | <i>telemetry-ctrl</i></td> <td style="vertical-align: top;">Telemetry Controller-Initiated</td> </tr> <tr> <td style="vertical-align: top;">0x09 | <i>endurance-group</i></td> <td style="vertical-align: top;">Endurance Group Information</td> </tr> <tr> <td style="vertical-align: top;">0x0a | <i>predictable-lat-nvmset</i></td> <td style="vertical-align: top;">Predictable Latency Per NVM Set</td> </tr> <tr> <td style="vertical-align: top;">0x0b | <i>predictable-lat-agg</i></td> <td style="vertical-align: top;">Predictable Latency Event Aggregate</td> </tr> <tr> <td style="vertical-align: top;">0x0c | <i>ana</i></td> <td style="vertical-align: top;">Asymmetric Namespace Access</td> </tr> <tr> <td style="vertical-align: top;">0x0d | <i>persistent-event</i></td> <td style="vertical-align: top;">Persistent Event Log</td> </tr> <tr> <td style="vertical-align: top;">0x0e | <i>lba-status</i></td> <td style="vertical-align: top;">LBA Status Information</td> </tr> <tr> <td style="vertical-align: top;">0x0f | <i>endurance-grp-evt</i></td> <td style="vertical-align: top;">Endurance Group Event Aggregate</td> </tr> <tr> <td style="vertical-align: top;">0x10 | <i>media-unit-status</i></td> <td style="vertical-align: top;">Media Unit Status</td> </tr> <tr> <td style="vertical-align: top;">0x11 | <i>supported-cap-config-list</i></td> <td style="vertical-align: top;">Supported Capacity Configuration Lis</td> </tr> <tr> <td style="vertical-align: top;">0x12 | <i>fid-supported-effects</i></td> <td style="vertical-align: top;">Feature Identifiers Supported and Effects</td> </tr> <tr> <td style="vertical-align: top;">0x13 | <i>mi-cmd-supported-effects</i></td> <td style="vertical-align: top;">NVMe-MI Commands Supported and Effects</td> </tr> <tr> <td style="vertical-align: top;">0x14 | <i>cmd-and-feat-lockdown</i></td> <td style="vertical-align: top;">Command and Feature Lockdown</td> </tr> <tr> <td style="vertical-align: top;">0x15 | <i>boot-partition</i></td> <td style="vertical-align: top;">Boot Partition</td> </tr> <tr> <td style="vertical-align: top;">0x16 | <i>rotational-media-info</i></td> <td style="vertical-align: top;">Rotational Media Information</td> </tr> <tr> <td style="vertical-align: top;">0x17 | <i>dispersed-ns-participating-ns</i></td> <td style="vertical-align: top;">Dispersed Namespace Participating NVM Subsystems</td> </tr> <tr> <td style="vertical-align: top;">0x18 | <i>mgmt-addr-list</i></td> <td style="vertical-align: top;">Management Address List</td> </tr> <tr> <td style="vertical-align: top;">0x19 | <i>phy-rx-eom</i></td> <td style="vertical-align: top;">Physical Interface Receiver Eye Opening Measurement</td> </tr> <tr> <td style="vertical-align: top;">0x1a | <i>reachability-groups</i></td> <td style="vertical-align: top;">Reachability Groups</td> </tr> <tr> <td style="vertical-align: top;">0x1b | <i>reachability-associations</i></td> <td style="vertical-align: top;">Reachability Associations</td> </tr> <tr> <td style="vertical-align: top;">0x1c | <i>changed-alloc-ns-list</i></td> <td style="vertical-align: top;">Changed Allocated Namespace List</td> </tr> <tr> <td style="vertical-align: top;">0x20 | <i>fdp-configs</i></td> <td style="vertical-align: top;">FDP Configurations</td> </tr> <tr> <td style="vertical-align: top;">0x21 | <i>fdp-ruh-usage</i></td> <td style="vertical-align: top;">Reclaim Unit Handle Usage</td> </tr> <tr> <td style="vertical-align: top;">0x22 | <i>fdp-stats</i></td> <td style="vertical-align: top;">FDP Statistics</td> </tr> <tr> <td style="vertical-align: top;">0x23 | <i>fdp-events</i></td> <td style="vertical-align: top;">FDP Events</td> </tr> <tr> <td style="vertical-align: top;">0x70 | <i>discover</i></td> <td style="vertical-align: top;">Discovery</td> </tr> <tr> <td style="vertical-align: top;">0x71 | <i>host-discover</i></td> <td style="vertical-align: top;">Host Discovery</td> </tr> <tr> <td style="vertical-align: top;">0x72 | <i>ave-discover</i></td> <td style="vertical-align: top;">AVE Discovery</td> </tr> <tr> <td style="vertical-align: top;">0x73 | <i>pull-model-ddc-req</i></td> <td style="vertical-align: top;">Pull Model DDC Request</td> </tr> <tr> <td style="vertical-align: top;">0x80 | <i>reservation</i></td> <td style="vertical-align: top;">Reservation Notification</td> </tr> <tr> <td style="vertical-align: top;">0x81 | <i>sanitize</i></td> <td style="vertical-align: top;">Sanitize Status</td> </tr> <tr> <td style="vertical-align: top;">0xbf | <i>zns-changed-zones</i></td> <td style="vertical-align: top;">Changed Zone List</td> </tr>
</table>
 <p>-a &lt;aen&gt;, --aen=&lt;aen&gt;</p>
<p>Convenience field for extracting log information based on an asynchronous event notification result. This will override log-id and log-len, if set.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Sets the command’s nsid value to the given nsid. Defaults to 0xffffffff if not given. This option may not affect anything depending on the log page, which may or may not be specific to a namespace.</p>
<p>-b, --raw-binary</p>
<p>Print the raw log buffer to stdout.</p>
<p>-L &lt;offset&gt;, --lpo=&lt;offset&gt;</p>
<p>The log page offset specifies the location within a log page to start returning data from. It’s Dword-aligned and 64-bits.</p>
<p>-s &lt;field&gt;, --lsp=&lt;field&gt;</p>
<p>The log specified field of LID.</p>
<p>-S &lt;field&gt;, --lsi=&lt;field&gt;</p>
<p>The log specified field of Log Specific Identifier.</p>
<p>-r, --rae</p>
<p>Retain an Asynchronous Event.</p>
<p>-y &lt;command_set_identifier&gt;, --csi=&lt;command_set_identifier&gt;</p>
<p>This field specifies the identifier of command set. if not issued, NVM Command Set will be selected.</p>
<p>-O, --ot</p>
<p>This field specifies the offset type. If set to false, the Log Page Offset Lower field and the Log Page Offset Upper field specify the byte offset into the log page to be returned. If set to true, the Log Page Offset Lower field and the Log Page Offset Upper field specify the index into the list of data structures in the log page to be returned. The default is byte offset. If the option is specified the index mode is used.</p>
<p>-x &lt;length&gt;</p>
<p>--xfer-len &lt;length&gt;: Specify the read chunk size. The length argument is expected to be a multiple of 4096. The default size is 4096.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Get 512 bytes from log page 2</p> <pre># nvme get-log /dev/nvme0 --log-id=2 --log-len=512</pre> <p>The above example will get log page 2 (SMART), and request 512 bytes. On success, the returned log will be dumped in hex and not interpreted by the program.</p> 
<p>•Have the program return the raw log page in binary:</p> <pre># nvme get-log /dev/nvme0 -log-id=2 --log-len=512 --raw-binary &gt; log_page_2.raw
# nvme get-log /dev/nvme0 -i 2 -l 512 -b &gt; log_page_2.raw</pre> <p>It is not a good idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
