---
title: "Rex::Box::Amazon(3)"
name: "rex-box-amazon"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-box-amazon/"
description: "Rex::Box::Amazon – Rex/Boxes Amazon Module"
---

<p>Rex::Box::Amazon – Rex/Boxes Amazon Module</p> <h2>DESCRIPTION</h2>
<p>This is a Rex/Boxes module to use Amazon EC2.</p> <h2>EXAMPLES</h2>
<p>To use this module inside your Rexfile you can use the following commands.</p>

<pre> use Rex::Commands::Box;
 set box =&gt; &quot;Amazon&quot;, {
   access_key =&gt; &quot;your-access-key&quot;,
   private_access_key =&gt; &quot;your-private-access-key&quot;,
   region =&gt; &quot;ec2.eu-west-1.amazonaws.com&quot;,
   zone =&gt; &quot;eu-west-1a&quot;,
   authkey =&gt; &quot;default&quot;,
 };
 task &quot;prepare_box&quot;, sub {
   box {
     my ($box) = @_;
     $box-&gt;name(&quot;mybox&quot;);
     $box-&gt;ami(&quot;ami-c1aaabb5&quot;);
     $box-&gt;type(&quot;m1.large&quot;);
     $box-&gt;security_group(&quot;default&quot;);
     $box-&gt;auth(
       user =&gt; &quot;root&quot;,
       password =&gt; &quot;box&quot;,
     );
     $box-&gt;setup(&quot;setup_task&quot;);
   };
 };
</pre>
<p>If you want to use a YAML file you can use the following template.</p>

<pre> type: Amazon
 amazon:
   access_key: your-access-key
   private_access_key: your-private-access-key
   region: ec2.eu-west-1.amazonaws.com
   zone: eu-west-1a
   auth_key: default
 vms:
   vmone:
     ami: ami-c1aaabb5
     type: m1.large
     security_group: default
     setup: setup_task
</pre>
<p>And then you can use it the following way in your Rexfile.</p>

<pre> use Rex::Commands::Box init_file =&gt; &quot;file.yml&quot;;
 task &quot;prepare_vms&quot;, sub {
   boxes &quot;init&quot;;
 };
</pre> <h2>METHODS</h2>
<p>See also the Methods of Rex::Box::Base. This module inherits all methods of it.</p> <h3>new(name =&gt; $vmname)</h3>
<p>Constructor if used in OO mode.</p>

<pre> my $box = Rex::Box::VBox-&gt;new(name =&gt; &quot;vmname&quot;);
</pre> <h3>ami($ami_id)</h3>
<p>Set the AMI ID for the box.</p> <h3>type($type)</h3>
<p>Set the type of the Instance. For example &quot;m1.large&quot;.</p> <h3>security_group($sec_group)</h3>
<p>Set the Amazon security group for this Instance.</p> <h3>forward_port(%option)</h3>
<p>Not available for Amazon Boxes.</p> <h3>share_folder(%option)</h3>
<p>Not available for Amazon Boxes.</p> <h3>info</h3>
<p>Returns a hashRef of vm information.</p>
