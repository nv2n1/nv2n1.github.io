---
title: "Net::AMQP::Protocol(3)"
name: "net-amqp-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp-protocol/"
description: "Net::AMQP::Protocol – Loading code of the AMQP spec"
---

<p>Net::AMQP::Protocol – Loading code of the AMQP spec</p> <h2>DESCRIPTION</h2>
<p>This class serves as a loader for the auto-generated classes of the protocol.</p> <h2>CLASS METHODS</h2> <h3>header</h3>
<p>Returns a binary string representing the header of any AMQP communications</p> <h3>load_xml_spec</h3>
<p>Pass in the XML filename. Reads in the AMQP XML specifications file, XML document node &lt;amqp&gt;, and generates subclasses of Net::AMQP::Protocol::Base for each frame type.</p>
<p>Names are normalized, as demonstrated by this example:</p>

<pre>  &lt;class name='basic'&gt;
    &lt;method name='consume-ok'&gt;
      &lt;field name='consumer tag'&gt;
    &lt;/method&gt;
  &lt;/class&gt;
</pre>
<p>creates the class Net::AMQP::Protocol::Basic::ConsumeOk with the field accessor consumer_tag(), allowing you to create a new object as such:</p>

<pre>  my $method = Net::AMQP::Protocol::Basic::ConsumeOk-&gt;new(
      consumer_tag =&gt; 'blah'
  );
  print $method-&gt;consumer_tag() . &quot;\n&quot;;
  if ($method-&gt;class_id == 60 &amp;&amp; $method-&gt;method_name == 21) {
    # do something
  }
</pre> <h3>full_docs_to_dir</h3>
<pre>  Net::AMQP::Protocol-&gt;full_docs_to_dir($dir, $format);
</pre>
<p>Using the dynamically generated classes, this will create 'pod' or 'pm' files in the target directory in the following format:</p>

<pre>  $dir/Net::AMQP::Protocol::Basic::Publish.pod
  (or with format 'pm')
  $dir/Net/AMQP/Protocol/Basic/Publish.pm
</pre>
<p>The directory will be created if it doesn't exist.</p> <h2>SEE ALSO</h2>
<p>Net::AMQP</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Eric Waters and XMission LLC (http://www.xmission.com/). All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Eric Waters &lt;ewaters@gmail.com&gt;</p>
