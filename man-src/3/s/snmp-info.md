---
title: "SNMP::Info(3)"
name: "snmp-info"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info/"
description: "SNMP::Info – OO Interface to Network devices and MIBs through SNMP"
---

<p>SNMP::Info – OO Interface to Network devices and MIBs through SNMP</p> <h2>VERSION</h2>
<p>SNMP::Info - Version 3.975000</p> <h2>AUTHOR</h2>
<p>SNMP::Info is maintained by team of Open Source authors headed by Eric Miller, Bill Fenner, Max Baker, Jeroen van Ingen and Oliver Gorwits.</p>
<p>Please visit &lt;https://github.com/netdisco/snmp-info/&gt; for the most up-to-date list of developers.</p>
<p>SNMP::Info was originally created at UCSC for the Netdisco project &lt;http://netdisco.org&gt; by Max Baker.</p> <h2>DEVICES SUPPORTED</h2>
<p>There are now generic classes for most types of device and so the authors recommend loading SNMP::Info with AutoSpecify, and then reporting to the mail list any missing functionality (such as neighbor discovery tables).</p> <h2>SYNOPSIS</h2>
<pre><code> use SNMP::Info;
 my $info = SNMP::Info-&gt;new({
                            # Auto Discover your Device Class (Cisco, Juniper, etc ...)
                            AutoSpecify =&gt; 1,
                            Debug       =&gt; 1,
                            # The rest is passed to SNMP::Session
                            DestHost    =&gt; 'router',
                            Community   =&gt; 'public',
                            Version     =&gt; 2
                            # Parameter reference for SNMPv3
                            # Version   =&gt; 3
                            # SecLevel  =&gt; 'authPriv', # authPriv|authNoPriv|noAuthNoPriv
                            # SecName   =&gt; 'myuser',
                            # AuthProto =&gt; 'MD5',      # MD5|SHA
                            # AuthPass  =&gt; 'authp4ss',
                            # PrivProto =&gt; 'DES',      # DES|AES
                            # PrivPass  =&gt; 'pr1vp4ss',
                            # Rarer options - see https://metacpan.org/pod/SNMP for full list
                            # Timeout =&gt; 15 * 1000000, # microseconds
                            # RemotePort =&gt; 161,
                            # NonIncreasing =&gt; 1
                           });
 my $err = $info-&gt;error();
 die $err if defined $err;
 # usually a wrong DestHost or Community or Version if you have trouble here
 my $name  = $info-&gt;name();
 my $class = $info-&gt;class();
 print "SNMP::Info is using this device class : $class\n";
 # Find out the Duplex status for the ports
 my $interfaces = $info-&gt;interfaces();
 my $i_duplex   = $info-&gt;i_duplex();
 # Get CDP Neighbor info
 my $c_if       = $info-&gt;c_if();
 my $c_ip       = $info-&gt;c_ip();
 my $c_port     = $info-&gt;c_port();
 # Print out data per port
 foreach my $iid (keys %$interfaces){
    my $duplex = $i_duplex-&gt;{$iid};
    # Print out physical port name, not snmp iid
    my $port  = $interfaces-&gt;{$iid};
    print "$port: ";
    print "$duplex duplex" if defined $duplex;
    # The CDP Table has table entries different than the interface tables.
    # So we use c_if to get the map from cdp table to interface table.
    my %c_map = reverse %$c_if;
    my $c_key = $c_map{$iid};
    unless (defined $c_key) {
         print "\n\n";
         next;
     }
    my $neighbor_ip   = $c_ip-&gt;{$c_key};
    my $neighbor_port = $c_port-&gt;{$c_key};
    print " connected to $neighbor_ip / $neighbor_port\n" if defined $neighbor_ip;
    print "\n";
 }</code></pre><h2>SUPPORT</h2>
<p>Please direct all support, help, and bug requests to the snmp-info-users Mailing List at &lt;http://lists.sourceforge.net/lists/listinfo/snmp-info-users&gt;.</p> <h2>DESCRIPTION</h2>
<p>SNMP::Info gives an object oriented interface to information obtained through SNMP.</p>
<p>This module is geared towards network devices. Subclasses exist for a number of network devices and common MIBs.</p>
<p>The idea behind this module is to give a common interface to data from network devices, leaving the device-specific hacks behind the scenes in subclasses.</p>
<p>In the SYNOPSIS example we fetch the name of all the ports on the device and the duplex setting for that port with two methods -- <b>interfaces()</b> and <b>i_duplex()</b>.</p>
<p>The information may be coming from any number of MIB files and is very vendor specific. SNMP::Info provides you a common method for all supported devices.</p>
<p>Adding support for your own device is easy, and takes little SNMP knowledge.</p>
<p>The module is not limited to network devices. Any MIB or device can be given an objected oriented front-end by making a module that consists of a couple hashes. See EXTENDING SNMP::INFO.</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>1. Net-SNMP</dt> 
<dd>To use this module, you must have Net-SNMP installed on your system. More specifically you need the Perl modules that come with it. <p>DO NOT INSTALL SNMP:: or Net::SNMP from CPAN!</p> <p>The SNMP module is matched to an install of net-snmp, and must be installed from the net-snmp source tree.</p> <p>The Perl module &quot;SNMP&quot; is found inside the net-snmp distribution. Go to the <i>perl/</i> directory of the distribution to install it, or run &quot;./configure --with-perl-modules&quot; from the top directory of the net-snmp distribution.</p> <p>Net-SNMP can be found at http://net-snmp.sourceforge.net</p> <p>Version 5.3.2 or greater is recommended.</p> <p>Versions 5.0.1, 5.0301 and 5.0203 have issues with bulkwalk and are not supported.</p> <p><b>Redhat Users</b>: Some versions that come with certain versions of Redhat/Fedora don't have the Perl library installed. Uninstall the RPM and install by hand.</p> </dd> 
<dt>2. MIBS</dt> 
<dd>SNMP::Info operates on textual descriptors found in MIBs. <p>If you are using SNMP::Info separate from Netdisco, download the Netdisco MIB package at &lt;https://github.com/netdisco/netdisco-mibs/releases/latest/&gt;</p> <p>Make sure that your snmp.conf is updated to point to your MIB directory and that the MIBs are world-readable.</p> </dd>
</dl> <h2>DESIGN GOALS</h2>
<dl> 
<dt>1. Use of textual MIB leaf identifier and enumerated values</dt> 

