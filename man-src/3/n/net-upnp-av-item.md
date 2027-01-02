---
title: "Net::UPnP::AV::Item(3)"
name: "net-upnp-av-item"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-av-item/"
description: "Net::UPnP::AV::Item – Perl extension for UPnP."
---

<p>Net::UPnP::AV::Item – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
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
<p>The package is a extension UPnP/AV media server, and a sub class of Net::UPnP::AV::Content.</p> <h2>METHODS</h2>
<dl> 
<dt><b>isitem</b> - Check if the content is a item.</dt> 
<dd> <pre>    $isItem = $item-&gt;isisitem();
    </pre> <p>Check if the content is a item.</p> </dd> 
<dt><b>getid</b> - Get the content ID.</dt> 
<dd> <pre>    $id = $item-&gt;getid();
    </pre> <p>Get the content ID.</p> </dd> 
<dt><b>gettitle</b> - Get the content title.</dt> 
<dd> <pre>    $title = $item-&gt;gettitle();
    </pre> <p>Get the content title.</p> </dd> 
<dt><b>getdate</b> - Get the content date.</dt> 
<dd> <pre>    $date = $item-&gt;getdate();
    </pre> <p>Get the content date.</p> </dd> 
<dt><b>geturl</b> - get the content URL</dt> 
<dd> <pre>    $url = $item-&gt;getcontenttype();
    </pre> <p>Get the content URL.</p> </dd> 
<dt><b>getcontenttype</b> - get the content type</dt> 
<dd> <pre>    $content_type = $item-&gt;getcontenttype();
    </pre> <p>Get the content type.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::AV::Content</p>
<p>Net::UPnP::AV::Container</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
