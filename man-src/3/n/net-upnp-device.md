---
title: "Net::UPnP::Device(3)"
name: "net-upnp-device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-device/"
description: "Net::UPnP::Device – Perl extension for UPnP."
---

<p>Net::UPnP::Device – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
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
<p>The package is used a object of UPnP device.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getdescription</b> - get the description.</dt> 
<dd> <pre>    $description = $dev-&gt;getdescription(
                                name =&gt; $name # undef
                             );
    </pre> <p>Get the device description of the SSDP location header.</p> <p>The function returns the all description when the name parameter is not specified, otherwise return a value the specified name.</p> </dd> 
<dt><b>getdevicetype</b> - get the device type.</dt> 
<dd> <pre>    $description = $dev-&gt;getdevicetype();
    </pre> <p>Get the device type from the device description.</p> </dd> 
<dt><b>getfriendlyname</b> - get the device type.</dt> 
<dd> <pre>    $friendlyname = $dev-&gt;getfriendlyname();
    </pre> <p>Get the friendly name from the device description.</p> </dd> 
<dt><b>getmanufacturer</b> - get the manufacturer.</dt> 
<dd> <pre>    $manufacturer = $dev-&gt;getmanufacturer();
    </pre> <p>Get the manufacturer name from the device description.</p> </dd> 
<dt><b>getmanufacturerrul</b> - get the manufacturer url.</dt> 
<dd> <pre>    $manufacturer_url = $dev-&gt;getmanufacturerrul();
    </pre> <p>Get the manufacturer url from the device description.</p> </dd> 
<dt><b>getmodeldescription</b> - get the model description.</dt> 
<dd> <pre>    $model_description = $dev-&gt;getmodeldescription();
    </pre> <p>Get the model description from the device description.</p> </dd> 
<dt><b>getmodelname</b> - get the model name.</dt> 
<dd> <pre>    $model_name = $dev-&gt;getmodelname();
    </pre> <p>Get the model name from the device description.</p> </dd> 
<dt><b>getmodelnumber</b> - get the model number.</dt> 
<dd> <pre>    $model_number = $dev-&gt;getmodelnumber();
    </pre> <p>Get the model number from the device description.</p> </dd> 
<dt><b>getmodelurl</b> - get the model url.</dt> 
<dd> <pre>    $model_url = $dev-&gt;getmodelurl();
    </pre> <p>Get the model url from the device description.</p> </dd> 
<dt><b>getserialnumber</b> - get the serialnumber.</dt> 
<dd> <pre>    $serialnumber = $dev-&gt;getserialnumber();
    </pre> <p>Get the model description from the device description.</p> </dd> 
<dt><b>getudn</b> - get the device UDN.</dt> 
<dd> <pre>    $udn = $dev-&gt;getudn();
    </pre> <p>Get the UDN from the device description.</p> </dd> 
<dt><b>getupc</b> - get the device UPC.</dt> 
<dd> <pre>    $upc = $dev-&gt;getupc();
    </pre> <p>Get the UPC from the device description.</p> </dd> 
<dt><b>getservicelist</b> - get the device type.</dt> 
<dd> <pre>    @service_list = $dev-&gt;getservicelist();
    </pre> <p>Get the service list in the device. Please see Net::UPnP::Service too.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::Service</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