</dl> <ul> <li>All values are retrieved via MIB Leaf node names <p>For example SNMP::Info has an entry in its %GLOBALS hash for ``sysName'' instead of 1.3.6.1.2.1.1.5.</p> </li> <li>Data returned is in the enumerated value form. <p>For Example instead of looking up 1.3.6.1.2.1.2.2.1.3 and getting back 23</p> <p>SNMP::Info will ask for &quot;RFC1213-MIB::ifType&quot; and will get back &quot;ppp&quot;.</p> </li>
</ul> 
<dl> 
<dt>2. SNMP::Info is easily extended to new devices</dt> 
<dd>You can create a new subclass for a device by providing four hashes : %GLOBALS, %MIBS, %FUNCS, and %MUNGE. <p>Or you can override any existing methods from a parent class by making a short subroutine.</p> <p>See the section EXTENDING SNMP::INFO for more details.</p> <p>When you make a new subclass for a device, please be sure to send it back to the developers (via a github pull request or the mailing list) for inclusion in the next version.</p> </dd>
</dl> <h2>SUBCLASSES</h2>
<p>These are the subclasses that implement MIBs and support devices:</p>
<p>Required MIBs not included in the install instructions above are noted here.</p> <h3>MIB Subclasses</h3>
<p>These subclasses implement method to access one or more MIBs. These are not used directly, but rather inherited from device subclasses.</p>
<p>For more info run &quot;perldoc&quot; on any of the following module names.</p>
<dl> 
<dt>SNMP::Info::AdslLine</dt> 
<dd>SNMP Interface to the ADSL-LINE-MIB for ADSL interfaces. <p>Requires the <i>ADSL-LINE-MIB</i>, down loadable from Cisco.</p> <p>See documentation in SNMP::Info::AdslLine for details.</p> </dd> 
<dt>SNMP::Info::Aggregate</dt> 
<dd>SNMP Interface to <i>IF-MIB</i> &quot;ifStackTable&quot; Aggregated Links <p>See documentation in SNMP::Info::Aggregate for details.</p> </dd> 
<dt>SNMP::Info::Airespace</dt> 
<dd><i>AIRESPACE-WIRELESS-MIB</i> and <i>AIRESPACE-SWITCHING-MIB</i>. Inherited by devices based on the Airespace wireless platform. <p>See documentation in SNMP::Info::Airespace for details.</p> </dd> 
<dt>SNMP::Info::AMAP</dt> 
<dd><i>ALCATEL-IND1-INTERSWITCH-PROTOCOL-MIB</i>. Alcatel Mapping Adjacency Protocol (AMAP) Support. <p>See documentation in SNMP::Info::AMAP for details.</p> </dd> 
<dt>SNMP::Info::Bridge</dt> 
<dd><i>BRIDGE-MIB</i> (RFC1286). <i>Q-BRIDGE-MIB</i>. Inherited by devices with Layer2 support. <p>See documentation in SNMP::Info::Bridge for details.</p> </dd> 
<dt>SNMP::Info::CDP</dt> 
<dd><i>CISCO-CDP-MIB</i>. Cisco Discovery Protocol (CDP) Support. Inherited by Cisco, Enterasys, and HP devices. <p>See documentation in SNMP::Info::CDP for details.</p> </dd> 
<dt>SNMP::Info::CiscoAgg</dt> 
<dd>SNMP Interface to Cisco Aggregated Links <p>See documentation in SNMP::Info::CiscoAgg for details.</p> </dd> 
<dt>SNMP::Info::CiscoBGP</dt> 
<dd><i>CISCO-BGP4-MIB</i>. Cisco BGPv4 support. Inherited by Cisco devices with Layer3 support. <p>See documentation in SNMP::Info::CiscoBGP for details.</p> </dd> 
<dt>SNMP::Info::CiscoConfig</dt> 
<dd><i>CISCO-CONFIG-COPY-MIB</i>, <i>CISCO-FLASH-MIB</i>, and <i>OLD-CISCO-SYS-MIB</i>. These OIDs facilitate the writing of configuration files. <p>See documentation in SNMP::Info::CiscoConfig for details.</p> </dd> 
<dt>SNMP::Info::CiscoPortSecurity</dt> 
<dd><i>CISCO-PORT-SECURITY-MIB</i> and <i>CISCO-PAE-MIB</i>. <p>See documentation in SNMP::Info::CiscoPortSecurity for details.</p> </dd> 
<dt>SNMP::Info::CiscoPower</dt> 
<dd><i>CISCO-POWER-ETHERNET-EXT-MIB</i>. <p>See documentation in SNMP::Info::CiscoPower for details.</p> </dd> 
<dt>SNMP::Info::CiscoQOS</dt> 
<dd><i>CISCO-CLASS-BASED-QOS-MIB</i>. A collection of OIDs providing information about a Cisco device's QOS config. <p>See documentation in SNMP::Info::CiscoQOS for details.</p> </dd> 
<dt>SNMP::Info::CiscoRTT</dt> 
<dd><i>CISCO-RTTMON-MIB</i>. A collection of OIDs providing information about a Cisco device's RTT values. <p>See documentation in SNMP::Info::CiscoRTT for details.</p> </dd> 
<dt>SNMP::Info::CiscoStack</dt> 
<dd><i>CISCO-STACK-MIB</i>. <p>See documentation in SNMP::Info::CiscoStack for details.</p> </dd> 
<dt>SNMP::Info::CiscoStats</dt> 
<dd><i>OLD-CISCO-CPU-MIB</i>, <i>CISCO-PROCESS-MIB</i>, and <i>CISCO-MEMORY-POOL-MIB</i>. Provides common interfaces for memory, cpu, and os statistics for Cisco devices. <p>See documentation in SNMP::Info::CiscoStats for details.</p> </dd> 
<dt>SNMP::Info::CiscoStpExtensions</dt> 
<dd><i>CISCO-STP-EXTENSIONS-MIB</i> <p>See documentation in SNMP::Info::CiscoStpExtensions for details.</p> </dd> 
<dt>SNMP::Info::CiscoVTP</dt> 
<dd><i>CISCO-VTP-MIB</i>, <i>CISCO-VLAN-MEMBERSHIP-MIB</i>, <i>CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB</i> <p>See documentation in SNMP::Info::CiscoVTP for details.</p> </dd> 
<dt>SNMP::Info::DocsisCM</dt> 
<dd>SNMP Interface for DOCSIS Cable Modems <p>See documentation in SNMP::Info::DocsisCM for details.</p> </dd> 
<dt>SNMP::Info::DocsisHE</dt> 
<dd>SNMP Interface for DOCSIS CMTS <p>See documentation in SNMP::Info::DocsisHE for details.</p> </dd> 
<dt>SNMP::Info::EDP</dt> 
<dd>Extreme Discovery Protocol. <i>EXTREME-EDP-MIB</i> <p>See documentation in SNMP::Info::EDP for details.</p> </dd> 
<dt>SNMP::Info::Entity</dt> 
<dd><i>ENTITY-MIB</i>. Used for device info in Cisco and other vendors. <p>See documentation in SNMP::Info::Entity for details.</p> </dd> 
<dt>SNMP::Info::EtherLike</dt> 
<dd><i>EtherLike-MIB</i> (RFC1398) - Some Layer3 devices implement this MIB, as well as some Aironet Layer 2 devices (non Cisco). <p>See documentation in SNMP::Info::EtherLike for details.</p> </dd> 
<dt>SNMP::Info::FDP</dt> 
<dd>Foundry (Brocade) Discovery Protocol. <i>FOUNDRY-SN-SWITCH-GROUP-MIB</i> <p>See documentation in SNMP::Info::FDP for details.</p> </dd> 
<dt>SNMP::Info::IEEE802_Bridge</dt> 
<dd>SNMP Interface to data available through the <i>IEEE8021-Q-BRIDGE-MIB</i> <p>See documentation in SNMP::Info::IEEE802_Bridge for details.</p> </dd> 
<dt>SNMP::Info::IEEE802dot11</dt> 
<dd><i>IEEE802dot11-MIB</i>. A collection of OIDs providing information about standards based 802.11 wireless devices. <p>See documentation in SNMP::Info::IEEE802dot11 for details.</p> </dd> 
<dt>SNMP::Info::IEEE802dot3ad</dt> 
<dd>SNMP Interface to IEEE Aggregated Links. <i>IEEE8023-LAG-MIB</i> <p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> </dd> 
<dt>SNMP::Info::IPv6</dt> 
<dd>SNMP Interface for obtaining configured IPv6 addresses and mapping IPv6 addresses to MAC addresses and interfaces, using information from <i>IP-MIB</i>, <i>IPV6-MIB</i> and/or <i>CISCO-IETF-IP-MIB</i>. <p>See documentation in SNMP::Info::IPv6 for details.</p> </dd> 
<dt>SNMP::Info::LLDP</dt> 
<dd><i>LLDP-MIB</i>, <i>LLDP-EXT-DOT1-MIB</i>, and <i>LLDP-EXT-DOT3-MIB</i>. Link Layer Discovery Protocol (LLDP) Support. <p>See documentation in SNMP::Info::LLDP for details.</p> </dd> 
<dt>SNMP::Info::MAU</dt> 
<dd><i>MAU-MIB</i> (RFC2668). Some Layer2 devices use this for extended Ethernet (Medium Attachment Unit) interface information. <p>See documentation in SNMP::Info::MAU for details.</p> </dd> 
<dt>SNMP::Info::MRO</dt> 
<dd>Method resolution introspection for SNMP::Info <p>See documentation in SNMP::Info::MRO for details.</p> </dd> 
<dt>SNMP::Info::NortelStack</dt> 
<dd><i>S5-AGENT-MIB</i>, <i>S5-CHASSIS-MIB</i>. <p>See documentation in SNMP::Info::NortelStack for details.</p> </dd> 
<dt>SNMP::Info::PortAccessEntity</dt> 
<dd><i>IEEE8021-PAE-MIB</i> <p>See documentation in SNMP::Info::PortAccessEntity for details.</p> </dd> 
<dt>SNMP::Info::PowerEthernet</dt> 
<dd><i>POWER-ETHERNET-MIB</i> <p>See documentation in SNMP::Info::PowerEthernet for details.</p> </dd> 
<dt>SNMP::Info::RapidCity</dt> 
<dd><i>RAPID-CITY</i>. Inherited by Avaya switches for duplex and VLAN information. <p>See documentation in SNMP::Info::RapidCity for details.</p> </dd> 
<dt>SNMP::Info::SONMP</dt> 
<dd>SynOptics Network Management Protocol (SONMP) <i>SYNOPTICS-ROOT-MIB</i>, <i>S5-ETH-MULTISEG-TOPOLOGY-MIB</i>. Inherited by Avaya/Nortel/Bay/Synoptics switches and hubs. <p>See documentation in SNMP::Info::SONMP for details.</p> </dd>
</dl> <h3>Device Subclasses</h3>
<p>These subclasses inherit from one or more classes to provide a common interface to data obtainable from network devices.</p>
<p>All the required MIB files are included in the netdisco-mib package. (See Above).</p>
<dl> 
<dt>SNMP::Info::Layer1</dt> 
<dd>Generic Layer1 Device subclass. <p>See documentation in SNMP::Info::Layer1 for details.</p> </dd>
</dl> <dl> 
<dt>SNMP::Info::Layer1::Allied</dt> 
<dd>Subclass for Allied Telesis Repeaters / Hubs. <p>Requires <i>ATI-MIB</i></p> <p>See documentation in SNMP::Info::Layer1::Allied for details.</p> </dd> 
<dt>SNMP::Info::Layer1::Asante</dt> 
<dd>Subclass for Asante 1012 Hubs. <p>Requires <i>ASANTE-HUB1012-MIB</i></p> <p>See documentation in SNMP::Info::Layer1::Asante for details.</p> </dd> 
<dt>SNMP::Info::Layer1::Bayhub</dt> 
<dd>Subclass for Nortel/Bay hubs. This includes System 5000, 100 series, 200 series, and probably more. <p>See documentation in SNMP::Info::Layer1::Bayhub for details.</p> </dd> 
<dt>SNMP::Info::Layer1::Cyclades</dt> 
<dd>Subclass for Cyclades/Avocent terminal servers. <p>See documentation in SNMP::Info::Layer1::Cyclades for details.</p> </dd> 
<dt>SNMP::Info::Layer1::S3000</dt> 
<dd>Subclass for Bay/Synoptics hubs. This includes System 3000, 281X, and probably more. <p>See documentation in SNMP::Info::Layer1::S3000 for details.</p> </dd>
</dl> 
<dl> 
<dt>SNMP::Info::Layer2</dt> 
<dd>Generic Layer2 Device subclass. <p>See documentation in SNMP::Info::Layer2 for details.</p> </dd>
</dl> <dl> 
<dt>SNMP::Info::Layer2::3Com</dt> 
<dd>Subclass for L2 3Com Switches. <p>See documentation in SNMP::Info::Layer2::3Com for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Adtran</dt> 
<dd>Subclass for Adtran devices. <p>See documentation in SNMP::Info::Layer2::Adtran for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Aerohive</dt> 
<dd>Subclass for Aerohive / Extreme access points. <p>See documentation in SNMP::Info::Layer2::Aerohive for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Airespace</dt> 
<dd>Subclass for Cisco (Airespace) wireless controllers. <p>See documentation in SNMP::Info::Layer2::Airespace for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Aironet</dt> 
<dd>Class for Cisco Aironet wireless devices that run IOS. See also SNMP::Info::Layer3::Aironet for Aironet devices that don't run IOS. <p>See documentation in SNMP::Info::Layer2::Aironet for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Allied</dt> 
<dd>Allied Telesis switches. <p>See documentation in SNMP::Info::Layer2::Allied for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Atmedia</dt> 
<dd>Subclass for atmedia encryptors. <p>See documentation in SNMP::Info::Layer2::Atmedia for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Baystack</dt> 
<dd>Subclass for Avaya/Nortel/Bay Ethernet Switch/Baystack switches. This includes 303, 304, 350, 380, 410, 420, 425, 450, 460, 470 series, 2500 series, 4000 series, 5000 series, Business Ethernet Switch (BES), Business Policy Switch (BPS), VSP 7000 series, and probably others. <p>See documentation in SNMP::Info::Layer2::Baystack for details.</p> </dd> 
<dt>SNMP::Info::Layer2::C1900</dt> 
<dd>Subclass for Cisco Catalyst 1900 and 1900c Devices running CatOS. <p>See documentation in SNMP::Info::Layer2::C1900 for details.</p> </dd> 
<dt>SNMP::Info::Layer2::C2900</dt> 
<dd>Subclass for Cisco Catalyst 2900, 2950, 3500XL, and 3548 devices running IOS. <p>See documentation in SNMP::Info::Layer2::C2900 for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Catalyst</dt> 
<dd>Subclass for Cisco Catalyst switches running CatOS. These switches usually report a model number that starts with &quot;wsc&quot;. Note that this class does not support everything that has the name Catalyst. <p>See documentation in SNMP::Info::Layer2::Catalyst for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Centillion</dt> 
<dd>Subclass for Nortel/Bay Centillion and 5000BH ATM switches. <p>See documentation in SNMP::Info::Layer2::Centillion for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Cisco</dt> 
<dd>Generic Cisco subclass for layer 2 devices that are not yet supported in more specific subclasses and the base layer 2 Cisco class for other device specific layer 2 Cisco classes. <p>See documentation in SNMP::Info::Layer2::Cisco for details.</p> </dd> 
<dt>SNMP::Info::Layer2::CiscoSB</dt> 
<dd>Subclass for Cisco's &quot;Small Business&quot; product line, acquired from Linksys. This currently comprises the Sx300/500 line of switches. <p>See documentation in SNMP::Info::Layer2::CiscoSB for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Exinda</dt> 
<dd>Subclass for Exinda / GFI Network Orchestrator traffic shapers. <p>See documentation in SNMP::Info::Layer2::Exinda for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Hirschmann</dt> 
<dd>Subclass for Hirschmann switches <p>See documentation in SNMP::Info::Layer2::Hirschmann for details.</p> </dd> 
<dt>SNMP::Info::Layer2::HP</dt> 
<dd>Subclass for more recent HP Procurve Switches. <p>Requires <i>HP-ICF-OID</i> and <i>ENTITY-MIB</i> downloaded from HP.</p> <p>See documentation in SNMP::Info::Layer2::HP for details.</p> </dd> 
<dt>SNMP::Info::Layer2::HP4000</dt> 
<dd>Subclass for older HP Procurve Switches <p>Requires <i>HP-ICF-OID</i> and <i>ENTITY-MIB</i> downloaded from HP.</p> <p>See documentation in SNMP::Info::Layer2::HP4000 for details.</p> </dd> 
<dt>SNMP::Info::Layer2::HPVC</dt> 
<dd>Subclass for HP Virtual Connect Switches <p>See documentation in SNMP::Info::Layer2::HPVC for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Kentrox</dt> 
<dd>Class for Kentrox DataSMART DSU/CSU. <p>See documentation in SNMP::Info::Layer2::Kentrox for details.</p> </dd> 
<dt>SNMP::Info::Layer2::N2270</dt> 
<dd>Subclass for Nortel 2270 wireless switches. <p>See documentation in SNMP::Info::Layer2::N2270 for details.</p> </dd> 
<dt>SNMP::Info::Layer2::NAP222x</dt> 
<dd>Subclass for Nortel 222x series wireless access points. <p>See documentation in SNMP::Info::Layer2::NAP222x for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Netgear</dt> 
<dd>Subclass for Netgear switches <p>See documentation in SNMP::Info::Layer2::Netgear for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Nexans</dt> 
<dd>Subclass for Nexans switches <p>See documentation in SNMP::Info::Layer2::Nexans for details.</p> </dd> 
<dt>SNMP::Info::Layer2::NWSS2300</dt> 
<dd>SNMP Interface to Avaya (Trapeze) Wireless Controllers <p>See documentation in SNMP::Info::Layer2::NWSS2300 for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Orinoco</dt> 
<dd>Subclass for Orinoco/Proxim wireless access points. <p>See documentation in SNMP::Info::Layer2::Orinoco for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Trapeze</dt> 
<dd>SNMP Interface to Juniper (Trapeze) Wireless Controllers <p>See documentation in SNMP::Info::Layer2::Trapeze for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Sixnet</dt> 
<dd>SNMP Interface to Sixnet industrial switches <p>See documentation in SNMP::Info::Layer2::Sixnet for details.</p> </dd> 
<dt>SNMP::Info::Layer2::Ubiquiti</dt> 
<dd>SNMP Interface to Ubiquiti Access Points and other devices <p>See documentation in SNMP::Info::Layer2::Ubiquiti for details.</p> </dd> 
<dt>SNMP::Info::Layer2::ZyXEL_DSLAM</dt> 
<dd>Zyxel DSLAMs. Need I say more? <p>See documentation in SNMP::Info::Layer2::ZyXEL_DSLAM for details.</p> </dd>
</dl> 
<dl> 
<dt>SNMP::Info::Layer3</dt> 
<dd>Generic Layer3 and Layer2+3 Device subclass. <p>See documentation in SNMP::Info::Layer3 for details.</p> </dd>
</dl> <dl> 
<dt>SNMP::Info::Layer3::Aironet</dt> 
<dd>Subclass for Cisco Aironet wireless access points (AP) not running IOS. These are usually older devices. <p>Note SNMP::Info::Layer2::Aironet</p> <p>See documentation in SNMP::Info::Layer3::Aironet for details.</p> </dd> 
<dt>SNMP::Info::Layer3::AlcatelLucent</dt> 
<dd>Alcatel-Lucent OmniSwitch Class. <p>See documentation in SNMP::Info::Layer3::AlcatelLucent for details.</p> </dd> 
<dt>SNMP::Info::Layer3::AlteonAD</dt> 
<dd>Subclass for Radware Alteon Series ADC switches and Nortel BladeCenter Layer2-3 GbE Switch Modules. <p>See documentation in SNMP::Info::Layer3::AlteonAD for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Altiga</dt> 
<dd>See documentation in SNMP::Info::Layer3::Altiga for details.</dd> 
<dt>SNMP::Info::Layer3::Meraki</dt> 
<dd>See documentation in SNMP::Info::Layer3::Meraki for details.</dd> 
<dt>SNMP::Info::Layer3::Arista</dt> 
<dd>See documentation in SNMP::Info::Layer3::Arista for details.</dd> 
<dt>SNMP::Info::Layer3::Aruba</dt> 
<dd>Subclass for Aruba wireless switches. <p>See documentation in SNMP::Info::Layer3::Aruba for details.</p> </dd> 
<dt>SNMP::Info::Layer3::ArubaCX</dt> 
<dd>SNMP Interface to L3 Devices running ArubaOS-CX <p>See documentation in SNMP::Info::Layer3::ArubaCX for details.</p> </dd> 
<dt>SNMP::Info::Layer3::BayRS</dt> 
<dd>Subclass for Avaya/Nortel/Bay Multiprotocol/BayRS routers. This includes BCN, BLN, ASN, ARN, AN, 2430, and 5430 routers. <p>See documentation in SNMP::Info::Layer3::BayRS for details.</p> </dd> 
<dt>SNMP::Info::Layer3::BlueCoatSG</dt> 
<dd>Subclass for BlueCoat SG series proxy devices. <p>See documentation in SNMP::Info::Layer3::BlueCoatSG for details.</p> </dd> 
<dt>SNMP::Info::Layer3::C1300</dt> 
<dd>See documentation in SNMP::Info::Layer3::C1300 for details.</dd> 
<dt>SNMP::Info::Layer3::C3550</dt> 
<dd>Subclass for Cisco Catalyst 3550,3540,3560 2/3 switches running IOS. <p>See documentation in SNMP::Info::Layer3::C3550 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::C4000</dt> 
<dd>This class covers Catalyst 4000s and 4500s. <p>See documentation in SNMP::Info::Layer3::C4000 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::C6500</dt> 
<dd>This class covers Catalyst 6500 series running CatOS or IOS, as well as Catalyst 2960, 2970, 3750 and 3850 series, including blade switches CBS30x0 and CBS31x0 series, all running IOS. <p>See documentation in SNMP::Info::Layer3::C6500 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Cambium</dt> 
<dd>Subclass for Cambium devices (ePMP/cnPilot). <p>See documentation in SNMP::Info::Layer3::Cambium for details.</p> </dd> 
<dt>SNMP::Info::Layer3::CheckPoint</dt> 
<dd>Subclass for CheckPoint devices. <p>See documentation in SNMP::Info::Layer3::CheckPoint for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Ciena</dt> 
<dd>Subclass for Ciena devices. <p>See documentation in SNMP::Info::Layer3::Ciena for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Cisco</dt> 
<dd>This is a simple wrapper around layer 3 for IOS devices and the base layer 3 Cisco class for other device specific layer 3 Cisco classes. <p>See documentation in SNMP::Info::Layer3::Cisco for details.</p> </dd> 
<dt>SNMP::Info::Layer3::CiscoASA</dt> 
<dd>Subclass for Cisco Adaptive Security Appliances. <p>See documentation in SNMP::Info::Layer3::CiscoASA for details.</p> </dd> 
<dt>SNMP::Info::Layer3::CiscoFWSM</dt> 
<dd>Subclass for Cisco Firewall Services Modules. <p>See documentation in SNMP::Info::Layer3::CiscoFWSM for details.</p> </dd> 
<dt>SNMP::Info::Layer3::CiscoSwitch</dt> 
<dd>Base class for L3 Cisco switches. See documentation in SNMP::Info::Layer3::CiscoSwitch for details.</dd> 
<dt>SNMP::Info::Layer3::Contivity</dt> 
<dd>Subclass for Avaya/Nortel Contivity/VPN Routers. <p>See documentation in SNMP::Info::Layer3::Contivity for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Cumulus</dt> 
<dd>Subclass for Cumulus Networks Routers. <p>See documentation in SNMP::Info::Layer3::Cumulus for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Dell</dt> 
<dd>Subclass for Dell PowerConnect switches. The IBM BladeCenter Gigabit Ethernet Switch Module and some Linksys switches also use this module based upon MIB support. <p>See documentation in SNMP::Info::Layer3::Dell for details.</p> </dd> 
<dt>SNMP::Info::Layer3::DLink</dt> 
<dd>Subclass for DLink devices. <p>See documentation in SNMP::Info::Layer3::DLink for details.</p> </dd> 
<dt>SNMP::Info::Layer3::EdgeSwitch</dt> 
<dd>Subclass for Broadcom EdgeSwitch devices. <p>See documentation in SNMP::Info::Layer3::EdgeSwitch for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Enterasys</dt> 
<dd>Subclass for Enterasys devices. <p>See documentation in SNMP::Info::Layer3::Enterasys for details.</p> </dd> 
<dt>SNMP::Info::Layer3::ERX</dt> 
<dd>Subclass for Juniper ERX switches. <p>See documentation in SNMP::Info::Layer3::ERX for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Extreme</dt> 
<dd>Subclass for Extreme Networks switches. <p>See documentation in SNMP::Info::Layer3::Extreme for details.</p> </dd> 
<dt>SNMP::Info::Layer3::ExtremeWing</dt> 
<dd>Subclass for Extreme WiNG APs. <p>See documentation in SNMP::Info::Layer3::ExtremeWing for details.</p> </dd> 
<dt>SNMP::Info::Layer3::F5</dt> 
<dd>Subclass for F5 devices. <p>See documentation in SNMP::Info::Layer3::F5 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Force10</dt> 
<dd>Subclass for Force10 devices. <p>See documentation in SNMP::Info::Layer3::Force10 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Fortinet</dt> 
<dd>Subclass for Fortinet devices. <p>See documentation in SNMP::Info::Layer3::Fortinet for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Foundry</dt> 
<dd>Subclass for Brocade (Foundry) Network devices. <p>See documentation in SNMP::Info::Layer3::Foundry for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Genua</dt> 
<dd>Subclass for Genua security devices. <p>See documentation in SNMP::Info::Layer3::Genua for details.</p> </dd> 
<dt>SNMP::Info::Layer3::H3C</dt> 
<dd>SNMP Interface to Layer 3 Devices, H3C &amp; HP A-series. <p>See documentation in SNMP::Info::Layer3::H3C for details.</p> </dd> 
<dt>SNMP::Info::Layer3::HP9300</dt> 
<dd>Subclass for HP network devices which Foundry Networks was the Original Equipment Manufacturer (OEM) such as the HP ProCurve 9300 and 6300 series. <p>See documentation in SNMP::Info::Layer3::HP9300 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Huawei</dt> 
<dd>SNMP Interface to Huawei Layer 3 switches and routers. <p>See documentation in SNMP::Info::Layer3::Huawei for details.</p> </dd> 
<dt>SNMP::Info::Layer3::IBMGbTor</dt> 
<dd>SNMP Interface to IBM Rackswitch (formerly Blade Network Technologies) network devices. Lenovo acquired these from IBM and is now selling them under the Lenovo brand. <p>See documentation in SNMP::Info::Layer3::IBMGbTor for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Juniper</dt> 
<dd>Subclass for Juniper devices. <p>See documentation in SNMP::Info::Layer3::Juniper for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Lantronix</dt> 
<dd>Subclass for Lantronix devices. <p>See documentation in SNMP::Info::Layer3::Lantronix for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Lenovo</dt> 
<dd>Subclass for Lenovo switches running CNOS. <p>See documentation in SNMP::Info::Layer3::Lenovo for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Microsoft</dt> 
<dd>Subclass for Generic Microsoft Routers running Microsoft Windows OS. <p>See documentation in SNMP::Info::Layer3::Microsoft for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Mikrotik</dt> 
<dd>Subclass for Mikrotik devices running RouterOS. <p>See documentation in SNMP::Info::Layer3::Mikrotik for details.</p> </dd> 
<dt>SNMP::Info::Layer3::N1600</dt> 
<dd>Subclass for Avaya/Nortel Ethernet Routing Switch 1600 series. <p>See documentation in SNMP::Info::Layer3::N1600 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Netonix</dt> 
<dd>Subclass for Netonix switches. <p>See documentation in SNMP::Info::Layer3::Netonix for details.</p> </dd> 
<dt>SNMP::Info::Layer3::NetSNMP</dt> 
<dd>Subclass for host systems running Net-SNMP. <p>See documentation in SNMP::Info::Layer3::NetSNMP for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Netscreen</dt> 
<dd>Subclass for Juniper NetScreen. <p>See documentation in SNMP::Info::Layer3::Netscreen for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Nexus</dt> 
<dd>Subclass for Cisco Nexus devices running NX-OS. <p>See documentation in SNMP::Info::Layer3::Nexus for details.</p> </dd> 
<dt>SNMP::Info::Layer3::OneAccess</dt> 
<dd>Subclass for OneAccess routers. <p>See documentation in SNMP::Info::Layer3::OneAccess for details.</p> </dd> 
<dt>SNMP::Info::Layer3::PacketFront</dt> 
<dd>Subclass for PacketFront DRG series CPE. <p>See documentation in SNMP::Info::Layer3::PacketFront for details.</p> </dd> 
<dt>SNMP::Info::Layer3::PaloAlto</dt> 
<dd>Subclass for Palo Alto firewalls. <p>See documentation in SNMP::Info::Layer3::PaloAlto for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Passport</dt> 
<dd>Subclass for Avaya/Nortel Ethernet Routing Switch/Passport 8000 series, Accelar, and VSP 9000 series switches. <p>See documentation in SNMP::Info::Layer3::Passport for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Pf</dt> 
<dd>Subclass for FreeBSD-Based Firewalls using Pf /Pf Sense <p>See documentation in SNMP::Info::Layer3::Pf for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Pica8</dt> 
<dd>Subclass for Pica8 devices. <p>See documentation in SNMP::Info::Layer3::Pica8 for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Redlion</dt> 
<dd>Subclass for redlion routers. <p>See documentation in SNMP::Info::Layer3::Redlion for details.</p> </dd> 
<dt>SNMP::Info::Layer3::SilverPeak</dt> 
<dd>Subclass for SilverPeak devices. <p>See documentation in SNMP::Info::Layer3::SilverPeak for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Scalance</dt> 
<dd>Subclass for Siemens Scalance devices. <p>See documentation in SNMP::Info::Layer3::Scalance for details.</p> </dd> 
<dt>SNMP::Info::Layer3::SonicWALL</dt> 
<dd>Subclass for generic SonicWALL devices. <p>See documentation in SNMP::Info::Layer3::SonicWALL for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Steelfusion</dt> 
<dd>Subclass for Riverbed Steelfusion WAN optimization appliances. <p>See documentation in SNMP::Info::Layer3::Steelfusion for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Steelhead</dt> 
<dd>Subclass for Riverbed Steelhead WAN optimization appliances. <p>See documentation in SNMP::Info::Layer3::Steelhead for details.</p> </dd> 
<dt>SNMP::Info::Layer3::SteelheadEx</dt> 
<dd>Subclass for Riverbed SteelheadEx WAN optimization appliances. <p>See documentation in SNMP::Info::Layer3::SteelheadEx for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Sun</dt> 
<dd>Subclass for Generic Sun Routers running SunOS. <p>See documentation in SNMP::Info::Layer3::Sun for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Tasman</dt> 
<dd>Subclass for Avaya Secure Routers. <p>See documentation in SNMP::Info::Layer3::Tasman for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Teltonika</dt> 
<dd>Subclass for Teltonika RUT9xx series routers. <p>See documentation in SNMP::Info::Layer3::Teltonika for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Timetra</dt> 
<dd>Alcatel-Lucent SR Class. <p>See documentation in SNMP::Info::Layer3::Timetra for details.</p> </dd> 
<dt>SNMP::Info::Layer3::VyOS</dt> 
<dd>Subclass for VyOS routers. <p>See documentation in SNMP::Info::Layer3::VyOS for details.</p> </dd> 
<dt>SNMP::Info::Layer3::VMware</dt> 
<dd>Subclass for VMware ESXi hosts. <p>See documentation in SNMP::Info::Layer3::VMware for details.</p> </dd> 
<dt>SNMP::Info::Layer3::Whiterabbit</dt> 
<dd>Subclass for whiterabbit devices. <p>See documentation in SNMP::Info::Layer3::Whiterabbit for details.</p> </dd>
</dl> 
<dl> 
<dt>SNMP::Info::Layer7</dt> 
<dd>Generic Layer7 Devices. <p>See documentation in SNMP::Info::Layer7 for details.</p> </dd>
</dl> <dl> 
<dt>SNMP::Info::Layer7::APC</dt> 
<dd>Subclass for APC UPS devices. <p>See documentation in SNMP::Info::Layer7::APC for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Arbor</dt> 
<dd>Subclass for Arbor appliances. <p>See documentation in SNMP::Info::Layer7::Arbor for details.</p> </dd> 
<dt>SNMP::Info::Layer7::CiscoIPS</dt> 
<dd>Subclass for Cisco IPS devices. <p>See documentation in SNMP::Info::Layer7::CiscoIPS for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Gigamon</dt> 
<dd>Subclass for Gigamon devices. <p>See documentation in SNMP::Info::Layer7::Gigamon for details.</p> </dd> 
<dt>SNMP::Info::Layer7::HWGroup</dt> 
<dd>Subclass for HW Group devices. <p>See documentation in SNMP::Info::Layer7::HWGroup for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Liebert</dt> 
<dd>Subclass for Liebert devices. <p>See documentation in SNMP::Info::Layer7::Liebert for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Neoteris</dt> 
<dd>Subclass for Pulse Secure / Juniper SSL VPN appliances. <p>See documentation in SNMP::Info::Layer7::Neoteris for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Netscaler</dt> 
<dd>Subclass for Citrix Netscaler appliances. <p>See documentation in SNMP::Info::Layer7::Netscaler for details.</p> </dd> 
<dt>SNMP::Info::Layer7::Stormshield</dt> 
<dd>Subclass for Stormshield Network Security appliances. <p>See documentation in SNMP::Info::Layer7::Stormshield for details.</p> </dd>
</dl>  <h2>Thanks</h2>
<p>Thanks for testing and coding help (in no particular order) to : Alexander Barthel, Andy Ford, Alexander Hartmaier, Andrew Herrick, Alex Kramarov, Bernhard Augenstein, Bradley Baetz, Brian Chow, Brian Wilson, Carlos Vicente, Dana Watanabe, David Pinkoski, David Sieborger, Douglas McKeown, Greg King, Ivan Auger, Jean-Philippe Luiggi, Jeroen van Ingen, Justin Hunter, Kent Hamilton, Matthew Tuttle, Michael Robbert, Mike Hunter, Nicolai Petri, Ralf Gross, Robert Kerr, Nick Nauwelaerts and people listed on the Netdisco README!</p> <h2>USAGE</h2> <h3>Constructor</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new object and connects via SNMP::Session. <p>Always returns an SNMP::Info instance, and you should always check for <b>error()</b> as in SYNOPSIS above to be sure of success.</p> <p>Will take a bare list of key/value options but we recommend a HASH ref as in the example below and SYNOPSIS, to catch syntax errors.</p>  <pre> my $info = SNMP::Info-&gt;({ 'Debug'             =&gt; 1,
                           'AutoSpecify'       =&gt; 1,
                           'BigInt'            =&gt; 1,
                           'BulkWalk'          =&gt; 1,
                           'BulkRepeaters'     =&gt; 20,
                           'LoopDetect'        =&gt; 1,
                           'IgnoreNetSNMPConf' =&gt; 1,
                           'DestHost'          =&gt; 'myrouter',
                           'Community'         =&gt; 'public',
                           'Version'           =&gt; 2,
                           'MibDirs'           =&gt; ['dir1','dir2','dir3'],
                        });
    </pre> <p>SNMP::Info Specific Arguments :</p> </dd>
