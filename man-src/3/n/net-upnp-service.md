---
title: "Net::UPnP::Service(3)"
name: "net-upnp-service"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-service/"
description: "Net::UPnP::Service – Perl extension for UPnP."
---

<p>Net::UPnP::Service – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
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
<p>The package is used a object of UPnP service.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getdevice</b> - get the device.</dt> 
<dd> <pre>    $description = $service-&gt;getdevice();
    </pre> <p>Get the parent device of the service.</p> </dd> 
<dt><b>getdevicedescription</b> - get the service description of the device description.</dt> 
<dd> <pre>    $description = $service-&gt;getdevicedescription(
                                name =&gt; $name # undef
                             );
    </pre> <p>Get the service description of the device description.</p> <p>The function returns the all description when the name parameter is not specified, otherwise return a value the specified name.</p> </dd> 
<dt><b>getservicetype</b> - get the service type.</dt> 
<dd> <pre>    $service_type = $service-&gt;getservicetype();
    </pre> <p>Get the service type.</p> </dd> 
<dt><b>getserviceid</b> - get the service id.</dt> 
<dd> <pre>    $service_id = $service-&gt;getserviceid();
    </pre> <p>Get the service id.</p> </dd> 
<dt><b>postaction</b> - post a action control.</dt> 
<dd> <pre>    $action_res = $service-&gt;postcontrol($action_name, \%action_arg);
    </pre> <p>Post a action control to the device, and return Net::UPnP::ActionResponse.</p> <p>The method was renamed from <b>postcontrol()</b>, but the old name is deprecated.</p> </dd> 
<dt><b>postquery</b> - post a query control.</dt> 
<dd> <pre>    $query_res = $service-&gt;postcontrol($var_name);
    </pre> <p>Post a query control to the device, and return Net::UPnP::QueryResponse.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::ActionResponse</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
