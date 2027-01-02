---
title: "Net::UPnP::GW::Gateway(3)"
name: "net-upnp-gw-gateway"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-gw-gateway/"
description: "Net::UPnP::GW::Gateway – Perl extension for UPnP."
---

<p>Net::UPnP::GW::Gateway – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::UPnP::ControlPoint;
        use Net::UPnP::GW::Gateway;
        
        my $obj = Net::UPnP::ControlPoint-&gt;new();
        
        @dev_list = ();
        while (@dev_list &lt;= 0 || $retry_cnt &gt; 5) {
        #       @dev_list = $obj-&gt;search(st =&gt;'urn:schemas-upnp-org:device:InternetGatewayDevice:1', mx =&gt; 10);
                @dev_list = $obj-&gt;search(st =&gt;'upnp:rootdevice', mx =&gt; 3);
                $retry_cnt++;
        } 
        
        $devNum= 0;
        foreach $dev (@dev_list) {
                my $device_type = $dev-&gt;getdevicetype();
                if  ($device_type ne 'urn:schemas-upnp-org:device:InternetGatewayDevice:1') {
                        next;
                }
                print "[$devNum] : " . $dev-&gt;getfriendlyname() . "\n";
                unless ($dev-&gt;getservicebyname('urn:schemas-upnp-org:service:WANIPConnection:1')) {
                        next;
                }
                my $gwdev = Net::UPnP::GW::Gateway-&gt;new();
                $gwdev-&gt;setdevice($dev);
                print "\tExternalIPAddress = " . $gwdev-&gt;getexternalipaddress() . "\n";
                print "\tPortMappingNumberOfEntries = " . $gwdev-&gt;getportmappingnumberofentries() . "\n";
                @port_mapping = $gwdev-&gt;getportmappingentries();
                $port_num = 0;
                foreach $port_entry (@port_mapping) {
                        $port_map_name = $port_entry-&gt;{'NewPortMappingDescription'};
                        if (length($port_map_name) &lt;= 0) {
                                $port_map_name = "(No name)";
                        }
                        print "  [$port_num] : $port_map_name\n";
                        foreach $name ( keys %{$port_entry} ) {
                                print "    $name = $port_entry-&gt;{$name}\n";
                        }
                        $port_num++;
                }
        }</code></pre><h2>DESCRIPTION</h2>
<p>The package is a extension UPnP/GW.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - create new Net::UPnP::GW::Gateway.</dt> 
<dd> <pre>    $mservier = Net::UPnP::GW::Gateway();
    </pre> <p>Creates a new object. Read `perldoc perlboot` if you don't understand that.</p> <p>The new object is not associated with any UPnP devices. Please use <b>setdevice()</b> to set the device.</p> </dd> 
<dt><b>setdevice</b> - set a UPnP devices</dt> 
<dd> <pre>    $gw-&gt;setdevice($dev);
    </pre> <p>Set a device to the object.</p> </dd> 
<dt><b>getexternalipaddress</b> - External IP address</dt> 
<dd> <pre>    $gw-&gt;getexternalipaddress();
    </pre> <p>Get the external IP address.</p> </dd> 
<dt><b>getportmappingnumberofentries</b> - PortMappingNumberOfEntries</dt> 
<dd> <pre>    $gw-&gt;getportmappingnumberofentries();
    </pre> <p>Get the number of the port mapping entries.</p> </dd> 
<dt><b>getportmappingentries</b> - PortMappingEntry</dt> 
<dd> <pre>    $gw-&gt;getportmappingentries();
    </pre> <p>Get the port mapping entries.</p> </dd> 
<dt><b>addportmapping</b> - add new port mapping.</dt> 
<dd> <pre>    $result = gw-&gt;addportmapping(
                              NewRemoteHost # '',
                              NewExternalPort # '',     
                              NewProtocol # '',
                              NewInternalPort # '',
                              NewInternalClient # '',
                              NewEnabled #1,
                              NewPortMappingDescription # '',
                              NewLeaseDuration # 0);
    </pre> <p>Add a new specified port mapping.</p> </dd> 
<dt><b>deleteportmapping</b> - delete a port mapping.</dt> 
<dd> <pre>    $result = gw-&gt;deleteportmapping(
                              NewRemoteHost # '',
                              NewExternalPort # '',     
                              NewProtocol # '');
    </pre> <p>Delete the specified port mapping.</p> </dd> 
<dt><b>gettotalbytesreceived</b> - Total received bytes.</dt> 
<dd> <pre>    $gw-&gt;gettotalbytesreceived();
    </pre> <p>Get the total received bytes.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
