---
title: "Net::AMQP::Common(3)"
name: "net-amqp-common"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amqp-common/"
description: "Net::AMQP::Common – A collection of exportable tools for AMQP (de)serialization"
---

<p>Net::AMQP::Common – A collection of exportable tools for AMQP (de)serialization</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::AMQP::Common qw(:all)</code></pre><h2>EXPORTABLE METHODS</h2>
<p>The following are available for exporting by name or by ':all'. All the 'pack_*' methods take a single argument and return a binary string. All the 'unpack_*' methods take a scalar ref and return a perl data structure of some type, consuming some data from the scalar ref.</p>
<dl> 
<dt><i>pack_octet</i></dt> 
 
<dt><i>unpack_octet</i></dt> 
 
<dt><i>pack_short_integer</i></dt> 
 
<dt><i>unpack_short_integer</i></dt> 
 
<dt><i>pack_long_integer</i></dt> 
 
<dt><i>unpack_long_integer</i></dt> 
 
<dt><i>pack_long_long_integer</i></dt> 
 
<dt><i>unpack_long_long_integer</i></dt> 
 
<dt><i>pack_unsigned_short_integer</i></dt> 
 
<dt><i>unpack_unsigned_short_integer</i></dt> 
 
<dt><i>pack_unsigned_long_integer</i></dt> 
 
<dt><i>unpack_unsigned_long_integer</i></dt> 
 
<dt><i>pack_unsigned_long_long_integer</i></dt> 
 
<dt><i>unpack_unsigned_long_long_integer</i></dt> 
 
<dt><i>pack_timestamp</i></dt> 
 
<dt><i>unpack_timestamp</i></dt> 
 
<dt><i>pack_boolean</i></dt> 
 
<dt><i>unpack_boolean</i></dt> 
 
<dt><i>pack_short_string</i></dt> 
 
<dt><i>unpack_short_string</i></dt> 
 
<dt><i>pack_field_table</i></dt> 
 
<dt><i>unpack_field_table</i></dt> 
 
<dt><i>pack_field_array</i></dt> 
<dd>Tables and arrays sometimes require explicit typing. See Net::AMQP::Value. Also, in tables and arrays booleans from the boolean module are sent as AMQP booleans.</dd> 
<dt><i>unpack_field_array</i></dt> 
 
<dt><i>%data_type_map</i><i></i></dt> 
<dd>A mapping of the XML spec's data type names to our names ('longstr' =&gt; 'long_string')</dd> 
<dt><i>show_ascii</i></dt> 
<dd>A helper routine that, given a binary string, returns a string of each byte represented by '\###', base 10 numbering.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::AMQP</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Eric Waters and XMission LLC (http://www.xmission.com/). All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>AUTHOR</h2>
<p>Eric Waters &lt;ewaters@gmail.com&gt;</p>
