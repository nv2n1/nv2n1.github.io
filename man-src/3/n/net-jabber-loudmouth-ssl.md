---
title: "Net::Jabber::Loudmouth::SSL(3)"
name: "net-jabber-loudmouth-ssl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth-ssl/"
description: "Net::Jabber::Loudmouth::SSL – SSL handling for Net::Jabber::Loudmouth"
---

<p>Net::Jabber::Loudmouth::SSL – SSL handling for Net::Jabber::Loudmouth</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Net::Jabber::Loudmouth::SSL
</pre> <h2>METHODS</h2> <h3>ssl = Net::Jabber::Loudmouth::SSL-&gt;<b>new</b> ($ssl_cb, $user_data=undef, $expected_fingerprint=undef)</h3>
<ul> <li>$ssl_cb (scalar)</li> <li>$user_data (scalar)</li> <li>$expected_fingerprint (string)</li>
</ul> <h3>string = $ssl-&gt;<b>get_fingerprint</b></h3> <h3>boolean = Net::Jabber::Loudmouth::SSL-&gt;<b>is_supported</b></h3> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
