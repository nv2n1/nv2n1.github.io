---
title: "Transmission::AttributeRole(3)"
name: "transmission-attributerole"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transmission-attributerole/"
description: "Transmission::AttributeRole – For Torrent and Client"
---

<p>Transmission::AttributeRole – For Torrent and Client</p> <h2>DESCRIPTION</h2>
<p>This role is used by Transmission::Client and Transmission::Torrent. It requires the consuming class to provide the method &quot;read_all()&quot;.</p> <h2>ATTRIBUTES</h2> <h3>client</h3>
<pre> $obj = $self-&gt;client;
</pre>
<p>Returns a Transmission::Client object.</p> <h3>lazy_write</h3>
<pre> $bool = $self-&gt;lazy_write;
 $self-&gt;lazy_write($bool);
</pre>
<p>Will prevent writeable attributes from sending a request to Transmission. &quot;<b>write_all()</b>&quot; can then later be used to sync data.</p> <h3>eager_read</h3>
<pre> $bool = $self-&gt;eager_read;
</pre>
<p>Setting this attribute in constructor forces &quot;<b>read_all()</b>&quot; to be called. This will again populate all (or most) attributes right after the object is constructed (if Transmission answers the request).</p>  <h2>AUTHOR</h2>
<p>See Transmission::Client</p>
