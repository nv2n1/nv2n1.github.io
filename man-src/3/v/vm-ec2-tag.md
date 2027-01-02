---
title: "VM::EC2::Tag(3)"
name: "vm-ec2-tag"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-tag/"
description: "VM::EC2::Tag – Object describing a tagged Amazon EC2 resource"
---

<p>VM::EC2::Tag -- Object describing a tagged Amazon EC2 resource</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @tags = $ec2-&gt;describe_tags(-filter=&gt; {'resource-type'=&gt;'volume'});
  for my $t (@tags) {
     $id    = $t-&gt;resourceId;
     $type  = $t-&gt;resourceType;
     $key   = $t-&gt;key;
     $value = $t-&gt;value;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe an Amazon EC2 tag. Each object contains information about the resource it is tagging, the tag key, and the tag value. Tags are returned by the VM::EC2-&gt;<b>describe_tags()</b> method.</p>
<p>In most cases you will not want to work with this object directly, but instead read tags by calling a resource object's <b>tags()</b> method, which returns a hash of key value pairs, or specify particular tag values as one of the filters in a describe_*() call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> resourceId    -- The ID of the resource being tagged.
 resourceType  -- The type of the resource being tagged e.g. &quot;image&quot;
 key           -- The tag key.
 value         -- The tag value.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the resourceId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