</dl> <dl> 
<dt>AutoSpecify</dt> 
<dd>Returns an object of a more specific device class <p>(default 0, which means &quot;off&quot;)</p> </dd> 
<dt>BigInt</dt> 
<dd>Return Math::BigInt objects for 64 bit counters. Sets on a global scope, not object. <p>(default 0, which means &quot;off&quot;)</p> </dd> 
<dt>BulkWalk</dt> 
<dd>Set to 0 to turn off BULKWALK commands for SNMPv2 connections. <p>Note that BULKWALK is turned off for Net-SNMP versions 5.1.x because of a bug.</p> <p>(default 1, which means &quot;on&quot;)</p> </dd> 
<dt>BulkRepeaters</dt> 
<dd>Set number of MaxRepeaters for BULKWALK operation. See &quot;perldoc SNMP&quot; -&gt; <b>bulkwalk()</b> for more info. <p>(default 20)</p> </dd> 
<dt>LoopDetect</dt> 
<dd>Detects looping during getnext table column walks by comparing IIDs for each instance. A loop is detected if the same IID is seen more than once and the walk is aborted. Note: This will not detect loops during a bulkwalk operation, Net-SNMP's internal bulkwalk function must detect the loop. <p>Set to 0 to turn off loop detection.</p> <p>(default 1, which means &quot;on&quot;)</p> </dd> 
<dt>IgnoreNetSNMPConf</dt> 
<dd>Net-SNMP version 5.0 and higher read configuration files, snmp.conf or snmp.local.conf, from /etc/snmp, /usr/share/snmp, /usr/lib(64)/snmp, or $HOME/.snmp and uses those settings to automatically parse MIB files, etc. <p>Set to 1 &quot;on&quot; to ignore Net-SNMP configuration files by overriding the &quot;SNMPCONFPATH&quot; environmental variable during object initialization. Note: MibDirs must be defined or Net-SNMP will not be able to load MIBs and initialize the object.</p> <p>(default 0, which means &quot;off&quot;)</p> </dd> 
<dt>Debug</dt> 
<dd>Prints Lots of debugging messages. Pass 2 to print even more debugging messages. <p>(default 0, which means &quot;off&quot;)</p> </dd> 
<dt>DebugSNMP</dt> 
<dd>Set $SNMP::debugging level for Net-SNMP. <p>See <i>SNMP</i> for more details.</p> </dd> 
<dt>MibDirs</dt> 
<dd>Array ref to list of directories in which to look for MIBs. Note this will be in addition to the ones setup in snmp.conf at the system level. <p>(default use net-snmp settings only)</p> </dd> 
<dt>RetryNoSuch</dt> 
<dd>When using SNMP Version 1, try reading values even if they come back as &quot;no such variable in this MIB&quot;. Set to false if so desired. This feature lets you read SNMPv2 data from an SNMP version 1 connection, and should probably be left on. <p>(default 1, which means &quot;on&quot;)</p> </dd> 
<dt>Session</dt> 
<dd>SNMP::Session object to use instead of connecting on own. <p>(default creates session automatically)</p> </dd> 
<dt>Offline</dt> 
<dd>Causes SNMP::Info to avoid network activity and return data only from its cache. If you ask for something not in the cache, an error is thrown. See also the cache() and offline() methods. <p>(default 0, which means &quot;online&quot;)</p> </dd> 
<dt>Cache</dt> 
<dd>Pass in a HashRef to prime the cache of retrieved data. Useful for creating an instance in &quot;Offline&quot; mode from a previously dumped cache. See also the cache() method to retrieve a cache after running actual queries.</dd> 
<dt>OTHER</dt> 
<dd>All other arguments are passed to SNMP::Session. <p>See SNMP::Session for a list of other possible arguments.</p> </dd>
</dl> <p>A Note about the wrong Community string or wrong SNMP Version:</p>
<p>If a connection is using the wrong community string or the wrong SNMP version, the creation of the object will not fail. The device still answers the call on the SNMP port, but will not return information. Check the <b>error()</b> method after you create the device object to see if there was a problem in connecting.</p>
<p>A note about SNMP Versions :</p>
<p>Some older devices don't support SNMP version 2, and will not return anything when a connection under Version 2 is attempted.</p>
<p>Some newer devices will support Version 1, but will not return all the data they might have if you had connected under Version 1.</p>
<p>When trying to get info from a new device, you may have to try version 2 and then fallback to version 1.</p> <dl> 
<dt><b>update()</b></dt> 
<dd>Replace the existing session with a new one with updated values, without re-identifying the device. The only supported changes are to Community or Context. <p>Clears the object cache.</p> <p>This is useful, e.g., when a device supports multiple contexts (via changes to the Community string, or via the SNMPv3 Context parameter), but a context that you want to access does not support the objects (e.g., &quot;sysObjectID&quot;, &quot;sysDescr&quot;) that we use to identify the device.</p> </dd>
</dl> <h3>Data is Cached</h3>
<p>Methods and subroutines requesting data from a device will only load the data once, and then return cached versions of that data.</p>
<p>Run $info-&gt;<b>load_METHOD()</b> where method is something like 'i_name' to reload data from a method.</p>
<p>Run $info-&gt;<b>clear_cache()</b> to clear the cache to allow reload of both globals and table methods.</p>
<p>The cache can be retrieved or set using the $info-&gt;<b>cache()</b> method. This works together with the &quot;Offline&quot; option.</p> <h3>Object Scalar Methods</h3>
<p>These are for package related data, not directly supplied from SNMP.</p>
<dl> 
<dt>$info-&gt;<b>clear_cache()</b></dt> 
<dd>Clears the cached data. This includes GLOBALS data and TABLE METHOD data.</dd> 
<dt>$info-&gt;<b>debug</b>(1)</dt> 
<dd>Returns current debug status, and optionally toggles debugging info for this object.</dd> 
<dt>$info-&gt;offline([1|0])</dt> 
<dd>Returns if offline mode is currently turned on for this object. <p>Optionally sets the Offline parameter.</p> </dd> 
<dt>$info-&gt;cache([new_cache])</dt> 
<dd>Returns a HashRef of all cached data in this object. There will be a &quot;store&quot; key for table data and then one key for each leaf. <p>Optionally sets the cache parameters if passed a HashRef.</p> </dd> 
<dt>$info-&gt;bulkwalk([1|0])</dt> 
<dd>Returns if bulkwalk is currently turned on for this object. <p>Optionally sets the bulkwalk parameter.</p> </dd> 
<dt>$info-&gt;loopdetect([1|0])</dt> 
<dd>Returns if loopdetect is currently turned on for this object. <p>Optionally sets the loopdetect parameter.</p> </dd> 
<dt>$info-&gt;<b>device_type()</b></dt> 
<dd>Returns the Subclass name for this device. &quot;SNMP::Info&quot; is returned if no more specific class is available. <p>First the device is checked for Layer 3 support and a specific subclass, then Layer 2 support and subclasses are checked.</p> <p>This means that Layer 2 / 3 switches and routers will fall under the SNMP::Info::Layer3 subclasses.</p> <p>If the device still can be connected to via SNMP::Info, then SNMP::Info is returned.</p> </dd> 
<dt>$info-&gt;error(no_clear)</dt> 
<dd>Returns Error message if there is an error, or undef if there is not. <p>Reading the error will clear the error unless you set the no_clear flag.</p> </dd> 
<dt>$info-&gt;<b>has_layer</b>(3)</dt> 
<dd>Returns non-zero if the device has the supplied layer in the OSI Model <p>Returns if the device doesn't support the <b>layers()</b> call.</p> </dd> 
<dt>$info-&gt;<b>snmp_comm()</b></dt> 
<dd>Returns SNMP Community string used in connection.</dd> 
<dt>$info-&gt;<b>snmp_ver()</b></dt> 
<dd>Returns SNMP Version used for this connection</dd> 
<dt>$info-&gt;<b>specify()</b></dt> 
<dd>Returns an object of a more-specific subclass.  <pre> my $info = new SNMP::Info(...);
 # Returns more specific object type
 my $specific = $info-&gt;specify();
    </pre> <p>Usually this method is called internally from new(AutoSpecify =&gt; 1)</p> <p>See <b>device_type()</b> entry for how a subclass is chosen.</p> </dd> 
