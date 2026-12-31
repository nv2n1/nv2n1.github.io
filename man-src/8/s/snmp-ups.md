---
title: "snmp-ups(8)"
name: "snmp-ups"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snmp-ups/"
description: "snmp-ups – Multi-MIB Driver for SNMP UPS equipment"
---

<p>snmp-ups – Multi-MIB Driver for SNMP UPS equipment</p> <h2>SYNOPSIS</h2>
<p>snmp-ups -h</p><p>snmp-ups -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the snmp-ups driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The snmp-ups driver automatically detects and supports a wide range of devices by loading various MIBS, such as:</p>
<p><b>ietf</b></p>
<p>UPS that is RFC 1628 (UPS MIB) compliant, e.g. MGE UPS SYSTEMS, Liebert, perhaps others (default)</p>
<p><b>mge</b></p>
<p>MGE UPS SYSTEMS and MGE Office Protection Systems devices with SNMP cards (ref 66062, 66045, 66074 and 66244)</p>
<p><b>apcc</b></p>
<p>APC AP9605, AP9606, AP9617, and AP9618 APC network management cards, as well as any others supporting the APC POWERNET MIB</p>
<p><b>netvision</b></p>
<p>Socomec Sicon UPS with Netvision Web/SNMP management card/external box</p>
<p><b>eaton_pw_nm2</b></p>
<p>Powerware devices with ConnectUPS SNMP cards, as well as UPSes with Eaton Gigabit Network Cards (Network-M2) (renamed from pw)</p>
<p><b>eaton_pxg_ups</b></p>
<p>Eaton devices with Power Xpert Gateway UPS Card (renamed from pxgx_ups)</p>
<p><b>aphel_genesisII</b></p>
<p>Eaton Powerware ePDU Monitored</p>
<p><b>aphel_revelation</b></p>
<p>Eaton Powerware ePDU Managed</p>
<p><b>raritan</b></p>
<p>Various Raritan PDUs (Dominion PX, PM, RPC)</p>
<p><b>raritan-px2</b></p>
<p>Various Raritan PDUs (Dominion PX2)</p>
<p><b>baytech</b></p>
<p>Various BayTech PDUs</p>
<p><b>cpqpower</b></p>
<p>HP/Compaq AF401A management card, perhaps others</p>
<p><b>cyberpower</b></p>
<p>Cyberpower RMCARD201. Should also support RMCARD100 (net version), RMCARD202 and RMCARD301</p>
<p><b>huawei</b></p>
<p>Huawei UPS5000-E, perhaps others</p>
<p><b>tripplite</b></p>
<p>TrippLite UPSes; at this time this is the IETF MIB mapping with just the Tripplite entry point OID to verify the device vendor, and a real hardware-specific configuration will be added in the future development.</p>
<p>For a complete and up-to-date listing, you can query the driver by passing the <b>mibs=--list</b> argument (see below).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5):</p>
<p><b>port</b>=<i>hostname[:port]</i></p>
<p>Set SNMP hostname, or IP address, and port number of the peer SNMP agent. There is no default for the hostname, but the default port is 161.</p>
<p><b>mibs</b>=<i>--list</i></p>
<p>A special option which allows to list the currently known MIB-to-NUT mappings and exit the driver binary, intended for command-line usage like this:</p> <pre>:; snmp-ups -a snmp-test -x mibs=--list</pre> <p><b>mibs</b>=<i>name</i></p>
<p>Set MIB compliance (default=<i>auto</i>, allowed entries: refer to SUPPORTED HARDWARE above).</p><p>With &quot;auto&quot;, the driver will try a select set of SNMP objects until it finds one that the device responds to.</p>
<p>Note that since NUT 2.6.2, snmp-ups has a new method that uses sysObjectID (which is a pointer to the preferred MIB of the device) to detect supported devices. This renders void the <b>requirement</b> to use the &quot;mibs&quot; option.</p> <p><b>community</b>=<i>name</i></p>
<p>Set community name (default is <i>public</i>) for SNMPv1 and SNMPv2c connections. Note that an RW capable community name is required to change UPS settings and send commands (such as for a power-down).</p>
<p><b>snmp_version</b>=<i>version</i></p>
<p>Set SNMP version (default = v1, allowed: v2c, v3)</p>
<p><b>snmp_retries</b>=<i>retries</i></p>
<p>Specifies the number of Net-SNMP retries to be used in the requests (default=5)</p>
<p><b>snmp_timeout</b>=<i>timeout</i></p>
<p>Specifies the Net-SNMP timeout in seconds between retries (default=1)</p>
<p><b>symmetrathreephase</b></p>
<p>Enable APCC three phase Symmetra quirks (use on APCC three phase Symmetras): Convert from three phase line-to-line voltage to line-to-neutral voltage (default: not enabled)</p>
<p><b>pollfreq</b>=<i>num</i></p>
<p>Set polling interval for full updates, in seconds, to reduce SNMP network traffic relative to the quick updates performed every &quot;pollinterval&quot; (the latter option is described in <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5)). The default value is 30 (in seconds).</p>
<p><b>notransferoids</b></p>
<p>Disable the monitoring of the low and high voltage transfer OIDs in the hardware. This will remove input.transfer.low and input.transfer.high from the list of variables. This should only be used on APCC Symmetra equipment which has strangeness in the three-phase power reporting.</p>
<p><b>secLevel</b>=<i>value</i></p>
<p>Set the securityLevel used for SNMPv3 messages (default=noAuthNoPriv, allowed: authNoPriv,authPriv) This parameter is mandatory if you use non-trivial authentication.</p>
<p><b>secName</b>=<i>value</i></p>
<p>Set the securityName used for authenticated SNMPv3 messages (no default)</p>
<p><b>authPassword</b>=<i>value</i></p>
<p>Set the authentication pass phrase used for authenticated SNMPv3 messages (no default)</p>
<p><b>privPassword</b>=<i>value</i></p>
<p>Set the privacy pass phrase used for encrypted SNMPv3 messages (no default)</p>
<p><b>authProtocol</b>=<i>value</i></p>
<p>Set the authentication protocol (MD5, SHA, SHA256, SHA384 or SHA512) used for authenticated SNMPv3 messages (default=MD5). Note that the exact protocol list depends on Net-SNMP library capabilities; check help of the snmp-ups binary program for the run-time supported list.</p>
<p><b>privProtocol</b>=<i>value</i></p>
<p>Set the privacy protocol (DES, AES, AES192 or AES256) used for encrypted SNMPv3 messages (default=DES). Note that the exact protocol list depends on Net-SNMP library capabilities; check help of the snmp-ups binary program for the run-time supported list.</p> <h2>REQUIREMENTS</h2>
<p>You will need to install the Net-SNMP package from http://www.net-snmp.org/ before building this driver.</p>
<p>SNMP v3 also requires OpenSSL support from http://www.openssl.org.</p> <h2>LIMITATIONS</h2> <h3>Shutdown</h3>
<p>The shutdown sequence should be tested before relying on NUT to send a shutdown command to the UPS. The problem is that the host network stack may have been torn down by the time the driver is invoked to send the shutdown command. The driver attempts to send shutdown.return, shutdown.reboot, and load.off.delay commands to the UPS in sequence, stopping after the first supported command.</p> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>INSTALLATION</h2>
<p>This driver is only built if the Net-SNMP development files are present at configuration time. You can also force it to be built by using configure --with-snmp=yes before calling make.</p> <h2>EXAMPLES</h2>
<p>The hostname of the UPS is specified with the &quot;port&quot; value in ups.conf, and may include a non-standard (161) remote peer port:</p>
 <pre>        [snmpv1]
                driver = snmp-ups
                port = snmp-ups.example.com
                community = public
                snmp_version = v1
                pollfreq = 15
                desc = &quot;Example SNMP v1 device&quot;
        [snmpv3]
                driver = snmp-ups
                port = 166.99.224.132:170
                snmp_version = v3
                secLevel = authPriv
                secName = mysecurityname
                authPassword = myauthenticationpassphrase
                privPassword = myprivatepassphrase
                desc = &quot;Example SNMP v3 device, with the highest security level&quot;</pre> <h2>AUTHORS</h2>
<p>•Arnaud Quette</p>

<p>•Dmitry Frolov</p>

<p>•Jim Klimov</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>NUT SNMP Protocols Library</h3>
<p>Available at: https://www.networkupstools.org/ups-protocols.html#_snmp</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
