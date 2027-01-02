---
title: "MR::IProto::Request(3)"
name: "mr-iproto-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-request/"
description: "MR::IProto::Request – request message"
---

<p>MR::IProto::Request – request message</p> <h2>DESCRIPTION</h2>
<p>Base class for all request messages.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>key</dt> 
<dd>Returns key value. You must reimplement this method in your subclass to use this feature.</dd> 
<dt>retry</dt> 
<dd>If request retry is allowed.</dd>
</dl> <h2>PROTECTED METHODS</h2>
<dl> 
<dt>key_attr</dt> 
<dd>Class method which must return name of key attribute.</dd> 
<dt>_build_data</dt> 
<dd>You <b>must</b> implement this method in you subclass to pack your object. Returns packed data.</dd>
</dl>
