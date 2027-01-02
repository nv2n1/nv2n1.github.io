---
title: "MR::IProto::Response(3)"
name: "mr-iproto-response"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-response/"
description: "MR::IProto::Response – response message"
---

<p>MR::IProto::Response – response message</p> <h2>DESCRIPTION</h2>
<p>Base class for all response messages.</p> <h2>PUBLIC ATTRIBUTES</h2>
<dl> 
<dt>request</dt> 
<dd>Instance of MR::IProto::Request.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>retry</dt> 
<dd>Is request retry must be done.</dd>
</dl> <h2>PROTECTED METHODS</h2>
<dl> 
<dt>BUILDARGS( %args | \%args | $data )</dt> 
<dd>If $data is passed as argument then it unpacked and object is created based on information contained in it. <p>See &quot;BUILDARGS&quot; in Mouse::Manual::Construction for more information.</p> </dd> 
<dt>_parse_data( $data )</dt> 
<dd>You <b>must</b> implement this method in you subclass to unpack your object. Returns hashref of attributes which will be passed to constructor.</dd>
</dl>
