---
title: "Net::AMQP::Frame(3)"
name: "net-amqp-frame"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp-frame/"
description: "Net::AMQP::Frame – AMQP wire-level Frame object"
---

<p>Net::AMQP::Frame – AMQP wire-level Frame object</p> <h2>CLASS METHODS</h2> <h3>new</h3>
<p>Takes an arbitrary list of key/value pairs and casts it into this class. Nothing special here.</p> <h3>factory</h3>
<pre>  Net::AMQP::Frame-&gt;factory(
    type_id =&gt; 1,
    channel =&gt; 1,
    payload =&gt; '',
  );
</pre>
<p>Will attempt to identify a Net::AMQP::Frame subclass for further parsing, and will croak on failure. Returns a Net::AMQP::Frame subclass object.</p> <h2>OBJECT METHODS</h2> <h3>Field accessors</h3>
<p>Each subclass extends these accessors, but they share in common the following:</p>
<dl> 
<dt><i>type_id</i></dt> 
 
<dt><i>channel</i></dt> 
 
<dt><i>size</i></dt> 
 
<dt><i>payload</i></dt> 

</dl> <h3>parse_payload</h3>
<p>Performs the parsing of the 'payload' binary data.</p> <h3>to_raw_payload</h3>
<p>Returns the binary data the represents this frame's payload.</p> <h3>to_raw_frame</h3>
<p>Returns a raw binary string representing this frame on the wire.</p> <h3>type_string</h3>
<p>Returns a string that uniquely represents this frame type, such as 'Method Basic.Consume', 'Header Basic' or 'Body'</p> <h2>SEE ALSO</h2>
<p>Net::AMQP</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Eric Waters and XMission LLC (http://www.xmission.com/). All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Eric Waters &lt;ewaters@gmail.com&gt;</p>
