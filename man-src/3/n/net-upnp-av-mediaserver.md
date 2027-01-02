---
title: "Net::UPnP::AV::MediaServer(3)"
name: "net-upnp-av-mediaserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-av-mediaserver/"
description: "Net::UPnP::AV::MediaServer – Perl extension for UPnP."
---

<p>Net::UPnP::AV::MediaServer – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::UPnP::ControlPoint;
    use Net::UPnP::AV::MediaServer;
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
        $mediaServer = Net::UPnP::AV::MediaServer-&gt;new();
        $mediaServer-&gt;setdevice($dev);
        @content_list = $mediaServer-&gt;getcontentlist(ObjectID =&gt; 0);
        foreach $content (@content_list) {
            print_content($mediaServer, $content, 1);
        }
        $devNum++;
    }
    sub print_content {
        my ($mediaServer, $content, $indent) = @_;
        my $id = $content-&gt;getid();
        my $title = $content-&gt;gettitle();
        for ($n=0; $n&lt;$indent; $n++) {
            print "\t";
        }
        print "$id = $title";
        if ($content-&gt;isitem()) {
            print " (" . $content-&gt;geturl();
            if (length($content-&gt;getdate())) {
                print " - " . $content-&gt;getdate();
            }
            print " - " . $content-&gt;getcontenttype() . ")";
        }
        print "\n";
        unless ($content-&gt;iscontainer()) {
            return;
        }
        @child_content_list = $mediaServer-&gt;getcontentlist(ObjectID =&gt; $id );
        if (@child_content_list &lt;= 0) {
            return;
        }
        $indent++;
        foreach my $child_content (@child_content_list) {
            print_content($mediaServer, $child_content, $indent);
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>The package is a extension UPnP/AV media server.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - create new Net::UPnP::AV::MediaServer.</dt> 
<dd> <pre>    $mservier = Net::UPnP::AV::MediaServer();
    </pre> <p>Creates a new object. Read `perldoc perlboot` if you don't understand that.</p> <p>The new object is not associated with any UPnP devices. Please use <b>setdevice()</b> to set the device.</p> </dd> 
<dt><b>setdevice</b> - set a UPnP devices</dt> 
<dd> <pre>    $mservier-&gt;setdevice($dev);
    </pre> <p>Set a device to the object.</p> </dd> 
<dt><b>browse</b> - browse the content directory.</dt> 
<dd> <pre>    @action_response = $mservier-&gt;browse(
                                        ObjectID =&gt; $objid, # 0 
                                        BrowseFlag =&gt; $browseFlag, # 'BrowseDirectChildren'
                                        Filter =&gt; $filter, # &quot;*'
                                        StartingIndex =&gt; $startIndex, # 0
                                        RequestedCount =&gt; $reqCount, # 0
                                        SortCriteria =&gt; $sortCrit # ''
                                        );
    </pre> <p>Browse the content directory and return the action response, Net::UPnP::ActionResponse.</p> </dd> 
<dt><b>getcontentlist</b> - get the content list.</dt> 
<dd> <pre>    @content_list = $mservier-&gt;getcontentlist(
                                        ObjectID =&gt; $objid, # 0 
                                        Filter =&gt; $filter, # &quot;*'
                                        StartingIndex =&gt; $startIndex, # 0
                                        RequestedCount =&gt; $reqCount, # 0
                                        SortCriteria =&gt; $sortCrit # ''
                                        );
    </pre> <p>Browse the content directory and return the content list. Please see Net::UPnP::AV::Content, Net::UPnP::AV::Item and Net::UPnP::AV::Container.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::AV::Content</p>
<p>Net::UPnP::AV::Item</p>
<p>Net::UPnP::AV::Container</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
