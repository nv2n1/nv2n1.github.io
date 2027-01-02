---
title: "VM::EC2::NetworkInterface::Attachment(3)"
name: "vm-ec2-networkinterface-attachment"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-networkinterface-attachment/"
description: "VM::EC2::NetworkInterface::Attachment – Object representing attachment of a network interface to an instance"
---

<p>VM::EC2::NetworkInterface::Attachment -- Object representing attachment of a network interface to an instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  my $ec2 = VM::EC2-&gt;new(...);
  my $instance = $ec2-&gt;describe_instances('i-123456');
  my @interfaces = $instance-&gt;network_interfaces();
  for my $i (@interfaces) {
     my $attachment = $i-&gt;attachment;
     my $att_id      = $attachment-&gt;attachmentId;
     my $ins_id      = $attachment-&gt;instanceId;
     my $instance    = $attachment-&gt;instance;
     my $device      = $attachment-&gt;device;
     my $status      = $attachment-&gt;status;
     my $time        = $attachment-&gt;attachmentTime;
     my $delete      = $attachment-&gt;deleteOnTermination;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object describes the attachment of a elastic network interface (ENI) to an instance, and allows you to manipulate the attachment.</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> attachmentId          -- ID of the attachment
 instanceId            -- ID of the instance
 instanceOwnerId       -- ID of the owner of the instance
 deviceIndex           -- Ethernet device number, e.g. &quot;0&quot; for eth0
 status                -- Always &quot;attached&quot;; see below.
 attachmentTime        -- Time this ENI was attached to the instance, as a DateTime
 deleteOnTermination   -- If true, this ENI will be deleted when the instance terminates.
</pre>
<p>Amazon does not document the network interface attachment object well, and many of these fields are inferred by inspection of EC2 REST responses. In particular, the status field always seems to be &quot;attached&quot;, but there may be another state, such as &quot;pending&quot;, which is too short lived to be apparent.</p>
<p>In addition, this object supports the following convenience methods:</p>

<pre> instance    -- The VM::EC2::Instance to which the ENI is attached.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the attachmentId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
