---
title: "Net::UPnP(3)"
name: "net-upnp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp/"
description: "Net::UPnP – Perl extension for UPnP"
---

<p>Net::UPnP – Perl extension for UPnP</p> <h2>SYNOPSIS</h2>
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
        unless ($action_res-&gt;getstatuscode() == 200) {
                next;
        }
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
<p>This package provides some functions to control UPnP devices.</p>
<p>Currently, the package provides only functions for the control point. To control UPnP devices, see Net::UPnP::ControlPoint.</p>
<p>As a sample of the control point, the package provides Net::UPnP::AV::MediaServer to control the devices such as DLNA media servers. As the example, please dms2vodcast.pl that converts from the MPEG2 movies to the MPEG4 one and outputs the RSS file for Vodcasting.</p> <h2>SEE ALSO</h2>
<p>Net::UPnP::ControlPoint</p>
<p>Net::UPnP::AV::MediaServer</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
