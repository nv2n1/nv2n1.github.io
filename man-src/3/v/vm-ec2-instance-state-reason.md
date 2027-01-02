---
title: "VM::EC2::Instance::State::Reason(3)"
name: "vm-ec2-instance-state-reason"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-state-reason/"
description: "VM::EC2::State::Reason – Object describing the reason for an EC2 instance state change"
---

<p>VM::EC2::State::Reason – Object describing the reason for an EC2 instance state change</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instances(-instance_id=&gt;'i-12345');
  $reason   = $instance-&gt;reason;
  $code     = $reason-&gt;code;
  $message  = $reason-&gt;message;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the reason that an Amazon EC2 instance underwent a state change. It is returned by calling the <b>reason()</b> method of VM::EC2::Instance.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> code           -- The state change reason code.
 message        -- The state change reason method.
</pre>
<p>The following table lists the codes and messages (source: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-ItemType-StateReasonType.html):</p>

<pre>   Code                                         Message
   ----                                         -------
 Server.SpotInstanceTermination       A Spot Instance was terminated due 
                                      to an increase in the market price.
 Server.InternalError                 An internal error occurred during 
                                      instance launch, resulting in termination.
 Server.InsufficientInstanceCapacity  There was insufficient instance capacity 
                                      to satisfy the launch request.
 Client.InternalError                 A client error caused the instance to 
                                      terminate on launch.
 Client.InstanceInitiatedShutdown     The instance initiated shutdown by a shutdown -h 
                                      command issued from inside the instance.
 Client.UserInitiatedShutdown         The instance was shutdown by a user via an 
                                      API call.
 Client.VolumeLimitExceeded           The volume limit was exceeded.
 Client.InvalidSnapshot.NotFound      The specified snapshot was not found.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the message.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::State VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
