---
title: "HTTP::OAI::MemberMixin(3)"
name: "http-oai-membermixin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-membermixin/"
description: "HTTP::OAI::MemberMixin – Attribute utility methods"
---

<p>HTTP::OAI::MemberMixin – Attribute utility methods</p> <h2>DESCRIPTION</h2>
<p>Subclasses LWP::MemberMixin to provide attribute utility methods.</p> <h2>METHODS</h2>
<dl> 
<dt>$obj-&gt;_elem( FIELD [, VALUE ] )</dt> 
<dd>See &quot;_elem&quot; in LWP::MemberMixin.</dd> 
<dt>$obj-&gt;_multi( FIELD [, VALUE ] )</dt> 
<dd>Same as &quot;_elem&quot; but if you pass a non-ARRAY reference appends the given value(s). <p>In list context returns a list of all the items.</p> </dd>
</dl>
