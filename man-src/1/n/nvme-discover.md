---
title: "nvme-discover(1)"
name: "nvme-discover"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-discover/"
description: "nvme-discover – Send Get Log Page request to Discovery Controller."
---

<p>nvme-discover – Send Get Log Page request to Discovery Controller.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme discover [--transport=&lt;trtype&gt; | -t &lt;trtype&gt;]
                        [--nqn=&lt;subnqn&gt; | -n &lt;subnqn&gt;]
                        [--traddr=&lt;traddr&gt; | -a &lt;traddr&gt;]
                        [--trsvcid=&lt;trsvcid&gt; | -s &lt;trsvcid&gt;]
                        [--host-traddr=&lt;traddr&gt; | -w &lt;traddr&gt;]
                        [--host-iface=&lt;iface&gt; | -f &lt;iface&gt;]
                        [--hostnqn=&lt;hostnqn&gt; | -q &lt;hostnqn&gt;]
                        [--hostid=&lt;hostid&gt; | -I &lt;hostid&gt;]
                        [--raw=&lt;filename&gt; | -r &lt;filename&gt;]
                        [--device=&lt;device&gt; | -d &lt;device&gt;]
                        [--config=&lt;filename&gt; | -J &lt;filename&gt;]
                        [--keep-alive-tmo=&lt;sec&gt; | -k &lt;sec&gt;]
                        [--reconnect-delay=&lt;#&gt; | -c &lt;#&gt;]
                        [--ctrl-loss-tmo=&lt;#&gt; | -l &lt;#&gt;]
                        [--nr-io-queues=&lt;#&gt; | -i &lt;#&gt;]
                        [--nr-write-queues=&lt;#&gt; | -W &lt;#&gt;]
                        [--nr-poll-queues=&lt;#&gt; | -P &lt;#&gt;]
                        [--queue-size=&lt;#&gt; | -Q &lt;#&gt;] [--keyring=&lt;#&gt;]
                        [--tls_key=&lt;#&gt;] [--hdr-digest | -g] [--data-digest | -G]
                        [--persistent | -p] [--quiet] [--tls] [--concat]
                        [--dump-config | -O] [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]
                        [--force] [--nbft] [--no-nbft] [--nbft-path=&lt;STR&gt;]
                        [--context=&lt;STR&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Send one or more Get Log Page requests to a NVMe-over-Fabrics Discovery Controller.</p>
<p>If no parameters are given, then <i>nvme discover</i> will attempt to find a /etc/nvme/discovery.conf file to use to supply a list of Discovery commands to run. If no /etc/nvme/discovery.conf file exists, the command will quit with an error.</p>
<p>Otherwise, a specific Discovery Controller should be specified using the --transport, --traddr, and if necessary the --trsvcid flags. A Discovery request will then be sent to the specified Discovery Controller.</p> <h2>BACKGROUND</h2>
<p>The NVMe-over-Fabrics specification defines the concept of a Discovery Controller that an NVMe Host can query on a fabric network to discover NVMe subsystems contained in NVMe Targets which it can connect to on the network. The Discovery Controller will return Discovery Log Pages that provide the NVMe Host with specific information (such as network address and unique subsystem NQN) the NVMe Host can use to issue an NVMe connect command to connect itself to a storage resource contained in that NVMe subsystem on the NVMe Target.</p>
<p>Note that the base NVMe specification defines the NQN (NVMe Qualified Name) format which an NVMe endpoint (device, subsystem, etc) must follow to guarantee a unique name under the NVMe standard. In particular, the Host NQN uniquely identifies the NVMe Host, and may be used by the Discovery Controller to control what NVMe Target resources are allocated to the NVMe Host for a connection.</p>
<p>A Discovery Controller has it’s own NQN defined in the NVMe-over-Fabrics specification, <b>nqn.2014-08.org.nvmexpress.discovery</b>. All Discovery Controllers must use this NQN name. This NQN is used by default by nvme-cli for the <i>discover</i> command.</p> <h2>OPTIONS</h2>
<p>-t &lt;trtype&gt;, --transport=&lt;trtype&gt;</p>
<p>This field specifies the network fabric being used for a NVMe-over-Fabrics network. Current string values include:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">rdma</td> <td style="vertical-align: top;">The network fabric is an rdma network (RoCE, iWARP, Infiniband, basic rdma, etc)</td> </tr> <tr> <td style="vertical-align: top;">fc</td> <td style="vertical-align: top;"><b>WIP</b> The network fabric is a Fibre Channel network.</td> </tr> <tr> <td style="vertical-align: top;">tcp</td> <td style="vertical-align: top;">The network fabric is a TCP/IP network.</td> </tr> <tr> <td style="vertical-align: top;">loop</td> <td style="vertical-align: top;">Connect to a NVMe over Fabrics target on the local host</td> </tr>
</table>
 <p>-n &lt;subnqn&gt;, --nqn &lt;subnqn&gt;</p>
<p>This field specifies the name for the NVMe subsystem to connect to.</p>
<p>-a &lt;traddr&gt;, --traddr=&lt;traddr&gt;</p>
<p>This field specifies the network address of the Discovery Controller. For transports using IP addressing (e.g. rdma) this should be an IP-based address (ex. IPv4).</p>
<p>-s &lt;trsvcid&gt;, --trsvcid=&lt;trsvcid&gt;</p>
<p>This field specifies the transport service id. For transports using IP addressing (e.g. rdma) this field is the port number. By default, the IP port number for the RDMA transport is 4420.</p>
<p>-w &lt;traddr&gt;, --host-traddr=&lt;traddr&gt;</p>
<p>This field specifies the network address used on the host to connect to the Controller. For TCP, this sets the source address on the socket.</p>
<p>-f &lt;iface&gt;, --host-iface=&lt;iface&gt;</p>
<p>This field specifies the network interface used on the host to connect to the Controller (e.g. IP eth1, enp2s0, enx78e7d1ea46da). This forces the connection to be made on a specific interface instead of letting the system decide.</p>
<p>-q &lt;hostnqn&gt;, --hostnqn=&lt;hostnqn&gt;</p>
<p>Overrides the default host NQN that identifies the NVMe Host. If this option is not specified, the default is read from /etc/nvme/hostnqn first. If that does not exist, the autogenerated NQN value from the NVMe Host kernel module is used next.</p>
<p>-I &lt;hostid&gt;, --hostid=&lt;hostid&gt;</p>
<p>UUID(Universally Unique Identifier) to be discovered which should be formatted.</p>
<p>-r &lt;filename&gt;, --raw=&lt;filename&gt;</p>
<p>This field will take the output of the <i>nvme discover</i> command and dump it to a raw binary file. By default <i>nvme discover</i> will dump the output to stdout.</p>
<p>-d &lt;device&gt;, --device=&lt;device&gt;</p>
<p>This field takes a device as input. It must be a persistent device associated with a Discovery Controller previously created by the command &quot;connect-all&quot; or &quot;discover&quot;. &lt;device&gt; follows the format nvme*, eg. nvme0, nvme1.</p>
<p>-J &lt;filename&gt;, --config=&lt;filename&gt;</p>
<p>Use the specified JSON configuration file instead of the default /etc/nvme/config.json file or <i>none</i> to not read in an existing configuration file. The JSON configuration file format is documented in <b>https://github.com/linux-nvme/libnvme/blob/master/doc/config-schema.json</b></p>
<p>-k &lt;#&gt;, --keep-alive-tmo=&lt;#&gt;</p>
<p>Overrides the default keep alive timeout (in seconds). This option will be ignored for discovery, and it is only implemented for completeness.</p>
<p>-c &lt;#&gt;, --reconnect-delay=&lt;#&gt;</p>
<p>Overrides the default delay (in seconds) before reconnect is attempted after a connect loss.</p>
<p>-l &lt;#&gt;, --ctrl-loss-tmo=&lt;#&gt;</p>
<p>Overrides the default controller loss timeout period (in seconds).</p>
<p>-i &lt;#&gt;, --nr-io-queues=&lt;#&gt;</p>
<p>Overrides the default number of I/O queues create by the driver. This option will be ignored for the discovery, and it is only implemented for completeness.</p>
<p>-W &lt;#&gt;, --nr-write-queues=&lt;#&gt;</p>
<p>Adds additional queues that will be used for write I/O.</p>
<p>-P &lt;#&gt;, --nr-poll-queues=&lt;#&gt;</p>
<p>Adds additional queues that will be used for polling latency sensitive I/O.</p>
<p>-Q &lt;#&gt;, --queue-size=&lt;#&gt;</p>
<p>Overrides the default number of elements in the I/O queues created by the driver which can be found at drivers/nvme/host/fabrics.h. This option will be ignored for the discovery, and it is only implemented for completeness.</p>
<p>--keyring=&lt;#&gt;</p>
<p>Keyring for TLS key lookup.</p>
<p>--tls_key=&lt;#&gt;</p>
<p>TLS key for the connection (TCP).</p>
<p>-g, --hdr-digest</p>
<p>Generates/verifies header digest (TCP).</p>
<p>-G, --data-digest</p>
<p>Generates/verifies data digest (TCP).</p>
<p>-p, --persistent</p>
<p>Don’t remove the discovery controller after retrieving the discovery log page.</p>
<p>--tls</p>
<p>Enable TLS encryption (TCP).</p>
<p>--concat</p>
<p>Enable secure concatenation (TCP).</p>
<p>--quiet</p>
<p>Suppress already connected errors.</p>
<p>-O, --dump-config</p>
<p>Print out resulting JSON configuration file to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>--force</p>
<p>Disable the built-in persistent discover connection rules. Combined with --persistent flag, always create new persistent discovery connection.</p>
<p>--nbft</p>
<p>Only look at NBFT tables</p>
<p>--no-nbft</p>
<p>Do not look at NBFT tables</p>
<p>--nbft-path=&lt;STR&gt;</p>
<p>Use a user-defined path to the NBFT tables</p>
<p>--context &lt;STR&gt;</p>
<p>Set the execution context to &lt;STR&gt;. This allows to coordinate the management of the global resources.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Query the Discover Controller with IP4 address 192.168.1.3 for all resources allocated for NVMe Host name host1-rogue-nqn on the RDMA network. Port 4420 is used by default:</p> <pre># nvme discover --transport=rdma --traddr=192.168.1.3 \
--hostnqn=host1-rogue-nqn</pre> 
<p>•Issue a <i>nvme discover</i> command using the default system defined NBFT tables:</p> <pre># nvme discover --nbft</pre> 
<p>•Issue a <i>nvme discover</i> command with a user-defined path for the NBFT table:</p> <pre># nvme discover --nbft-path=/sys/firmware/acpi/tables/NBFT1</pre> 
<p>•Issue a <i>nvme discover</i> command using a /etc/nvme/discovery.conf file:</p> <pre># Machine default 'nvme discover' commands. Query the
# Discovery Controller's two ports (some resources may only
# be accessible on a single port). Note an official
# nqn (Host) name defined in the NVMe specification is being used
# in this example.
-t rdma -a 192.168.69.33 -s 4420 -q nqn.2014-08.com.example:nvme:nvm-subsystem-sn-d78432
-t rdma -a 192.168.1.4   -s 4420 -q nqn.2014-08.com.example:nvme:nvm-subsystem-sn-d78432
At the prompt type &quot;nvme discover&quot;.</pre> <h2>SEE ALSO</h2>
<p>nvme-connect(1) nvme-connect-all(1)</p> <h2>AUTHORS</h2>
<p>This was written by <b>Jay Freyensee</b>[1]</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Jay Freyensee</dd>
</dl>
<p>mailto:james.p.freyensee@intel.com</p>
