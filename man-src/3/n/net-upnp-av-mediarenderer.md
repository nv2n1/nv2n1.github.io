---
title: "Net::UPnP::AV::MediaRenderer(3)"
name: "net-upnp-av-mediarenderer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-upnp-av-mediarenderer/"
description: "Net::UPnP::AV::MediaRenderer – Perl extension for UPnP."
---

<p>Net::UPnP::AV::MediaRenderer – Perl extension for UPnP.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::UPnP::ControlPoint;
    use Net::UPnP::AV::MediaRenderer;
 
    my $obj = Net::UPnP::ControlPoint-&gt;new();
 
    @dev_list = ();
    while (@dev_list &lt;= 0 || $retry_cnt &gt; 5) {
        @dev_list = $obj-&gt;search(st =&gt;'upnp:rootdevice', mx =&gt; 3);
        $retry_cnt++;
    } 
 
    $devNum= 0;
    foreach $dev (@dev_list) {
        my $device_type = $dev-&gt;getdevicetype();
        if  ($device_type ne 'urn:schemas-upnp-org:device:MediaRenderer:1') {
            next;
        }
        my $friendlyname = $dev-&gt;getfriendlyname(); 
        print "[$devNum] : " . $friendlyname . "\n";
        my $renderer = Net::UPnP::AV::MediaRenderer-&gt;new();
        $renderer-&gt;setdevice($dev);
        $renderer-&gt;stop();
        $renderer-&gt;setAVTransportURI(CurrentURI =&gt; 'http://xxx.xxx.xxx.xxx/xxxx.mpg');
        $renderer-&gt;play(); 
        $devNum++;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The package is a extension UPnP/AV media server.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> - create new Net::UPnP::AV::MediaRenderer.</dt> 
<dd> <pre>    $renderer = Net::UPnP::AV::MediaRenderer();
    </pre> <p>Creates a new object. Read `perldoc perlboot` if you don't understand that.</p> <p>The new object is not associated with any UPnP devices. Please use <b>setdevice()</b> to set the device.</p> </dd> 
<dt><b>setdevice</b> - set a UPnP devices</dt> 
<dd> <pre>    $renderer-&gt;setdevice($dev);
    </pre> <p>Set a device to the object.</p> </dd> 
<dt><b>setAVTransportURI</b> - set a current content.</dt> 
<dd> <pre>    @action_response = $renderer-&gt;setAVTransportURI(
                                        InstanceID =&gt; $instanceID, # 0  
                                        CurrentURI =&gt; $url, # ''
                                        CurrentURIMetaData =&gt; $metaData, # &quot;'
                                        );
    </pre> <p>Set a current content to play, Net::UPnP::ActionResponse.</p> </dd> 
<dt><b>setNextAVTransportURI</b> - set a next content.</dt> 
<dd> <pre>        @action_response = $renderer-&gt;setNextAVTransportURI(
                                                                                InstanceID =&gt; $instanceID, # 0  
                                        NextURI =&gt; $url, # ''
                                        NextURIMetaData =&gt; $metaData, # &quot;'
                                                                                );
    </pre> <p>Set a next content to play, Net::UPnP::ActionResponse.</p> </dd> 
<dt><b>play</b> - play.</dt> 
<dd> <pre>    @action_response = $renderer-&gt;play(
                                                                                InstanceID =&gt; $instanceID, # 0  
                                                                                Speed =&gt; $url, # 1
                                                                                );
    </pre> <p>Play the specified content.</p> </dd> 
<dt><b>stop</b> - stop.</dt> 
<dd> <pre>    @action_response = $renderer-&gt;stop(
                                                                                InstanceID =&gt; $instanceID, # 0  
                                                                                );
    </pre> <p>Stop the playing content.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::UPnP::AV::Content</p>
<p>Net::UPnP::AV::Item</p>
<p>Net::UPnP::AV::Container</p> <h2>AUTHOR</h2>
<p>Satoshi Konno skonno@cybergarage.org</p>
<p>CyberGarage http://www.cybergarage.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Satoshi Konno</p>
<p>It may be used, redistributed, and/or modified under the terms of BSD License.</p>
