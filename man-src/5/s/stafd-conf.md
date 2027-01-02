---
title: "stafd.conf(5)"
name: "stafd-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-stafd-conf/"
description: "stafd.conf – stafd(8) configuration file"
---

<p>stafd.conf – <b>stafd</b>(8) configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/stas/stafd.conf</code></pre><h2>DESCRIPTION</h2>
<p>When <b>stafd</b>(8) starts up, it reads its configuration from stafd.conf.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>stafd.conf is a plain text file divided into sections, with configuration entries in the style <i>key</i>=<i>value</i>. Spaces immediately before or after the = are ignored. Empty lines are ignored as well as lines starting with #, which may be used for commenting.</p> <h2>OPTIONS</h2> <h3>[Global] section</h3>
<p>The following options are available in the [Global] section:</p>
<p><i>tron=</i></p>
<p>Trace ON. Takes a boolean argument. If <i>true</i>, enables full code tracing. The trace will be displayed in the system log such as systemd's journal. Defaults to <i>false</i>.</p>
<p><i>hdr-digest=</i></p>
<p>Enable Protocol Data Unit (PDU) Header Digest. Takes a boolean argument. NVMe/TCP facilitates an optional PDU Header digest. Digests are calculated using the CRC32C algorithm. If <i>true</i>, Header Digests are inserted in PDUs and checked for errors. Defaults to <i>false</i>.</p>
<p><i>data-digest=</i></p>
<p>Enable Protocol Data Unit (PDU) Data Digest. Takes a boolean argument. NVMe/TCP facilitates an optional PDU Data digest. Digests are calculated using the CRC32C algorithm. If <i>true</i>, Data Digests are inserted in PDUs and checked for errors. Defaults to <i>false</i>.</p>
<p><i>kato=</i></p>
<p>Keep Alive Timeout (KATO) in seconds. Takes an unsigned integer. This field specifies the timeout value for the Keep Alive feature in seconds. Defaults to 30 seconds for Discovery Controller connections and 120 seconds for I/O Controller connections.</p>
<p><i>ip-family=</i></p>
<p>Takes a string argument. With this you can specify whether IPv4, IPv6, or both are supported when connecting to a Controller. Connections will not be attempted to IP addresses (whether discovered or manually configured with <i>controller=</i>) disabled by this option. If an invalid value is entered, then the default (see below) will apply.</p><p>Choices are <i>ipv4</i>, <i>ipv6</i>, or <i>ipv4+ipv6</i>.</p>
<p>Defaults to <i>ipv4+ipv6</i>.</p> <p><i>queue-size=</i></p>
<p>Takes a value in the range 16...1024.</p><p>Overrides the default number of elements in the I/O queues created by the driver. This option will be ignored for discovery, but will be passed on to the subsequent connect call.</p>
<p>Note: This parameter is identical to that provided by nvme-cli.</p>
<p>Defaults to <i>128</i>.</p> <p><i>reconnect-delay=</i></p>
<p>Takes a value in the range 1 to N seconds.</p><p>Overrides the default delay before reconnect is attempted after a connect loss.</p>
<p>Note: This parameter is identical to that provided by nvme-cli.</p>
<p>Defaults to <i>10</i>. Retry to connect every 10 seconds.</p> <p><i>ctrl-loss-tmo=</i></p>
<p>Takes a value in the range -1, 0, ..., N seconds. -1 means retry forever. 0 means do not retry.</p><p>Overrides the default controller loss timeout period (in seconds).</p>
<p>Note: This parameter is identical to that provided by nvme-cli.</p>
<p>Defaults to <i>600</i> seconds (10 minutes).</p> <p><i>disable-sqflow=</i></p>
<p>Takes a boolean argument. Disables SQ flow control to omit head doorbell update for submission queues when sending nvme completions.</p><p>Note: This parameter is identical to that provided by nvme-cli.</p>
<p>Defaults to <i>false</i>.</p> <p><i>ignore-iface=</i></p>
<p>Takes a boolean argument. This option controls how connections with Discovery Controllers (DC) are made.</p><p>DCs are automatically discovered using DNS-SD/mDNS. mDNS provides the DC's IP address and the interface on which the DC was discovered.</p>
<p>There is no guarantee that there will be a route to reach that DC. However, we can use the socket option SO_BINDTODEVICE to force the connection to be made on a specific interface instead of letting the routing tables decide where to make the connection.</p>
<p>This option determines whether stafd will use SO_BINDTODEVICE to force connections on an interface or just rely on the routing tables. The default is to use SO_BINDTODEVICE, in other words, stafd does not ignore the interface by default.</p>
<p>Defaults to <i>false</i>.</p> <p><i>pleo=</i></p>
<p>Port Local Entries Only. Takes a string argument <i>enabled</i> or <i>disabled</i>. This option is sent in the LSP field (Log SPecific) of the Get Discovery Log Page (DLP) command. It is used by stafd to tell Discovery Controllers (DC) whether the response to a Get DLP command should contain all the NVM subsystems or only those reachable by the host on the interface where the Get DLP command was issued by the host.</p><p>This parameter was introduced in TP8010. When <i>pleo=</i><i>enabled</i>, then the DC shall return records for only NVM subsystem ports that are presented through the same NVM subsystem port that received the Get Log Page command. When <i>pleo=</i><i>disabled</i>, then the DC may return all the NVM subsystem ports that it holds, even those that can only be reached on NVM subsystem ports that did not receive the Get Log Page command. In other words, the host may not even be able to reach those subsystems.</p>
<p>Defaults to <i>enabled</i>.</p> <h3>[Service Discovery] section</h3>
<p>The following options are available in the [Service Discovery] section:</p>
<p><i>zeroconf=</i></p>
<p>Enable zeroconf provisioning using DNS-SD/mDNS. Takes a string argument <i>enabled</i> or <i>disabled</i>.</p><p>When <i>enabled</i>, the default, stafd makes a request with the Avahi daemon to locate Discovery Controllers using DNS-SD/mDNS.</p>
<p>Discovery Controllers that support zeroconf advertise themselves over mDNS with the service type _nvme-disc._tcp.</p>
<p>Defaults to <i>true</i>.</p> <h3>[Discovery controller connection management] section</h3>
<p>The following options are available in the [Discovery controller connection management] section:</p>
<p><i>persistent-connections=</i></p>
<p>Takes a boolean argument. Whether connections to Discovery Controllers (DC) are persistent. When true, connections initiated by stafd will persists even when stafd is stopped. When <i>false</i>, stafd will disconnect from all DCs it is connected to on exit.</p><p>Defaults to <i>false</i>.</p> <p><i>zeroconf-connections-persistence=</i></p>
<p>Takes a unit-less value in seconds, or a time span value such as &quot;72hours&quot; or &quot;5days&quot;. A value of 0 means no persistence. In other words, configuration acquired through zeroconf (mDNS service discovery) will be removed immediately when mDNS no longer reports the presence of a Discovery Controller (DC) and connectivity to that DC is lost. A value of -1 means that configuration acquired through zeroconf will persist forever.</p><p>This is used for the case where a DC that was discovered through mDNS service discovery no longer advertises itself through mDNS and can no longer be connected to. For example, the DC had some catastrophic failure (e.g. power surge) and needs to be replaced. In that case, the connection to that DC can never be restored and a replacement DC will be needed. The replacement DC will likely have a different NQN (or IP address). In that scenario, the host won't be able to determine that the old DC is not coming back. It won't know either that a newly discovered DC is really the replacement for the old one. For that reason, the host needs a way to &quot;age&quot; zeroconf-acquired configuration and remove it automatically after a certain amount of time. This is what this parameter is for.</p>
<p>Defaults to <i>72hours</i>.</p> <h3>[Controllers] section</h3>
<p>The following options are available in the [Controllers] section:</p>
<p><i>controller=</i></p>
<p>Controllers are specified with the <i>controller</i> option. This option may be specified more than once to specify more than one controller. The format is one line per Controller composed of a series of fields separated by semi-colons as follows:</p> <pre>controller=transport=[trtype];traddr=[traddr];trsvcid=[trsvcid];host-traddr=[traddr],host-iface=[iface];nqn=[nqn]
                </pre> <p><b>Fields</b> <br/>
