---
title: "Net::Jabber::Loudmouth::MessageNode(3)"
name: "net-jabber-loudmouth-messagenode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth-messagenode/"
description: "Net::Jabber::Loudmouth::MessageNode – Jabber message node"
---

<p>Net::Jabber::Loudmouth::MessageNode – Jabber message node</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Net::Jabber::Loudmouth::MessageNode
</pre> <h2>METHODS</h2> <h3>messagenode = $node-&gt;<b>add_child</b> ($name, $value=undef)</h3>
<ul> <li>$name (string)</li> <li>$value (string)</li>
</ul> <h3>string = $node-&gt;<b>get_attribute</b> ($name)</h3>
<dl> 
<dt>•</dt> 
<dd>$name (string)</dd>
</dl> <h3>$node-&gt;<b>set_attribute</b> ($name, $value)</h3>
<ul> <li>$name (string)</li> <li>$value (string)</li>
</ul> <h3>$node-&gt;<b>set_attributes</b> (...)</h3>
<dl> 
<dt>•</dt> 
<dd>... (list)</dd>
</dl> <h3>messagenode = $node-&gt;<b>get_child_by_name</b> ($child_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$child_name (string)</dd>
</dl> <h3>messagenode = $node-&gt;<b>get_child</b></h3> <h3>messagenode = $node-&gt;<b>find_child</b> ($child_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$child_name (string)</dd>
</dl> <h3>string = $node-&gt;<b>get_name</b></h3> <h3>$node-&gt;<b>set_name</b> ($name)</h3>
<dl> 
<dt>•</dt> 
<dd>$name (string)</dd>
</dl> <h3>messagenode = $node-&gt;<b>get_next</b></h3> <h3>messagenode = $node-&gt;<b>get_parent</b></h3> <h3>messagenode = $node-&gt;<b>get_prev</b></h3> <h3>boolean = $node-&gt;<b>get_raw_mode</b></h3> <h3>$node-&gt;<b>set_raw_mode</b> ($raw_mode)</h3>
<dl> 
<dt>•</dt> 
<dd>$raw_mode (boolean)</dd>
</dl> <h3>string = $node-&gt;<b>to_string</b></h3> <h3>string = $node-&gt;<b>get_value</b></h3> <h3>$node-&gt;<b>set_value</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (string)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
