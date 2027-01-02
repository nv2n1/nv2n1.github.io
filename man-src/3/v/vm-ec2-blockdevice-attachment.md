---
title: "VM::EC2::BlockDevice::Attachment(3)"
name: "vm-ec2-blockdevice-attachment"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-blockdevice-attachment/"
description: "VM::EC2::BlockDevice::Attachment – Object describing the attachment of an EBS volume to an instance"
---

<p>VM::EC2::BlockDevice::Attachment – Object describing the attachment of an EBS volume to an instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2         = VM::EC2-&gt;new(...);
  $volume      = $ec2-&gt;describe_volumes(-volume_id=&gt;'vol-12345');
  $attachment  = $ec2-&gt;attachment;
  $volId       = $attachment-&gt;volumeId;
  $device      = $attachment-&gt;device;
  $instanceId  = $attachment-&gt;instanceId;
  $status      = $attachment-&gt;status;
  $time        = $attachment-&gt;attachTime;
  $delete      = $attachment-&gt;deleteOnTermination;
  $attachment-&gt;deleteOnTermination(1); # change delete flag</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the attachment of an Amazon EBS volume to an instance. It is returned by VM::EC2::Volume-&gt;<b>attachment()</b>.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> volumeId         -- ID of the volume.
 instanceId       -- ID of the instance
 status           -- Attachment state, one of &quot;attaching&quot;, &quot;attached&quot;,
                     &quot;detaching&quot;, &quot;detached&quot;.
 attachTime       -- Timestamp for when volume was attached
 deleteOnTermination -- True if the EBS volume will be deleted when its
                     attached instance terminates. Note that this is a
                     Perl true, and not the string &quot;true&quot;.
</pre>
<p>The deleteOnTermination method is slightly more sophisticated than the result from the standard AWS API because it returns the CURRENT deleteOnTermination flag for the attachment, which might have been changed by VM::EC2-&gt;<b>modify_instance_attributes()</b>. You may also change the deleteOnTermination state by passing a boolean argument to the method:</p>

<pre>  $attachment-&gt;deleteOnTermination(1);
</pre>
<p>In addition, this class provides several convenience functions:</p> <h3>$instance = $attachment-&gt;instance</h3>
<p>Returns the VM::EC2::Instance corresponding to this attachment.</p> <h3>$volume = $attachment-&gt;volume</h3>
<p>Returns the VM::EC2::Volume object corresponding to this attachment.</p> <h3>$device = $attachment-&gt;deviceName</h3>
<p>Alias for <b>device()</b> to be compatible with VM::EC2::BlockDevice::Mapping call.</p> <h3>$result = $attachment-&gt;deleteOnTermination($boolean)</h3>
<p>Change the deleteOnTermination flag on this attachment.</p> <h3>$status = $attachment-&gt;current_status</h3>
<p>Refreshes the information in the object and returns <b>status()</b>.</p> <h3>$attachment-&gt;refresh</h3>
<p>Calls AWS to refresh the attachment information.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate into a string of the format &quot;volumeId=&gt;instanceId&quot;.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Volume</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
