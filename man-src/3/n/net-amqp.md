---
title: "Net::AMQP(3)"
name: "net-amqp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp/"
description: "Net::AMQP – Advanced Message Queue Protocol (de)serialization and representation"
---

<p>Net::AMQP – Advanced Message Queue Protocol (de)serialization and representation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::AMQP;
  Net::AMQP::Protocol-&gt;load_xml_spec('amqp0-8.xml');
  ...
  my @frames = Net::AMQP-&gt;parse_raw_frames(\$input);
  
  ...
  foreach my $frame (@frames) {
      if ($frame-&gt;can('method_frame') &amp;&amp; $frame-&gt;method_frame-&gt;isa('Net::AMQP::Protocol::Connection::Start')) {
          my $output = Net::AMQP::Frame::Method-&gt;new(
              channel =&gt; 0,
              method_frame =&gt; Net::AMQP::Protocol::Connection::StartOk-&gt;new(
                  client_properties =&gt; { ... },
                  mechanism         =&gt; 'AMQPLAIN',
                  locale            =&gt; 'en_US',
                  response          =&gt; {
                      LOGIN    =&gt; 'guest',
                      PASSWORD =&gt; 'guest',
                  },
              ),
          );
          print OUT $output-&gt;to_raw_frame();
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the frame (de)serialization and representation of the Advanced Message Queue Protocol (http://www.amqp.org/). It is to be used in conjunction with client or server software that does the actual TCP/IP communication.</p> <h2>CLASS METHODS</h2> <h3>parse_raw_frames</h3>
<pre>  Net::AMQP-&gt;parse_raw_frames(\$binary_payload)
</pre>
<p>Given a scalar reference to a binary string, return a list of Net::AMQP::Frame objects, consuming the data in the string. Croaks on invalid input.</p> <h2>SEE ALSO</h2>
<p>Net::AMQP::Value, Net::RabbitMQ, AnyEvent::RabbitMQ, Net::RabbitFoot, POE::Component::Client::AMQP</p> <h2>AMQP VERSIONS</h2>
<p>AMQP 0-8 is fully supported.</p>
<p>AMQP 0-9, 0-9-1, and 0-10 are usably supported. There are interoperability issues with table encodings because the standard disagrees with the dialects of major implementations (RabbitMQ and Qpid). For now, Net::AMQP limits itself to universally agreed table elements. See &lt;http://www.rabbitmq.com/amqp-0-9-1-errata.html&gt; for details.</p>
<p>AMQP 1.0 has not been tested.</p> <h2>TODO</h2>
<p>Address the dialect problem, either via modified spec files that completely control the wire protocol, or by programmatic request. The former has precedent (viz &quot;qpid.amqp0-8.xml&quot; in spec), but could cause a combinatorial explosion as more brokers and versions are added. The latter adds interface complexity.</p> <h2>QUOTES</h2>
<p>&quot;All problems in computer science can be solved by another level of indirection.&quot; -- David Wheeler's observation</p>
<p>&quot;...except for the problem of too many layers of indirection.&quot; -- Kevlin Henney's corollary</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Eric Waters and XMission LLC (http://www.xmission.com/). Copyright (c) 2012, 2013 Chip Salzenberg and Topsy Labs (http://labs.topsy.com/). All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Eric Waters &lt;ewaters@gmail.com&gt;</p>
