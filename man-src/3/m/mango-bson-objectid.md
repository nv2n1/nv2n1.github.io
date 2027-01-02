---
title: "Mango::BSON::ObjectID(3)"
name: "mango-bson-objectid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bson-objectid/"
description: "Mango::BSON::ObjectID – Object ID type"
---

<p>Mango::BSON::ObjectID – Object ID type</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::BSON::ObjectID;
  my $oid = Mango::BSON::ObjectID-&gt;new('1a2b3c4e5f60718293a4b5c6');
  say $oid-&gt;to_epoch;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::BSON::ObjectID is a container for the BSON object id type used by Mango::BSON.</p> <h2>METHODS</h2>
<p>Mango::BSON::ObjectID inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>from_epoch</h3>
<pre>  my $oid = $oid-&gt;from_epoch(1359840145);
</pre>
<p>Generate new object id with specific epoch time.</p> <h3>new</h3>
<pre>  my $oid = Mango::BSON::ObjectID-&gt;new;
  my $oid = Mango::BSON::ObjectID-&gt;new('1a2b3c4e5f60718293a4b5c6');
</pre>
<p>Construct a new Mango::BSON::ObjectID object.</p> <h3>to_bytes</h3>
<pre>  my $bytes = $oid-&gt;to_bytes;
</pre>
<p>Object id in binary form.</p> <h3>to_epoch</h3>
<pre>  my $epoch = $oid-&gt;to_epoch;
</pre>
<p>Extract epoch seconds from object id.</p> <h3>to_string</h3>
<pre>  my $str = $oid-&gt;to_string;
</pre>
<p>Stringify object id.</p> <h2>OPERATORS</h2>
<p>Mango::BSON::ObjectID overloads the following operators.</p> <h3>bool</h3>
<pre>  my $bool = !!$oid;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$oid&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
