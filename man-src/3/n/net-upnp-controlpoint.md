---
title: "Net::UPnP::ControlPoint(3)"
name: "net-upnp-controlpoint"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-controlpoint/"
description: "Net::UPnP::ControlPoint – Perl extension for UPnP control point."
---

<p>Net::UPnP::ControlPoint – Perl extension for UPnP control point.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::UPnP::ControlPoint;
    my $obj = Net::UPnP::ControlPoint-&gt;new();
    @dev_list = $obj-&gt;search(st =&gt;'upnp:rootdevice', mx =&gt; 3);
    $devNum= 0;
    foreach $dev (@dev_list) {
        $device_type = $dev-&gt;getdevicetype();
        if  ($device_type ne 'urn:schemas-upnp-org:device:MediaServer:1') {
            next;
        }
        print "[$devNum] : " . $dev-&gt;getfriendlyname() . "\n";
        unless ($dev-&gt;getservicebyname('urn:schemas-upnp-org:service:ContentDirectory:1')) {
            next;
        }
        $condir_service = $dev-&gt;getservicebyname('urn:schemas-upnp-org:service:ContentDirectory:1');
        unless (defined(condir_service)) {
            next;
        }
        %action_in_arg = (
                'ObjectID' =&gt; 0,
                'BrowseFlag' =&gt; 'BrowseDirectChildren',
                'Filter' =&gt; '*',
                'StartingIndex' =&gt; 0,
                'RequestedCount' =&gt; 0,
                'SortCriteria' =&gt; '',
            );
        $action_res = $condir_service-&gt;postcontrol('Browse', \%action_in_arg);
        $actrion_out_arg = $action_res-&gt;getargumentlist();
        unless ($actrion_out_arg-&gt;{'Result'}) {
            next;
        }
        $result = $actrion_out_arg-&gt;{'Result'};
        while ($result =~ m/&lt;dc:title&gt;(.*?)&lt;\/dc:title&gt;/sgi) {
            print "\t$1\n";
        }
        $devNum++;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The package can search UPnP devices in the local network and get the device list of Net::UPnP::Device.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - create new Net::UPnP::ControlPoint</dt> 
<dd> <pre>    $ctrlPoint = Net::UPnP::ControlPoint();
    </pre> <p>Creates a new object. Read `perldoc perlboot` if you don't understand that.</p> </dd> 
<dt><b>search</b> - search UPnP devices</dt> 
<dd> <pre>    @device_list = $ctrlPoint-&gt;search();
    @device_list = $ctrlPoint-&gt;search(
                [st =&gt; $search_target], # 'upnp:rootdevice'
                [mx =&gt; $maximum_wait] # 3
                );
    </pre> <p>Search UPnP devices and return the device list. Please see Net::UPnP::Device too.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::Device</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
