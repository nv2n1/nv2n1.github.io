---
title: "Net::AMQP::Protocol::Base(3)"
name: "net-amqp-protocol-base"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp-protocol-base/"
description: "Net::AMQP::Protocol::Base – Base class of auto-generated protocol classes"
---

<p>Net::AMQP::Protocol::Base – Base class of auto-generated protocol classes</p> <h2>DESCRIPTION</h2>
<p>See &quot;load_xml_spec&quot; in Net::AMQP::Protocol for how subclasses to this class are auto-generated.</p> <h2>CLASS METHODS</h2> <h3>class_id</h3>
<p>The class id from the specficiation.</p> <h3>method_id</h3>
<p>The method id from the specification. In the case of a content &lt;class&gt; (such as Basic, File or Stream), method_id is 0 for the virtual ContentHeader method. This allows you to create a Header frame in much the same way you create a Method frame, but with the virtual method 'ContentHeader'. For example:</p>

<pre>  my $header_frame = Net::AMQP::Protocol::Basic::ContentHeader-&gt;new(
    content_type =&gt; 'text/html'
  );
  print $header_frame-&gt;method_id(); # prints '0'
</pre> <h3>frame_arguments</h3>
<p>Contains an ordered arrayref of the fields that comprise a frame for this method. For example:</p>

<pre>  Net::AMQP::Protocol::Channel::Open-&gt;frame_arguments([
      out_of_band =&gt; 'short_string'
  ]);
</pre>
<p>This is used by the Net::AMQP::Frame subclasses to (de)serialize raw binary data. Each of these fields are also an accessor for the class objects.</p> <h3>class_spec</h3>
<p>Contains the hashref that the load_xml_spec() call generated for this class.</p> <h3>method_spec</h3>
<p>Same as above, but for this method.</p> <h2>OBJECT METHODS</h2> <h3>frame_wrap</h3>
<p>Returns a Net::AMQP::Frame subclass object that wraps the given object, if possible.</p> <h2>SEE ALSO</h2>
<p>Net::AMQP::Protocol</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Eric Waters and XMission LLC (http://www.xmission.com/). All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Eric Waters &lt;ewaters@gmail.com&gt;</p>
