---
title: "Mail::MtPolicyd::AddressList(3)"
name: "mail-mtpolicyd-addresslist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-addresslist/"
description: "Mail::MtPolicyd::AddressList – a class for IP address lists"
---

<p>Mail::MtPolicyd::AddressList – a class for IP address lists</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>Attributes</h2> <h3>list</h3>
<p>Contains an ArrayRef of NetAddr::IP which holds the all entries of this object.</p> <h2>Methods</h2> <h3>add</h3>
<p>Add a list of NetAddr::IP objects to the list.</p> <h3>is_empty</h3>
<p>Returns a true value when empty.</p> <h3>count</h3>
<p>Returns the number of entries.</p> <h3>add_localhost</h3>
<p>Add localhost addresses to list.</p> <h3>add_string</h3>
<p>Takes a list of IP address strings.</p>
<p>The strings itself can contain a list of comma/space separated addresses.</p>
<p>Then a list of NetAddr::IP objects is created and pushed to the list.</p> <h3>match</h3>
<p>Returns true if the give NetAddr::IP object matches an entry of the list.</p> <h3>match_string</h3>
<p>Same as <b>match()</b>, but takes an string instead of NetAddr::IP object.</p> <h3>as_string</h3>
<p>Returns a comma separated string with all addresses.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