<dt>$info-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 0. Is an overridable method used for vlan indexing for snmp calls on certain Cisco devices. <p>See &lt;ftp://ftp.cisco.com/pub/mibs/supportlists/wsc5000/wsc5000-communityIndexing.html&gt;</p> </dd>
</dl> <h3>GLOBALS (Scalar Methods)</h3>
<p>These are methods to return scalar data from RFC1213.</p>
<p>Some subset of these is probably available for any network device that speaks SNMP.</p>
<dl> 
<dt>$info-&gt;<b>uptime()</b></dt> 
<dd>Uptime in hundredths of seconds since device became available. <p>(&quot;sysUpTime&quot;)</p> </dd> 
<dt>$info-&gt;<b>contact()</b></dt> 
<dd>(&quot;sysContact&quot;)</dd> 
<dt>$info-&gt;<b>name()</b></dt> 
<dd>(&quot;sysName&quot;)</dd> 
<dt>$info-&gt;<b>location()</b></dt> 
<dd>(&quot;sysLocation&quot;)</dd> 
<dt>$info-&gt;<b>layers()</b></dt> 
<dd>This returns a binary encoded string where each digit represents a layer of the OSI model served by the device.  <pre>    eg: 01000010  means layers 2 (physical) and 7 (Application)
                  are served.
    </pre> <p>Note: This string is 8 digits long.</p> <p>See $info-&gt;<b>has_layer()</b></p> <p>(&quot;sysServices&quot;)</p> </dd> 
