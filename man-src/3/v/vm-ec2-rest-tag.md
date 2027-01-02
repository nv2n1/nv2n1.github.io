---
title: "VM::EC2::REST::tag(3)"
name: "vm-ec2-rest-tag"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-tag/"
description: "VM::EC2::REST::tag"
---

<h2>NAME VM::EC2::REST::tag - Create, delete and fetch resource tags</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>These methods allow you to create, delete and fetch resource tags. You may find that you rarely need to use these methods directly because every object produced by VM::EC2 supports a simple tag interface:</p>

<pre>  $object = $ec2-&gt;describe_volumes(-volume_id=&gt;'vol-12345'); # e.g.
  $tags = $object-&gt;tags();
  $name = $tags-&gt;{Name};
  $object-&gt;add_tags(Role =&gt; 'Web Server', Status=&gt;'development);
  $object-&gt;delete_tags(Name=&gt;undef);
</pre>
<p>See VM::EC2::Generic for a full description of the uniform object tagging interface.</p>
<p>These methods are most useful when creating and deleting tags for multiple resources simultaneously.</p>
<p>Implemented: <br/> CreateTags <br/> DeleteTags <br/> DescribeTags</p>
<p>Unimplemented: <br/> (none)</p> <h3>@t = $ec2-&gt;describe_tags(-filter=&gt;\%filters);</h3>
<p>Return a series of VM::EC2::Tag objects, each describing an AMI. A single optional -filter argument is allowed.</p>
<p>Available filters are: key, resource-id, resource-type and value. See http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeTags.html</p> <h3>$bool = $ec2-&gt;create_tags(-resource_id=&gt;\@ids,-tag=&gt;{key1=&gt;value1...})</h3>
<p>Tags the resource indicated by -resource_id with the tag(s) in in the hashref indicated by -tag. You may specify a single resource by passing a scalar resourceId to -resource_id, or multiple resources using an anonymous array. Returns a true value if tagging was successful.</p>
<p>The method name &quot;<b>add_tags()</b>&quot; is an alias for <b>create_tags()</b>.</p>
<p>You may find it more convenient to tag an object retrieved with any of the <b>describe()</b> methods using the built-in <b>add_tags()</b> method:</p>

<pre> @snap = $ec2-&gt;describe_snapshots(-filter=&gt;{status=&gt;'completed'});
 foreach (@snap) {$_-&gt;add_tags(ReadyToUse =&gt; 'true')}
</pre>
<p>but if there are many snapshots to tag simultaneously, this will be faster:</p>

<pre> @snap = $ec2-&gt;describe_snapshots(-filter=&gt;{status=&gt;'completed'});
 $ec2-&gt;add_tags(-resource_id=&gt;\@snap,-tag=&gt;{ReadyToUse=&gt;'true'});
</pre>
<p>Note that you can tag volumes, snapshots and images owned by other people. Only you will be able to see these tags.</p> <h3>$bool = $ec2-&gt;delete_tags(-resource_id=&gt;$id1,-tag=&gt;{key1=&gt;value1...})</h3>
<p>Delete the indicated tags from the indicated resource. Pass an arrayref to operate on several resources at once. The tag syntax is a bit tricky. Use a value of undef to delete the tag unconditionally:</p>

<pre> -tag =&gt; { Role =&gt; undef }    # deletes any Role tag
</pre>
<p>Any scalar value will cause the tag to be deleted only if its value exactly matches the specified value:</p>

<pre> -tag =&gt; { Role =&gt; 'Server' }  # only delete the Role tag
                               # if it currently has the value &quot;Server&quot;
</pre>
<p>An empty string value ('') will only delete the tag if its value is an empty string, which is probably not what you want.</p>
<p>Pass an array reference of tag names to delete each of the tag names unconditionally (same as passing a value of undef):</p>

<pre> $ec2-&gt;delete_tags(['Name','Role','Description']);
</pre>
<p>You may find it more convenient to delete tags from objects using their <b>delete_tags()</b> method:</p>

<pre> @snap = $ec2-&gt;describe_snapshots(-filter=&gt;{status=&gt;'completed'});
 foreach (@snap) {$_-&gt;delete_tags(Role =&gt; undef)}
</pre> <h3>@arguments = $ec2-&gt;tagcreate_parm(\%args)</h3> <h3>@arguments = $ec2-&gt;tagdelete_parm(\%args)</h3> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
