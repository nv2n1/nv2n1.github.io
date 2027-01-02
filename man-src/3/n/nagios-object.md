---
title: "Nagios::Object(3)"
name: "nagios-object"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nagios-object/"
description: "Nagios::Object – Creates perl objects to represent Nagios objects"
---

<p>Nagios::Object – Creates perl objects to represent Nagios objects</p> <h2>DESCRIPTION</h2>
<p>This module contains the code for creating perl objects to represent any of the Nagios objects. All of the perl classes are auto-generated at compile-time, so it's pretty trivial to add new attributes or even entire objects. The following is a list of currently supported classes:</p>

<pre> Nagios::TimePeriod
 Nagios::Command
 Nagios::Contact
 Nagios::ContactGroup
 Nagios::Host
 Nagios::Service
 Nagios::HostGroup
 Nagios::ServiceEscalation
 Nagios::HostDependency
 Nagios::HostEscalation
 Nagios::HostGroupEscalation
 Nagios::ServiceDependency
 -- next two are for status.dat in Nagios 2.x
 Nagios::Info
 Nagios::Program
</pre> <h2>EXAMPLE</h2>
<pre> use Nagios::Object;
 my $generic_host = Nagios::Host-&gt;new(
    register                     =&gt; 0,
    parents                      =&gt; undef,
    check_command                =&gt; $some_command,
    max_check_attempts           =&gt; 3,
    checks_enabled               =&gt; 1,
    event_handler                =&gt; $some_command,
    event_handler_enabled        =&gt; 0,
    low_flap_threshold          =&gt; 0,
    high_flap_threshold         =&gt; 0,
    flap_detection_enabled       =&gt; 0,
    process_perf_data            =&gt; 1,
    retain_status_information    =&gt; 1,
    retain_nonstatus_information =&gt; 1,
    notification_interval        =&gt; $timeperiod,
    notification_options         =&gt; [qw(d u r)],
    notifications_enabled        =&gt; 1,
    stalking_options             =&gt; [qw(o d u)]
 );
 # this will automatically 'use' $generic_host
 my $localhost = $generic_host-&gt;new(
    host_name =&gt; &quot;localhost&quot;,
    alias     =&gt; &quot;Loopback&quot;,
    address   =&gt; &quot;127.0.0.1&quot;
 );
 my $hostname = $localhost-&gt;host_name();
 printf &quot;max check attempts for $hostname is %s.\n&quot;,
     $localhost-&gt;max_check_attempts;
 
 $localhost-&gt;set_event_handler(
     Nagios::Command-&gt;new(
         command_name =&gt; &quot;new_event_handler&quot;,
         command_line =&gt; &quot;/bin/true&quot;
     )
 );
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new object of one of the types listed above. <p>Calling <b>new()</b> on an existing object will use the LHS object as the template for the object being created. This is mainly useful for creating objects without involving Nagios::Object::Config (like in the test suite).</p>  <pre> Nagios::Host-&gt;new( ... );
    </pre> </dd> 
<dt><b>dump()</b></dt> 
<dd>Output a Nagios define { } block from an object. This is still EXPERIMENTAL, but may eventually be robust enough to use for a configuration GUI. Passing in a single true argument will tell it to flatten the object inheritance on dump.  <pre> print $object-&gt;dump();
 print $object-&gt;dump(1); # flatten
    </pre> </dd> 
<dt><b>name()</b></dt> 
<dd>This method is common to all classes created by this module. It should always return the textual name for an object. It is used internally by the Nagios::Object modules to allow polymorphism (which is what makes this module so compact). This is the only way to retrieve the name of a template, since they are identified by their &quot;name&quot; field.  <pre> my $svc_desc = $service-&gt;name;
 my $hostname = $host-&gt;name;
    </pre> <p>Which is just short for:</p>  <pre> my $svc_desc = $service-&gt;service_description;
 my $hostname = $service-&gt;host_name;
    </pre> </dd> 
<dt><b>register()</b></dt> 
<dd>Returns true/undef to indicate whether the calling object is registerable or not.  <pre> if ( $object-&gt;register ) { print $object-&gt;name, &quot; is registerable.&quot; }
    </pre> </dd> 
<dt><b>has_attribute()</b></dt> 
<dd>Returns true/undef to indicate whether the calling object has the attribute specified as the only argument.  <pre> # check to see if $object has attribute &quot;command_line&quot;
 die if ( !$object-&gt;has_attribute(&quot;command_line&quot;) );
    </pre> </dd> 
<dt><b>list_attributes()</b></dt> 
<dd>Returns a list of valid attributes for the calling object.  <pre> my @host_attributes = $host-&gt;list_attributes();
    </pre> </dd> 
<dt><b>attribute_type()</b></dt> 
<dd>Returns the type of data expected by the object's set_ method for the given attribute. For some fields like notification_options, it may return &quot;char_flag.&quot; <p>For &quot;name&quot; attributes, it will simply return whatever %setup_data contains.</p> <p>This method needs some TLC ...</p>  <pre> my $type = $host-&gt;attribute_type(&quot;notification_period&quot;);
    </pre> </dd> 
<dt><b>attribute_is_list()</b></dt> 
<dd>Returns true if the attribute is supposed to be a list (ARRAYREF).  <pre> if ( $object-&gt;attribute_is_list(&quot;members&quot;) ) {
    $object-&gt;set_members( [$member] );
 } else {
    $object-&gt;set_members( $member );
 }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Tobey &lt;tobeya@cpan.org&gt;</p>
<p>Thank you to the fine people of #perl on freenode.net for helping me with some hairy code and silly optimizations.</p> <h2>WARNINGS</h2>
<p>See AUTHOR.</p>