<dt>$info-&gt;<b>ports()</b></dt> 
<dd>Number of interfaces available on this device. <p>Not too useful as the number of SNMP interfaces usually does not correspond with the number of physical ports</p> <p>(&quot;ifNumber&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipforwarding()</b></dt> 
<dd>The indication of whether the entity is acting as an IP gateway <p>Returns either forwarding or not-forwarding</p> <p>(&quot;ipForwarding&quot;)</p> </dd>
</dl> <h3>Table Methods</h3>
<p>Each of these methods returns a hash_reference to a hash keyed on the interface index in SNMP.</p>
<p>Example : $info-&gt;<b>interfaces()</b> might return</p>

<pre>    { '1.12' =&gt; 'FastEthernet/0',
      '2.15' =&gt; 'FastEthernet/1',
      '9.99' =&gt; 'FastEthernet/2'
    }
</pre>
<p>The key is what you would see if you were to do an snmpwalk, and in some cases changes between reboots of the network device.</p> <h3>Partial Table Fetches</h3>
<p>If you want to get only a part of an SNMP table or a single instance from the table and you know the IID for the part of the table that you want, you can specify it in the call:</p>

<pre>    $local_routes = $info-&gt;ipr_route('192.168.0');
</pre>
<p>This will only fetch entries in the table that start with 192.168.0, which in this case are routes on the local network.</p>
<p>Remember that you must supply the partial IID (a numeric OID).</p>
<p>Partial table results are not cached.</p> <h3>Interface Information</h3>
<dl> 
<dt>$info-&gt;<b>interfaces()</b></dt> 
<dd>This methods is overridden in each subclass to provide a mapping between the Interface Table Index (iid) and the physical port name.</dd> 
<dt>$info-&gt;<b>if_ignore()</b></dt> 
<dd>Returns a reference to a hash where key values that exist are interfaces to ignore. <p>Ignored interfaces are ones that are usually not physical ports or Virtual Lans (VLANs) such as the Loopback interface, or the CPU interface.</p> </dd> 
<dt>$info-&gt;<b>bulkwalk_no()</b></dt> 
<dd>Returns 0. Is an overridable method used for turn off bulkwalk for the device class.</dd> 
<dt>$info-&gt;<b>i_index()</b></dt> 
<dd>Default SNMP IID to Interface index. <p>(&quot;ifIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_description()</b></dt> 
<dd>Description of the interface. Usually a little longer single word name that is both human and machine friendly. Not always. <p>(&quot;ifDescr&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_type()</b></dt> 
<dd>Interface type, such as Vlan, Ethernet, Serial <p>(&quot;ifType&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_mtu()</b></dt> 
<dd>INTEGER. Interface MTU value. <p>(&quot;ifMtu&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_speed()</b></dt> 
<dd>Speed of the link, human format. See <b>munge_speed()</b> later in document for details. <p>(&quot;ifSpeed&quot;, &quot;ifHighSpeed&quot; if necessary)</p> </dd> 
<dt>$info-&gt;<b>i_speed_raw()</b></dt> 
<dd>Speed of the link in bits per second without munging. If i_speed_high is available it will be used and multiplied by 1_000_000. <p>(&quot;ifSpeed&quot;, &quot;ifHighSpeed&quot; if necessary)</p> </dd> 
<dt>$info-&gt;<b>i_speed_high()</b></dt> 
<dd>Speed of a high-speed link, human format. See <b>munge_highspeed()</b> later in document for details. You should not need to call this directly, as <b>i_speed()</b> will call it if it needs to. <p>(&quot;ifHighSpeed&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_mac()</b></dt> 
<dd>MAC address of the interface. Note this is just the MAC of the port, not anything connected to it. <p>(&quot;ifPhysAddress&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_up()</b></dt> 
<dd>Link Status of the interface. Typical values are 'up' and 'down'. <p>(&quot;ifOperStatus&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_up_admin()</b></dt> 
<dd>Administrative status of the port. Typical values are 'enabled' and 'disabled'. <p>(&quot;ifAdminStatus&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_lastchange()</b></dt> 
<dd>The value of &quot;sysUpTime&quot; when this port last changed states (up,down). <p>(&quot;ifLastChange&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_name()</b></dt> 
<dd>Interface Name field. Supported by a smaller subset of devices, this fields is often human set. <p>(&quot;ifName&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_alias()</b></dt> 
<dd>Interface Name field. For certain devices this is a more human friendly form of <b>i_description()</b>. For others it is a human set field like <b>i_name()</b>. <p>(&quot;ifAlias&quot;)</p> </dd>
</dl> <h3>Interface Statistics</h3>
<dl> 
<dt>$info-&gt;<b>i_octet_in()</b>, $info-&gt;<b>i_octet_out()</b>, $info-&gt;<b>i_octet_in64()</b>, $info-&gt;<b>i_octet_out64()</b></dt> 
<dd>Bandwidth. <p>Number of octets sent/received on the interface including framing characters.</p> <p>64 bit version may not exist on all devices.</p> <p>NOTE: To manipulate 64 bit counters you need to use Math::BigInt, since the values are too large for a normal Perl scalar. Set the global $SNMP::Info::BIGINT to 1 , or pass the BigInt value to <b>new()</b> if you want SNMP::Info to do it for you.</p> <p>(&quot;ifInOctets&quot;) (&quot;ifOutOctets&quot;) (&quot;ifHCInOctets&quot;) (&quot;ifHCOutOctets&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_errors_in()</b>, $info-&gt;<b>i_errors_out()</b></dt> 
<dd>Number of packets that contained an error preventing delivery. See &quot;IF-MIB&quot; for more info. <p>(&quot;ifInErrors&quot;) (&quot;ifOutErrors&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_pkts_ucast_in()</b>, $info-&gt;<b>i_pkts_ucast_out()</b>, $info-&gt;<b>i_pkts_ucast_in64()</b>, $info-&gt;<b>i_pkts_ucast_out64()</b></dt> 
<dd>Number of packets not sent to a multicast or broadcast address. <p>64 bit version may not exist on all devices.</p> <p>(&quot;ifInUcastPkts&quot;) (&quot;ifOutUcastPkts&quot;) (&quot;ifHCInUcastPkts&quot;) (&quot;ifHCOutUcastPkts&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_pkts_nucast_in()</b>, $info-&gt;<b>i_pkts_nucast_out()</b>,</dt> 
<dd>Number of packets sent to a multicast or broadcast address. <p>These methods are deprecated by <b>i_pkts_multi_in()</b> and <b>i_pkts_bcast_in()</b> according to &quot;IF-MIB&quot;. Actual device usage may vary.</p> <p>(&quot;ifInNUcastPkts&quot;) (&quot;ifOutNUcastPkts&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_pkts_multi_in()</b> $info-&gt;<b>i_pkts_multi_out()</b>, $info-&gt;<b>i_pkts_multi_in64()</b>, $info-&gt;<b>i_pkts_multi_out64()</b></dt> 
<dd>Number of packets sent to a multicast address. <p>64 bit version may not exist on all devices.</p> <p>(&quot;ifInMulticastPkts&quot;) (&quot;ifOutMulticastPkts&quot;) (&quot;ifHCInMulticastPkts&quot;) (&quot;ifHCOutMulticastPkts&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_pkts_bcast_in()</b> $info-&gt;<b>i_pkts_bcast_out()</b>, $info-&gt;<b>i_pkts_bcast_in64()</b> $info-&gt;<b>i_pkts_bcast_out64()</b></dt> 
<dd>Number of packets sent to a broadcast address on an interface. <p>64 bit version may not exist on all devices.</p> <p>(&quot;ifInBroadcastPkts&quot;) (&quot;ifOutBroadcastPkts&quot;) (&quot;ifHCInBroadcastPkts&quot;) (&quot;ifHCOutBroadcastPkts&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_discards_in()</b> $info-&gt;<b>i_discards_out()</b></dt> 
<dd>&quot;The number of inbound packets which were chosen to be discarded even though no errors had been detected to prevent their being deliverable to a higher-layer protocol. One possible reason for discarding such a packet could be to free up buffer space.&quot; (&quot;IF-MIB&quot;) <p>(&quot;ifInDiscards&quot;) (&quot;ifOutDiscards&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_bad_proto_in()</b></dt> 
<dd>&quot;For packet-oriented interfaces, the number of packets received via the interface which were discarded because of an unknown or unsupported protocol. For character-oriented or fixed-length interfaces that support protocol multiplexing the number of transmission units received via the interface which were discarded because of an unknown or unsupported protocol. For any interface that does not support protocol multiplexing, this counter will always be 0.&quot; <p>(&quot;ifInUnknownProtos&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_qlen_out()</b></dt> 
<dd>&quot;The length of the output packet queue (in packets).&quot; <p>(&quot;ifOutQLen&quot;)</p> </dd> 
<dt>$info-&gt;<b>i_specific()</b></dt> 
<dd>See &quot;IF-MIB&quot; for full description <p>(&quot;ifSpecific&quot;)</p> </dd>
</dl> <h3>IPv4 Address Table</h3>
<p>Each entry in this table is an IPv4 address in use on this device. Usually this is implemented in Layer3 Devices. These methods try the deprecated IPv4 address table &quot;IP-MIB::ipAddrTable&quot; first due to its prevalence and will try the current &quot;IP-MIB::ipAddressTable&quot; if it doesn't return any results. &quot;IP-MIB::ipAddressTable&quot; results are filtered to only return IPv4 unicast addresses and modified to match the return format of the older table for backwards compatibility.</p>
<p>See documentation in SNMP::Info::IPv6 for IPv6 Address Table.</p>
<dl> 
<dt>$info-&gt;<b>ip_index()</b></dt> 
<dd>Maps the IPv4 addresses to the interface index <p>(&quot;ipAdEntIfIndex&quot;) or filtered and index modified (&quot;ipAddressIfIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>ip_table()</b></dt> 
<dd>Maps the Table to the IPv4 address <p>(&quot;ipAdEntAddr&quot;) or address extracted from (&quot;ipAddressIfIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>ip_netmask()</b></dt> 
<dd>Gives netmask setting for IPv4 table entry. <p>(&quot;ipAdEntNetMask&quot;) or netmask calculated from (&quot;ipAddressPrefix&quot;)</p> </dd> 
<dt>$info-&gt;<b>ip_broadcast()</b></dt> 
<dd>Gives the value of the least-significant bit in the IPv4 broadcast address either 1 or 0. <p>(&quot;ipAdEntBcastAddr&quot;), there is no equivalent from the &quot;IP-MIB::ipAddressTable&quot;</p> </dd>
</dl> <h3>IP Routing Table</h3>
<dl> 
<dt>$info-&gt;<b>ipr_route()</b></dt> 
<dd>The route in question. A value of 0.0.0.0 is the default gateway route. <p>(&quot;ipRouteDest&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_if()</b></dt> 
<dd>The interface (IID) that the route is on. Use <b>interfaces()</b> to map. <p>(&quot;ipRouteIfIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_1()</b></dt> 
<dd>Primary routing metric for this route. <p>(&quot;ipRouteMetric1&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_2()</b></dt> 
<dd>If metrics are not used, they should be set to -1 <p>(&quot;ipRouteMetric2&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_3()</b></dt> 
<dd>(&quot;ipRouteMetric3&quot;)</dd> 
<dt>$info-&gt;<b>ipr_4()</b></dt> 
<dd>(&quot;ipRouteMetric4&quot;)</dd> 
<dt>$info-&gt;<b>ipr_5()</b></dt> 
<dd>(&quot;ipRouteMetric5&quot;)</dd> 
<dt>$info-&gt;<b>ipr_dest()</b></dt> 
<dd>From RFC1213:  <pre>  &quot;The IP address of the next hop of this route.
  (In the case of a route bound to an interface
  which is realized via a broadcast media, the value
  of this field is the agent's IP address on that
  interface.)&quot;
    </pre> <p>(&quot;ipRouteNextHop&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_type()</b></dt> 
<dd>From RFC1213:  <pre>    other(1),        -- none of the following
    invalid(2),      -- an invalidated route
                     -- route to directly
    direct(3),       -- connected (sub-)network
                     -- route to a non-local
    indirect(4)      -- host/network/sub-network
      &quot;The type of route.  Note that the values
      direct(3) and indirect(4) refer to the notion of
      direct and indirect routing in the IP
      architecture.
      Setting this object to the value invalid(2) has
      the effect of invalidating the corresponding entry
      in the ipRouteTable object.  That is, it
      effectively disassociates the destination
      identified with said entry from the route
      identified with said entry.  It is an
      implementation-specific matter as to whether the
      agent removes an invalidated entry from the table.
      Accordingly, management stations must be prepared
      to receive tabular information from agents that
      corresponds to entries not currently in use.
      Proper interpretation of such entries requires
      examination of the relevant ipRouteType object.&quot;
    </pre> <p>(&quot;ipRouteType&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_proto()</b></dt> 
<dd>From RFC1213:  <pre>    other(1),       -- none of the following
                    -- non-protocol information,
                    -- e.g., manually configured
    local(2),       -- entries
                    -- set via a network
    netmgmt(3),     -- management protocol
                    -- obtained via ICMP,
    icmp(4),        -- e.g., Redirect
                    -- the remaining values are
                    -- all gateway routing
                    -- protocols
    egp(5),
    ggp(6),
    hello(7),
    rip(8),
    is-is(9),
    es-is(10),
    ciscoIgrp(11),
    bbnSpfIgp(12),
    ospf(13),
    bgp(14)
    </pre> <p>(&quot;ipRouteProto&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_age()</b></dt> 
<dd>Seconds since route was last updated or validated. <p>(&quot;ipRouteAge&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_mask()</b></dt> 
<dd>Subnet Mask of route. 0.0.0.0 for default gateway. <p>(&quot;ipRouteMask&quot;)</p> </dd> 
<dt>$info-&gt;<b>ipr_info()</b></dt> 
<dd>Reference to MIB definition specific to routing protocol. <p>(&quot;ipRouteInfo&quot;)</p> </dd>
</dl> <h3>Topology Information</h3>
<p>Based upon the manufacturer and software version devices may support some combination of Layer 2 topology protocol information. SNMP::Info supports querying Link Layer Discovery Protocol (LLDP), Cisco Discovery Protocol (CDP), SynOptics/Bay/Nortel/Avaya Network Management Protocol (SONMP), Foundry/Brocade Discovery Protocol (FDP), Extreme Discovery Protocol (EDP), and Alcatel Mapping Adjacency Protocol (AMAP).</p>
<p>For protocol specific information and implementation:</p>
<dl> 
<dt>AMAP: See SNMP::Info::AMAP for details.</dt> 
 
<dt>CDP: See SNMP::Info::CDP for details.</dt> 
 
<dt>EDP: See SNMP::Info::EDP for details.</dt> 
 
<dt>FDP: See SNMP::Info::FDP for details.</dt> 
 
<dt>LLDP: See SNMP::Info::LLDP for details.</dt> 
 
<dt>SONMP: See SNMP::Info::SONMP for details.</dt> 

</dl>
<p><i>Topology Capabilities</i></p>
<dl> 
<dt>$info-&gt;<b>has_topo()</b></dt> 
<dd>Reports Layer 2 topology protocols which are supported and running on a device. <p>Returns either a reference to an array of protocols, possible values being: &quot;lldp&quot;, &quot;cdp&quot;, &quot;sonmp&quot;, &quot;fdp&quot;, &quot;edp&quot;, &quot;amap&quot; or &quot;undef&quot; if no protocols are supported or running.</p> </dd>
</dl>
<p><i>Common Topology Table Information</i></p>
<p>The common topology table methods below will query the device for information from the specified topology protocols and return a single hash combining all information. As a result, there may be identical topology information returned from the two protocols causing duplicate entries. It is the calling program's responsibility to identify any duplicate entries and remove duplicates if necessary. If it is necessary to understand which protocol provided the information, utilize the protocol specific methods directly rather than the generic methods.</p>
<p>The methods support partial table fetches by providing a partial as the first argument.</p>
<p>If a reference to an array is provided as the second argument, those protocols will be queried for information. The supported array values are: &quot;lldp&quot;, &quot;cdp&quot;, &quot;sonmp&quot;, &quot;fdp&quot;, &quot;edp&quot;, &quot;amap&quot;.</p>
<p>If nothing is passed in as the second argument, the methods will call <b>has_topo()</b> to determine supported and running topology protocols on the device.</p>
<dl> 
<dt>$info-&gt;c_ip(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash. Key: iid, Value: remote IPv4 address <p>If multiple entries exist with the same local port, <b>c_if()</b>, with the same IPv4 address, <b>c_ip()</b>, it may be a duplicate entry.</p> <p>If multiple entries exist with the same local port, <b>c_if()</b>, with different IPv4 addresses, <b>c_ip()</b>, there is either a device in between two or more devices utilizing a different topology protocol or multiple devices which are not directly connected.</p> <p>Use the protocol specific methods to dig deeper.</p> </dd> 
<dt>$info-&gt;c_if(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash. Key: iid, Value: local device port (interfaces)</dd> 
<dt>$info-&gt;c_port(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash. Key: iid, Value: remote port (interfaces)</dd> 
<dt>$info-&gt;c_id(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash. Key: iid, Value: string value used to identify the chassis component associated with the remote system. <p>Note: SONMP does not return this information.</p> </dd> 
<dt>$info-&gt;c_platform(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash. Key: iid, Value: Remote Device Type <p>Note: EDP does not provide this information. LLDP uses (&quot;lldpRemSysDesc&quot;) or &quot;lldp_rem_sysname&quot; as the closest match.</p> </dd> 
<dt>$info-&gt;c_cap(partial, topology_protocol_arrayref)</dt> 
<dd>Returns reference to hash of arrays. Key: iid, Value: Array of capabilities supported by the device. See the specific protocol class for string values which could be elements within the array. <p>Note: Only CDP and LLDP support this method.</p> </dd>
</dl> <h2>SETTING DATA VIA SNMP</h2>
<p>This section explains how to use SNMP::Info to do SNMP Set operations.</p>
<dl> 
<dt>$info-&gt;set_METHOD($value)</dt> 
<dd>Sets the global METHOD to value. Assumes that iid is .0 <p>Returns if failed, or the return value from <b>SNMP::Session::set()</b> (snmp_errno)</p>  <pre> $info-&gt;set_location(&quot;Here!&quot;);
    </pre> </dd> 
<dt>$info-&gt;set_METHOD($value,$iid)</dt> 
<dd>Table Methods. Set iid of method to value. <p>Returns if failed, or the return value from <b>SNMP::Session::set()</b> (snmp_errno)</p>  <pre> # Disable a port administratively
 my %if_map = reverse %{$info-&gt;interfaces()}
 $info-&gt;set_i_up_admin('down', $if_map{'FastEthernet0/0'})
    or die &quot;Couldn't disable the port. &quot;,$info-&gt;error(1);
    </pre> </dd>
</dl>
<p>NOTE: You must be connected to your device with a &quot;ReadWrite&quot; community string in order for set operations to work.</p>
<p>NOTE: This will only set data listed in %FUNCS and %GLOBALS. For data acquired from overridden methods (subroutines) specific <b>set_METHOD()</b> subroutines will need to be added if they haven't been already.</p> <h2>Quiet Mode</h2>
<p>SNMP::Info will not chirp anything to STDOUT unless there is a serious error (in which case it will probably die).</p>
<p>To get lots of debug info, set the Debug flag when calling <b>new()</b> or call $info-&gt;<b>debug</b>(1);</p>
<p>When calling a method check the return value. If the return value is undef then check $info-&gt;<b>error()</b></p>
<p>Beware, calling $info-&gt;<b>error()</b> clears the error.</p>

<pre> my $name = $info-&gt;name() or die &quot;Couldn't get sysName!&quot; . $name-&gt;error();
</pre> <h2>EXTENDING SNMP::INFO</h2>
<p>To support a new class (vendor or platform) of device, add a Perl package with the data structures and methods listed below.</p>
<p>If this seems a little scary, then the SNMP::Info developers are usually happy to accept the SNMP data from your device and make an attempt at the class themselves. Usually a &quot;beta&quot; release will go to CPAN for you to verify the implementation.</p> <h3>Gathering MIB data for SNMP::Info Developers</h3>
<p>The preference is to open a pull request in the github project. This allows all developers to have visibility into the request. Please include pointers to the applicable platform MIBs. For development we will need an &quot;snmpwalk&quot; of the device. There is a tool now included in the SNMP::Info distribution to help with this task, although you'll most likely need to download the distribution from CPAN as it's included in the &quot;&quot;contrib/util&quot;&quot; directory.</p>
<p>The utility is named &quot;make_snmpdata.pl&quot;. Run it with a command line like:</p>

<pre> ./make_snmpdata.pl -c community -i -d device_ip \
  -m /home/netdisco-mibs/rfc:/home/netdisco-mibs/net-snmp:/home/netdisco-mibs/dir3 \
  SNMPv2-MIB IF-MIB EtherLike-MIB BRIDGE-MIB Q-BRIDGE-MIB ENTITY-MIB \
  POWER-ETHERNET-MIB IPV6-MIB LLDP-MIB DEVICE-SPECIFIC-MIB-NAME(s) &gt; output.txt
</pre>
<p>This will print to the file every MIB entry with data in a format that the developers can use to emulate read operations without needing access to the device. Preference would be to mask any sensitive data in the output, zip the file, and attach it to the github pull request. However, if you do not feel comfortable uploading the output to the tracker you could e-mail it to the developer that has claimed the ticket.</p> <h3>Data Structures required in new Subclass</h3>
<p>A class inheriting this class must implement these data structures :</p>
<dl> 
<dt>$INIT</dt> 
<dd>Used to flag if the MIBs have been loaded yet.</dd> 
<dt>%GLOBALS</dt> 
<dd>Contains a hash in the form ( method_name =&gt; SNMP MIB leaf name ) These are scalar values such as name, uptime, etc. <p>To resolve MIB leaf name conflicts between private MIBs, you may prefix the leaf name with the MIB replacing each - (dash) and : (colon) with an _ (underscore). For example, ALTEON_TIGON_SWITCH_MIB__agSoftwareVersion would be used as the hash value instead of the net-snmp notation ALTEON-TIGON-SWITCH-MIB::agSoftwareVersion.</p> <p>When choosing the name for the methods, be aware that other new Sub Modules might inherit this one to get it's features. Try to choose a prefix for methods that will give it's own name space inside the SNMP::Info methods.</p> </dd> 
<dt>%FUNCS</dt> 
<dd>Contains a hash in the form ( method_name =&gt; SNMP MIB leaf name) These are table entries, such as the &quot;ifIndex&quot; <p>To resolve MIB leaf name conflicts between private MIBs, you may prefix the leaf name with the MIB replacing each - (dash) and : (colon) with an _ (underscore). For example, ALTEON_TS_PHYSICAL_MIB__agPortCurCfgPortName would be used as the hash value instead of the net-snmp notation ALTEON-TS-PHYSICAL-MIB::agPortCurCfgPortName.</p> </dd> 
<dt>%MIBS</dt> 
<dd>A list of each mib needed.  <pre>    ('MIB-NAME' =&gt; 'itemToTestForPresence')
    </pre> <p>The value for each entry should be a MIB object to check for to make sure that the MIB is present and has loaded correctly.</p> <p>$info-&gt;<b>init()</b> will throw an exception if a MIB does not load.</p> </dd> 
<dt>%MUNGE</dt> 
<dd>A map between method calls (from %FUNCS or %GLOBALS) and subroutine methods. The subroutine called will be passed the data as it gets it from SNMP and it should return that same data in a more human friendly format. <p>Sample %MUNGE:</p>  <pre> (my_ip     =&gt; \&amp;munge_ip,
  my_mac    =&gt; \&amp;munge_mac,
  my_layers =&gt; \&amp;munge_dec2bin
 )
    </pre> </dd>
</dl> <h3>Sample Subclass</h3>
<p>Let's make a sample Layer 2 Device subclass. This class will inherit the Cisco Vlan module as an example.</p>
<p>----------------------- snip --------------------------------</p>

<pre> # SNMP::Info::Layer2::Sample
 package SNMP::Info::Layer2::Sample;
 $VERSION = 0.1;
 use strict;
 use warnings;
 use Exporter;
 use SNMP::Info::Layer2;
 use SNMP::Info::CiscoVTP;
 @SNMP::Info::Layer2::Sample::ISA = qw/SNMP::Info::Layer2
                                       SNMP::Info::CiscoVTP Exporter/;
 @SNMP::Info::Layer2::Sample::EXPORT_OK = qw//;
 our ($VERSION, %FUNCS, %GLOBALS, %MIBS, %MUNGE, $AUTOLOAD, $INIT, $DEBUG);
 %MIBS    = (%SNMP::Info::Layer2::MIBS,
             %SNMP::Info::CiscoVTP::MIBS,
             'SUPER-DOOPER-MIB'  =&gt; 'supermibobject',
            );
 %GLOBALS = (%SNMP::Info::Layer2::GLOBALS,
             %SNMP::Info::CiscoVTP::GLOBALS,
             'name'              =&gt; 'supermib_supername',
             'favorite_color'    =&gt; 'supermib_fav_color_object',
             'favorite_movie'    =&gt; 'supermib_fav_movie_val',
             );
 %FUNCS   = (%SNMP::Info::Layer2::FUNCS,
             %SNMP::Info::CiscoVTP::FUNCS,
             # Super Dooper MIB - Super Hero Table
             'super_hero_index'  =&gt; 'SuperHeroIfIndex',
             'super_hero_name'   =&gt; 'SuperHeroIfName',
             'super_hero_powers' =&gt; 'SuperHeroIfPowers',
            );
 %MUNGE   = (%SNMP::Info::Layer2::MUNGE,
             %SNMP::Info::CiscoVTP::MUNGE,
             'super_hero_powers' =&gt; \&amp;munge_powers,
            );
 # Override uptime() method from %SNMP::Info::GLOBALS
 sub uptime {
     my $sample = shift;
     my $name   = $sample-&gt;name();
     # this is silly but you get the idea
     return '600' if defined $name ;
 }
 # Create our own munge function
 sub munge_powers {
     my $power = shift;
     # Take the returned obscure value and return something useful.
     return 'Fire' if $power =~ /reallyhot/i;
     return 'Ice'  if $power =~ /reallycold/i;
     # Else
     return $power;
 }
 # Copious Documentation here!!!
 =head1 NAME
 =head1 AUTHOR
 =head1 SYNOPSIS
 =head1 DESCRIPTION
 =head2 Inherited Classes
 =head2 Required MIBs
 =head1 GLOBALS
 =head2 Overrides
 =head1 TABLE METHODS
 =head2 Overrides
 =cut
 1; # don't forget this line
----------------------- snip --------------------------------
</pre> <h2>SNMP::INFO INTERNALS</h2> <h3>Object Namespace</h3>
<p>Internal data is stored with bareword keys. For example $info-&gt;{debug}</p>
<p>SNMP Data is stored or marked cached with keys starting with an underscore. For example $info-&gt;{_name} is the cache for $info-&gt;<b>name()</b>.</p>
<p>Cached Table data is stored in $info-&gt;<b>store()</b> and marked cached per above.</p> <h3>Package Globals</h3>
<p>These set the default value for an object upon creation.</p>
<dl> 
<dt>$DEBUG</dt> 
<dd>Default 0. Sends copious debug info to stdout. This global sets the object's debug status in <b>new()</b> unless 'Debug' argument passed in <b>new()</b>. Change objects' debug status with $info-&gt;<b>debug()</b>.</dd> 
<dt>$BIGINT</dt> 
<dd>Default 0. Set to true to have 64 bit counters return Math::BigInt objects instead of scalar string values. See note under Interface Statistics about 64 bit values.</dd> 
<dt>$NOSUCH</dt> 
<dd>Default 1. Set to false to disable RetryNoSuch option for SNMP::Session. Or see method in <b>new()</b> to do it on an object scope.</dd> 
<dt>$REPEATERS</dt> 
<dd>Default 20. MaxRepeaters for BULKWALK operations. See &quot;perldoc SNMP&quot; for more info. Can change by passing &quot;BulkRepeaters&quot; option in <b>new()</b></dd>
</dl> <h3>Data Munging Callback Subroutines</h3>
<dl> 
<dt><b>munge_speed()</b></dt> 
<dd>Makes human friendly speed ratings using %SPEED_MAP.  <pre> %SPEED_MAP = (
                '56000'      =&gt; '56 kbps',
                '64000'      =&gt; '64 kbps',
                '115000'     =&gt; '115 kbps',
                '1500000'    =&gt; '1.5 Mbps',
                '1536000'    =&gt; 'T1',
                '1544000'    =&gt; 'T1',
                '2000000'    =&gt; '2.0 Mbps',
                '2048000'    =&gt; '2.048 Mbps',
                '3072000'    =&gt; 'Dual T1',
                '3088000'    =&gt; 'Dual T1',
                '4000000'    =&gt; '4.0 Mbps',
                '10000000'   =&gt; '10 Mbps',
                '11000000'   =&gt; '11 Mbps',
                '16000000'   =&gt; '16 Mbps',
                '16777216'   =&gt; '16 Mbps',
                '20000000'   =&gt; '20 Mbps',
                '44210000'   =&gt; 'T3',
                '44736000'   =&gt; 'T3',
                '45000000'   =&gt; '45 Mbps',
                '45045000'   =&gt; 'DS3',
                '46359642'   =&gt; 'DS3',
                '51850000'   =&gt; 'OC-1',
                '54000000'   =&gt; '54 Mbps',
                '64000000'   =&gt; '64 Mbps',
                '100000000'  =&gt; '100 Mbps',
                '149760000'  =&gt; 'ATM on OC-3',
                '155000000'  =&gt; 'OC-3',
                '155519000'  =&gt; 'OC-3',
                '155520000'  =&gt; 'OC-3',
                '200000000'  =&gt; '200 Mbps',
                '400000000'  =&gt; '400 Mbps',
                '599040000'  =&gt; 'ATM on OC-12',
                '622000000'  =&gt; 'OC-12',
                '622080000'  =&gt; 'OC-12',
                '1000000000' =&gt; '1.0 Gbps',
                '2000000000' =&gt; '2.0 Gbps',
                '2488000000' =&gt; 'OC-48',
                '2500000000' =&gt; '2.5 Gbps',
             )
    </pre> <p>Note: high speed interfaces (usually 1 Gbps or faster) have their link speed in &quot;ifHighSpeed&quot;. <b>i_speed()</b> automatically determines whether to use &quot;ifSpeed&quot; or &quot;ifHighSpeed&quot;; if the latter is used, the value is munged by <b>munge_highspeed()</b>. SNMP::Info can return speeds up to terabit levels this way.</p> </dd> 
<dt><b>munge_highspeed()</b></dt> 
<dd>Makes human friendly speed ratings for &quot;ifHighSpeed&quot;.</dd> 
<dt><b>munge_ip()</b></dt> 
<dd>Takes a binary IP and makes it dotted ASCII.</dd> 
<dt><b>munge_inetaddress()</b></dt> 
<dd>Takes a binary IP address as defined by the SNMP InetAddress type and returns it as human readable string.</dd> 
<dt><b>munge_mac()</b></dt> 
<dd>Takes an octet stream (HEX-STRING) and returns a colon separated ASCII hex string.</dd> 
<dt><b>munge_prio_mac()</b></dt> 
<dd>Takes an 8-byte octet stream (HEX-STRING) and returns a colon separated ASCII hex string.</dd> 
<dt><b>munge_prio_port()</b></dt> 
<dd>Takes an 2-byte octet stream (HEX-STRING) and returns a colon separated ASCII hex string.</dd> 
<dt><b>munge_octet2hex()</b></dt> 
<dd>Takes a binary octet stream and returns an ASCII hex string.</dd> 
<dt><b>munge_dec2bin()</b></dt> 
<dd>Takes a binary char and returns its ASCII binary representation.</dd> 
<dt><b>munge_bits()</b></dt> 
<dd>Takes a SNMP2 'BITS' field and returns the ASCII bit string.</dd> 
<dt><b>munge_counter64()</b></dt> 
<dd>If $BIGINT is set to true, then a Math::BigInt object is returned. See Math::BigInt for details.</dd> 
<dt><b>munge_i_up()</b></dt> 
<dd>Net-SNMP tends to load &quot;RFC1213-MIB&quot; first, and so ignores the updated enumeration for &quot;ifOperStatus&quot; in &quot;IF-MIB&quot;. This munge handles the &quot;newer&quot; definitions for the enumeration in IF-MIB. <p>TODO: Get the precedence of MIBs and overriding of MIB data in Net-SNMP figured out. Hierarchy/precedence of MIBS in SNMP::Info.</p> </dd> 
<dt><b>munge_port_list()</b></dt> 
<dd>Takes an octet string representing a set of ports and returns a reference to an array of binary values each array element representing a port. <p>If the element has a value of '1', then that port is included in the set of ports; the port is not included if it has a value of '0'.</p> </dd> 
<dt><b>munge_null()</b></dt> 
<dd>Removes control characters from a string.</dd> 
<dt><b>munge_e_type()</b></dt> 
<dd>Takes an OID and return the object name if the right MIB is loaded.</dd>
</dl> <h3>Internally Used Functions</h3>
<dl> 
<dt><b>resolve_desthost()</b></dt> 
<dd>Takes the SNMP::Session &quot;DestHost&quot; argument and determines if it is an 'IPv4' or 'IPv6' host. 'IPv6' hosts are prefixed with the &quot;udp6:&quot; &quot;transport-specifier&quot; as required by the underlying &quot;Net-SNMP&quot; library. If unable to determine the type of address or resolve a DNS name, dies with &quot;croak&quot;.</dd> 
<dt>$info-&gt;<b>init()</b></dt> 
<dd>Used internally. Loads all entries in %MIBS.</dd> 
<dt>$info-&gt;<b>args()</b></dt> 
<dd>Returns a reference to the argument hash supplied to SNMP::Session</dd> 
<dt>$info-&gt;<b>class()</b></dt> 
<dd>Returns the class name of the object.</dd> 
<dt>$info-&gt;error_throw(error message)</dt> 
<dd>Stores the error message for use by $info-&gt;<b>error()</b> <p>If $info-&gt;<b>debug()</b> is true, then the error message is carped too.</p> </dd> 
<dt>$info-&gt;<b>funcs()</b></dt> 
<dd>Returns a reference to the %FUNCS hash.</dd> 
<dt>$info-&gt;<b>globals()</b></dt> 
<dd>Returns a reference to the %GLOBALS hash.</dd> 
<dt>$info-&gt;<b>mibs()</b></dt> 
<dd>Returns a reference to the %MIBS hash.</dd> 
<dt>$info-&gt;<b>munge()</b></dt> 
<dd>Returns a reference of the %MUNGE hash.</dd> 
<dt>$info-&gt;<b>nosuch()</b></dt> 
<dd>Returns NoSuch value set or not in <b>new()</b></dd> 
<dt>$info-&gt;<b>session()</b></dt> 
<dd>Gets or Sets the SNMP::Session object.</dd> 
<dt>$info-&gt;store(new_store)</dt> 
<dd>Returns or sets hash store for Table functions. <p>Store is a hash reference in this format :</p> <p>$info-&gt;store = { attribute =&gt; { iid =&gt; value , iid2 =&gt; value2, ... } };</p> </dd> 
<dt>$info-&gt;<b>_global()</b></dt> 
<dd>Used internally by AUTOLOAD to create dynamic methods from %GLOBALS or a single instance MIB Leaf node name from a loaded MIB. <p>Example: $info-&gt;<b>name()</b> on the first call dispatches to <b>AUTOLOAD()</b> which calls $info-&gt;_global('name') creating the method <b>name()</b>.</p> <p>These methods return data as a scalar.</p> </dd> 
<dt>$info-&gt;_set(attr,val,iid,type)</dt> 
<dd>Used internally by <b>set_multi()</b> to run an SNMP set command. When run clears attr cache. <p>Attr can be passed as either a scalar or a reference to an array or array of arrays when used with <b>set_multi()</b>.</p> <p>Example: $info-&gt;set_name('dog',3) uses autoload to resolve to $info-&gt;_set('name','dog',3);</p> </dd> 
<dt>$info-&gt;_make_setter(val,iid)</dt> 
<dd>Used internally by AUTOLOAD to create dynamic methods from either %GLOBALS, %FUNCS, or a valid mib leaf from a loaded MIB which runs an SNMP set command. When run clears the attribute cache. <p>Example: $info-&gt;set_name('dog',3) dispatches to autoload to resolve to $info-&gt;_set('name','dog',3) and _make_setter creates the <b>set_name()</b> method.</p> </dd> 
<dt>$info-&gt;set_multi(arrayref)</dt> 
<dd>Used to run an SNMP set command on several new values in the one request. Returns the result of $info-&gt;_set(method). <p>Pass either a reference to a 4 element array [&lt;obj&gt;, &lt;iid&gt;, &lt;val&gt;, &lt;type&gt;] or a reference to an array of 4 element arrays to specify multiple values.</p>  <pre>    &lt;obj&gt; - One of the following forms:
        1) leaf identifier (e.g., C&lt;'sysContact'&gt;)
        2) An entry in either %FUNCS, %GLOBALS (e.g., 'contact')
    &lt;iid&gt; - The dotted-decimal, instance identifier. For scalar MIB objects
             use '0'
    &lt;val&gt;  - The SNMP data value being set (e.g., 'netdisco')
    &lt;type&gt; - Optional as the MIB should be loaded.
    </pre> <p>If one of the set assignments is invalid, then the request will be rejected without applying any of the new values - regardless of the order they appear in the list.</p> <p>Example: <br/> my $vlan_set = [ <br/> ['qb_v_untagged',&quot;$old_vlan_id&quot;,&quot;$old_untagged_portlist&quot;], <br/> ['qb_v_egress',&quot;$new_vlan_id&quot;,&quot;$new_egress_portlist&quot;], <br/> ['qb_v_egress',&quot;$old_vlan_id&quot;,&quot;$old_egress_portlist&quot;], <br/> ['qb_v_untagged',&quot;$new_vlan_id&quot;,&quot;$new_untagged_portlist&quot;], <br/> ['qb_i_vlan',&quot;$port&quot;,&quot;$new_vlan_id&quot;], <br/> ];</p>  <pre>    $info-&gt;set_multi($vlan_set);
    </pre> </dd> 
<dt>$info-&gt;<b>load_all()</b></dt> 
<dd>Debugging routine. This does not include any overridden method or method implemented by subroutine. <p>Runs $info-&gt;<b>load_METHOD()</b> for each entry in $info-&gt;<b>funcs()</b>;</p> <p>Returns $info-&gt;<b>store()</b> -- See <b>store()</b> entry.</p> <p>Note return value has changed since version 0.3</p> </dd> 
<dt>$info-&gt;<b>all()</b></dt> 
<dd>Runs $info-&gt;<b>load_all()</b> once then returns $info-&gt;<b>store()</b>; <p>Use $info-&gt;<b>load_all()</b> to reload the data.</p> <p>Note return value has changed since version 0.3</p> </dd> 
<dt>$info-&gt;<b>_load_attr()</b></dt> 
<dd>Used internally by AUTOLOAD to create dynamic methods from %FUNCS or a MIB Leaf node name contained within a table of a loaded MIB. <p>Supports partial table fetches and single instance table fetches. See &quot;Partial Table Fetches&quot; in SNMP::Info.</p> <p>These methods return data as a reference to a hash.</p> </dd> 
<dt>$info-&gt;<b>_show_attr()</b></dt> 
<dd>Used internally by AUTOLOAD to return data called by methods listed in %FUNCS.</dd> 
<dt>$info-&gt;snmp_connect_ip(ip)</dt> 
<dd>Returns true or false based upon snmp connectivity to an IP.</dd> 
<dt>modify_port_list(portlist,offset,replacement)</dt> 
<dd>Replaces the specified bit in a port_list array and returns the packed bitmask</dd> 
<dt>$info-&gt;_cache(attr, data)</dt> 
<dd>Cache retrieved data so that if it's asked for again, we use the cache instead of going back to Net-SNMP. Data is cached inside the blessed hashref $self. <p>Accepts the leaf and value (scalar, or hashref for a table). Does not return anything useful.</p> </dd> 
<dt>$info-&gt;_munge(attr, data)</dt> 
<dd>Raw data returned from Net-SNMP might not be formatted correctly or might have platform-specific bugs or mistakes. The MUNGE feature of SNMP::Info allows for fixups to take place. <p>Accepts the leaf and value (scalar, or hashref for a table) and returns the raw or the munged data, as appropriate. That is, you do not need to know whether MUNGE is installed, and it's safe to call this method regardless.</p> </dd> 
<dt>_validate_autoload_method(method)</dt> 
<dd>Used internally by AUTOLOAD to validate that a dynamic method should be created. Returns the OID of the MIB leaf node the method will get or set.</dd>
</dl> <dl> 
<dt>1. Returns unless method is listed in %FUNCS, %GLOBALS, or is MIB Leaf node name in a loaded MIB for given class.</dt> 
 
<dt>2. Translates the MIB Leaf node name to an OID.</dt> 
 
<dt>3. Checks to see if the method access type is allowed for the resolved OID. Write access for set_ methods, read access for others.</dt> 

</dl> 
<dl> 
<dt>$info-&gt;<b>can()</b></dt> 
<dd>Overrides <b>UNIVERSAL::can()</b> so that objects will correctly report their capabilities to include dynamic methods generated at run time via AUTOLOAD. <p>Calls parent <b>can()</b> first to see if method exists, if not validates that a method should be created then dispatches to the appropriate internal method for creation.</p> <p>Returns undef if the method does not exist and can not be created.</p> </dd>
</dl> <h3>AUTOLOAD</h3>
<p>Each entry in either %FUNCS, %GLOBALS, or MIB Leaf node names present in loaded MIBs are used by <b>AUTOLOAD()</b> to create dynamic methods.</p>
<dl> 
<dt>1. Returns unless method is listed in %FUNCS, %GLOBALS, or is a MIB Leaf node name in a loaded MIB for given class.</dt> 
 
<dt>2. If the method exists in %GLOBALS or is a single instance MIB Leaf node name from a loaded MIB, <b>_global()</b> generates the method.</dt> 
 
<dt>3. If a set_ prefix is present <b>_make_setter()</b> generates the method.</dt> 
 
<dt>4. If the method exists in %FUNCS or is a MIB Leaf node name contained within a table from a loaded MIB, <b>_load_attr()</b> generates the method.</dt> 
 
<dt>5. A load_ prefix forces reloading of data and does not use cached data.</dt> 
 
<dt>6. A _raw suffix returns data ignoring any munge routines.</dt> 

</dl>
<p>Override any dynamic method listed in %GLOBALS, %FUNCS, or MIB Leaf node name a by creating a subroutine with the same name.</p>
<p>For example to override $info-&gt;<b>name()</b> create `` sub name {...}'' in your subclass.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Changes from SNMP::Info Version 0.7 and on are: Copyright (c) 2003-2010 Max Baker and SNMP::Info Developers All rights reserved.</p>
<p>Original Code is: Copyright (c) 2002-2003, Regents of the University of California All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<pre>    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of the University of California, Santa Cruz nor the
      names of its contributors may be used to endorse or promote products
      derived from this software without specific prior written permission.
</pre>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
