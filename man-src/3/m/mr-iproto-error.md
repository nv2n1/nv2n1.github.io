---
title: "MR::IProto::Error(3)"
name: "mr-iproto-error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-error/"
description: "MR::IProto::Error – iproto error"
---

<p>MR::IProto::Error – iproto error</p> <h2>DESCRIPTION</h2>
<p>Instance of this class is returned instead of MR::IProto::Response if error was occurred.</p> <h2>PUBLIC ATTRIBUTES</h2>
<dl> 
<dt>error</dt> 
<dd>Error string.</dd> 
<dt>errno</dt> 
<dd>Integer value of $!.</dd> 
<dt>request</dt> 
<dd>Instance of MR::IProto::Request.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>is_error</dt> 
<dd>Always returns true.</dd> 
<dt>error_message</dt> 
<dd>Error message text.</dd>
</dl>