</p> <p><i>transport=</i></p>
<p>This is a mandatory field that specifies the network fabric being used for a NVMe-over-Fabrics network. Current <i>trtype</i> values understood are:</p><p><b>Table 1. Transport type</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>trtype</b></td> <td><b>Definition</b></td> </tr> <tr> <td>rdma</td> <td>The network fabric is an rdma network (RoCE, iWARP, Infiniband, basic rdma, etc)</td> </tr> <tr> <td>fc</td> <td>The network fabric is a Fibre Channel network.</td> </tr> <tr> <td>tcp</td> <td>The network fabric is a TCP/IP network.</td> </tr> <tr> <td>loop</td> <td>Connect to a NVMe over Fabrics target on the local host</td> </tr>
</table>
 <p><i>traddr=</i> <br/>
</p>
<p>This is a mandatory field that specifies the network address of the Controller. For transports using IP addressing (e.g. rdma) this should be an IP-based address (ex. IPv4, IPv6). It could also be a resolvable host name (e.g. localhost).</p>
<p><i>trsvcid=</i></p>
<p>This is an optional field that specifies the transport service id. For transports using IP addressing (e.g. rdma, tcp) this field is the port number.</p><p>Depending on the transport type, this field will default to either 8009 or 4420 as follows.</p>
<p>UDP port 4420 and TCP port 4420 have been assigned by IANA for use by NVMe over Fabrics. NVMe/RoCEv2 controllers use UDP port 4420 by default. NVMe/iWARP controllers use TCP port 4420 by default.</p>
<p>TCP port 4420 has been assigned for use by NVMe over Fabrics and TCP port 8009 has been assigned by IANA for use by NVMe over Fabrics discovery. TCP port 8009 is the default TCP port for NVMe/TCP discovery controllers. There is no default TCP port for NVMe/TCP I/O controllers, the Transport Service Identifier (TRSVCID) field in the Discovery Log Entry indicates the TCP port to use.</p>
<p>The TCP ports that may be used for NVMe/TCP I/O controllers include TCP port 4420, and the Dynamic and/or Private TCP ports (i.e., ports in the TCP port number range from 49152 to 65535). NVMe/TCP I/O controllers should not use TCP port 8009. TCP port 4420 shall not be used for both NVMe/iWARP and NVMe/TCP at the same IP address on the same network.</p>
<p>Ref: <b>IANA Service names port numbers</b>[1]</p> <p><i>nqn=</i></p>
<p>This field specifies the Controller's NVMe Qualified Name.</p><p>This field is mandatory for I/O Controllers, but is optional for Discovery Controllers (DC). For the latter, the NQN will default to the well-known DC NQN: nqn.2014-08.org.nvmexpress.discovery if left undefined.</p> <p><i>host-traddr=</i></p>
<p>This is an optional field that specifies the network address used on the host to connect to the Controller. For TCP, this sets the source address on the socket.</p>
<p><i>host-iface=</i></p>
<p>This is an optional field that specifies the network interface used on the host to connect to the Controller (e.g. IP eth1, enp2s0, enx78e7d1ea46da). This forces the connection to be made on a specific interface instead of letting the system decide.</p>
<p><i>dhchap-secret=</i></p>
<p>NVMe In-band authentication host secret (i.e. key); needs to be in ASCII format as specified in NVMe 2.0 section 8.13.5.8 Secret representation. If this option is not specified, the default is read from /etc/stas/sys.conf (see the 'key' parameter under the [Host] section). In-band authentication is attempted when this is present.</p>
<p><i>dhchap-ctrl-secret=</i></p>
<p>This is an optional field that specifies the NVMe In-band authentication controller secret (i.e. key) for bi-directional authentication; needs to be in ASCII format as specified in NVMe 2.0 section 8.13.5.8 'Secret representation'. Bi-directional authentication will be attempted when present.</p>
<p><i>hdr-digest=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>data-digest=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>nr-io-queues=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>nr-write-queues=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>nr-poll-queues=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>queue-size=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>kato=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>reconnect-delay=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>ctrl-loss-tmo=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p><i>disable-sqflow=</i></p>
<p>See definition in [Global] section. This is an optional field used to override the value specified in the [Global] section.</p>
<p>Examples:</p> <pre>controller = transport=tcp;traddr=localhost;trsvcid=8009
controller = transport=tcp;traddr=2001:db8::370:7334;host-iface=enp0s8
controller = transport=fc;traddr=nn-0x204600a098cbcac6:pn-0x204700a098cbcac6
                    </pre>  <p><i>exclude=</i></p>
