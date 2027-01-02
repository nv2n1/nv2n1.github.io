---
title: "VM::EC2::Instance::State::Change(3)"
name: "vm-ec2-instance-state-change"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-state-change/"
description: "VM::EC2::Instance::State::Change – Represent an EC2 instance's change in state."
---

<p>VM::EC2::Instance::State::Change – Represent an EC2 instance's change in state.</p> <h2>SYNOPSIS</h2>
<pre><code>     # find all stopped instances
    @instances = $ec2-&gt;describe_instances(-filter=&gt;{'instance-state-name'=&gt;'stopped'});
    # start them
    @state_change = $ec2-&gt;start_instances(@instances)
 
    foreach my $sc (@state_change) {
        my $instanceId    = $sc-&gt;instanceId;
        my $currentState  = $sc-&gt;currentState;
        my $previousState = $sc-&gt;previousState;
    }
    # poll till the first instance is running
    sleep 2 until $state_change[0]-&gt;current_status eq 'running';</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a state change in an Amazon EC2 instance. It is returned by VM::EC2 <b>start_instances()</b>, <b>stop_instances()</b>, <b>terminate_instances()</b>, <b>reboot_instances()</b> and the corresponding VM::EC2::Instance methods. In addition, this object is returned by calls to VM::EC2::Instance-&gt;<b>instanceState()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceId      -- The instanceId.
 currentState    -- The instanceId's current state AT THE TIME
                     THE STATECHANGE OBJECT WAS CREATED. One of
                     &quot;terminated&quot;, &quot;running&quot;, &quot;stopped&quot;, &quot;stopping&quot;,
                     &quot;shutting-down&quot;.
 previousState   -- The instanceID's previous state AT THE TIME
                     THE STATECHANGE OBJECT WAS CREATED.
</pre>
<p>Note that currentState and previousState return a VM::EC2::Instance::State object, which provides both string-readable forms and numeric codes representing the state.</p>
<p>In addition, the method provides the following convenience method:</p> <h3>$state = $state_change-&gt;<b>current_status()</b></h3>
<p>This method returns the current state of the instance. This is the correct method to call if you are interested in knowing what the instance is doing right now.</p> <h3>STRING OVERLOADING</h3>
<p>In a string context, the method will return the string representation of currentState.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::State VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
