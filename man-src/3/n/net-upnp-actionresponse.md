---
title: "Net::UPnP::ActionResponse(3)"
name: "net-upnp-actionresponse"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-actionresponse/"
description: "Net::UPnP::ActionResponse – Perl extension for UPnP."
---

<p>Net::UPnP::ActionResponse – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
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
<p>The package is used a object of the action response.</p> <h2>METHODS</h2>
<dl> 
<dt><b>getstatuscode</b> - get the status code.</dt> 
<dd> <pre>    $status_code = $actionres-&gt;getstatuscode();
    </pre> <p>Get the status code of the SOAP response.</p> </dd> 
<dt><b>getargumentlist</b> - get the argument list.</dt> 
<dd> <pre>    \%argument_list = $actionres-&gt;getargumentlist();
    </pre> <p>Get the argument list of the SOAP response.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