<p>Controllers that should be excluded can be specified with the <i>exclude=</i> option. Using mDNS to automatically discover and connect to controllers, can result in unintentional connections being made. This keyword allows configuring the controllers that should not be connected to.</p><p>The syntax is the same as for &quot;controller&quot;, except that only <i>transport</i>, <i>traddr</i>, <i>trsvcid</i>, <i>nqn</i>, and <i>host-iface</i> apply. Multiple <i>exclude=</i> keywords may appear in the config file to specify more than 1 excluded controller.</p>
<p>Note 1: A minimal match approach is used to eliminate unwanted controllers. That is, you do not need to specify all the parameters to identify a controller. Just specifying the <i>host-iface</i>, for example, can be used to exclude all controllers on an interface.</p>
<p>Note 2: <i>exclude=</i> takes precedence over <i>controller</i>. A controller specified by the <i>controller</i> keyword, can be eliminated by the <i>exclude=</i> keyword.</p>
<p>Examples:</p>
 <pre>exclude = transport=tcp;traddr=fe80::2c6e:dee7:857:26bb # Eliminate a specific address
exclude = host-iface=enp0s8                             # Eliminate everything on this interface
                    </pre>  <h2>SEE ALSO</h2>
<p><b>stafd</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>IANA Service names port numbers</dd>
</dl>
<p>https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=nvme</p>
