---
title: "JSON::RPC::Legacy::Procedure(3)"
name: "json-rpc-legacy-procedure"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy-procedure/"
description: "JSON::RPC::Legacy::Procedure – JSON-RPC Service attributes"
---

<p>JSON::RPC::Legacy::Procedure – JSON-RPC Service attributes</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp;
 
 use base ('JSON::RPC::Legacy::Procedure');
 
 sub sum : Public {
     my ($s, @arg) = @_;
     return $arg[0] + $arg[1];
 }
 
 # or 
 
 sub sum : Public(a, b) {
     my ($s, $obj) = @_;
     return $obj-&gt;{a} + $obj-&gt;{b};
 }
 
 # or 
 
 sub sum : Number(a:num, b:num) {
     my ($s, $obj) = @_;
     return $obj-&gt;{a} + $obj-&gt;{b};
 }
 
 # private method can't be called by clients
 
 sub _foobar : Private {
     # ...
 }</code></pre><h2>DESCRIPTION</h2>
<p>Using this module, you can write a subroutine with a special attribute.</p>
<p>Currently, in below attributes, only Public and Private are available. Others are same as Public.</p>
<dl> 
<dt>Public</dt> 
<dd>Means that a client can call this procedure.</dd> 
<dt>Private</dt> 
<dd>Means that a client can't call this procedure.</dd> 
<dt>Arr</dt> 
<dd>Means that its return values is an array object.</dd> 
<dt>Obj</dt> 
<dd>Means that its return values is a member object.</dd> 
<dt>Bit</dt> 
 
<dt>Bool</dt> 
<dd>Means that a return values is a &quot;true&quot; or &quot;false&quot;.</dd> 
<dt>Num</dt> 
<dd>Means that its return values is a number.</dd> 
<dt>Str</dt> 
<dd>Means that its return values is a string.</dd> 
<dt>Nil</dt> 
 
<dt>None</dt> 
<dd>Means that its return values is a &quot;null&quot;.</dd>
</dl> <h2>TODO</h2>
<dl> 
<dt>Auto Service Description</dt> 
 
<dt>Type check</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
