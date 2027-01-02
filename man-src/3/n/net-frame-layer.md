---
title: "Net::Frame::Layer(3)"
name: "net-frame-layer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer/"
description: "Net::Frame::Layer – base class for all layer objects"
---

<p>Net::Frame::Layer – base class for all layer objects</p> <h2>DESCRIPTION</h2>
<p>This is the base class for all other layer modules. It provides those layers with inheritable attributes, methods, constants and useful subroutines.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>raw</b></dt> 
<dd>Stores the raw layer (as captured from the network, or packed to send to network).</dd> 
<dt><b>payload</b></dt> 
<dd>Stores what is not part of the layer, that is the encapsulated part to be decoded by upper layers.</dd> 
<dt><b>nextLayer</b></dt> 
<dd>User definable next layer. It may be used to define custom protocols.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor.</dd> 
<dt><b>layer</b></dt> 
<dd>Returns the string describing the layer (example: 'IPv4' for a <b>Net::Frame::Layer::IPv4</b> object).</dd> 
<dt><b>computeLengths</b></dt> 
 
<dt><b>computeChecksums</b></dt> 
<dd>Generally, when a layer is built, some attributes are not yet known until all layers that will be assembled are known. Those methods computes various lengths and checksums attributes found in a specific layer. Return 1 on success, undef otherwise. The usage depends from layer to layer, so see related documentation. <p>Also note that in most cases, you will need to call <b>computeLength</b> before <b>computeChecksums</b>, because checksums may depend upon lengths.</p> </dd> 
<dt><b>pack</b></dt> 
<dd>Packs all attributes into a raw format, in order to inject to network. Returns the raw packed string on success, undef otherwise. Result is stored into <b>raw</b> attribute.</dd> 
<dt><b>unpack</b></dt> 
<dd>Unpacks raw data from network and stores attributes into the object. Returns <b></b><b>$self</b><b></b> on success, undef otherwise.</dd> 
<dt><b>encapsulate</b></dt> 
<dd>Returns the next layer type (parsed from payload). This is the same string as returned by <b>layer</b> method.</dd> 
<dt><b>getLength</b></dt> 
<dd>Returns the layer length in bytes.</dd> 
<dt><b>getPayloadLength</b></dt> 
<dd>Returns the length of layer's payload in bytes.</dd> 
<dt><b>print</b></dt> 
<dd>Just returns a string in a human readable format describing attributes found in the layer.</dd> 
<dt><b>dump</b></dt> 
<dd>Just returns a string in hexadecimal format which is how the layer appears on the network.</dd>
</dl> <h2>USEFUL SUBROUTINES</h2>
<p>Load them: use Net::Frame::Layer qw(:subs);</p>
<dl> 
<dt><b>getHostIpv4Addr</b> (hostname)</dt> 
<dd>Resolves IPv4 address of specified hostname.</dd> 
<dt><b>getHostIpv4Addrs</b> (hostname)</dt> 
<dd>Same as above, but returns an array of IPv4 addresses.</dd> 
<dt><b>getHostIpv6Addr</b> (hostname)</dt> 
<dd>Resolves IPv6 address of specified hostname.</dd> 
<dt><b>inet6Aton</b> (IPv6 address)</dt> 
<dd>Takes IPv6 address and returns the network form.</dd> 
<dt><b>inet6Ntoa</b> (IPv6 network form)</dt> 
<dd>Takes IPv6 address in network format, and returns the IPv6 human form.</dd> 
<dt><b>inetAton</b> (IPv4 address)</dt> 
 
<dt><b>inetNtoa</b> (IPv4 network form)</dt> 
<dd>Same as for IPv6, but for IPv4 addresses.</dd> 
<dt><b>convertMac</b> (MAC network form)</dt> 
<dd>Takes a MAC address from network form, and returns the human form.</dd> 
<dt><b>getRandom16bitsInt</b></dt> 
 
<dt><b>getRandom32bitsInt</b></dt> 
<dd>Returns respectively a random 16 bits integer, and a random 32 bits integer.</dd> 
<dt><b>getRandomHighPort</b></dt> 
<dd>Returns a random high port (&gt; 1024).</dd> 
<dt><b>inetChecksum</b> (pseudo header format)</dt> 
<dd>Will take a frame in pseudo header format, and compute the INET checksum.</dd>
</dl> <h2>CONSTANTS</h2>
<p>Load them: use Net::Frame::Layer qw(:consts);</p>
<dl> 
<dt><b>NF_LAYER_NONE</b></dt> 
 
<dt><b>NF_LAYER_UNKNOWN</b></dt> 
 
<dt><b>NF_LAYER_NOT_AVAILABLE</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
