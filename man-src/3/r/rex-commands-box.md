---
title: "Rex::Commands::Box(3)"
name: "rex-commands-box"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-box/"
description: "Rex::Commands::Box – Functions / Class to manage Virtual Machines"
---

<p>Rex::Commands::Box – Functions / Class to manage Virtual Machines</p> <h2>DESCRIPTION</h2>
<p>This is a Module to manage Virtual Machines or Cloud Instances in a simple way. Currently it supports Amazon, KVM and VirtualBox.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Box;
 set box =&gt; "VBox";
 group all_my_boxes =&gt; map { get_box($_-&gt;{name})-&gt;{ip} } list_boxes;
 task mytask =&gt; sub {
   box {
     my ($box) = @_;
     $box-&gt;name("boxname");
     $box-&gt;url("http://box.rexify.org/box/base-image.box");
     $box-&gt;network(1 =&gt; {
      type =&gt; "nat",
     });
     $box-&gt;network(1 =&gt; {
      type =&gt; "bridged",
      bridge =&gt; "eth0",
     });
     $box-&gt;forward_port(ssh =&gt; [2222, 22]);
     $box-&gt;share_folder(myhome =&gt; "/home/myuser");
     $box-&gt;auth(
      user =&gt; "root",
      password =&gt; "box",
     );
     $box-&gt;setup(qw/task_to_customize_box/);
   };
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>new(name =&gt; $box_name)</h3>
<p>Constructor if used in OO mode.</p>

<pre> my $box = Rex::Commands::Box-&gt;new(name =&gt; &quot;box_name&quot;);
</pre> <h3>box(sub {})</h3>
<p>With this function you can create a new Rex/Box. The first parameter of this function is the Box object. With this object you can define your box.</p>

<pre> box {
   my ($box) = @_;
   $box-&gt;name(&quot;boxname&quot;);
   $box-&gt;url(&quot;http://box.rexify.org/box/base-image.box&quot;);
   $box-&gt;network(1 =&gt; {
    type =&gt; &quot;nat&quot;,
   });
   $box-&gt;network(1 =&gt; {
    type =&gt; &quot;bridged&quot;,
    bridge =&gt; &quot;eth0&quot;,
   });
   $box-&gt;forward_port(ssh =&gt; [2222, 22]);
   $box-&gt;share_folder(myhome =&gt; &quot;/home/myuser&quot;);
   $box-&gt;auth(
    user =&gt; &quot;root&quot;,
    password =&gt; &quot;box&quot;,
   );
   $box-&gt;setup(qw/task_to_customize_box/);
 };
</pre> <h3>list_boxes</h3>
<p>This function returns an array of hashes containing all information that can be gathered from the hypervisor about the Rex/Box. This function doesn't start a Rex/Box.</p>

<pre> use Data::Dumper;
 task &quot;get_infos&quot;, sub {
   my @all_boxes = list_boxes;
   print Dumper(\@all_boxes);
 };
</pre> <h3>get_box($box_name)</h3>
<p>This function tries to gather all information of a Rex/Box. This function also starts a Rex/Box to gather all information of the running system.</p>

<pre> use Data::Dumper;
 task &quot;get_box_info&quot;, sub {
   my $data = get_box($box_name);
   print Dumper($data);
 };
</pre> <h3>boxes($action, @data)</h3>
<p>With this function you can control your boxes. Currently there are 3 actions.</p>
<dl> 
<dt>init</dt> 
<dd>This action can only be used if you're using a YAML file to describe your Rex/Boxes.  <pre> task &quot;prepare_boxes&quot;, sub {
   boxes &quot;init&quot;;
 };
    </pre> </dd> 
<dt>start</dt> 
<dd>This action start one or more Rex/Boxes.  <pre> task &quot;start_boxes&quot;, sub {
   boxes &quot;start&quot;, &quot;box1&quot;, &quot;box2&quot;;
 };
    </pre> </dd> 
<dt>stop</dt> 
<dd>This action stop one or more Rex/Boxes.  <pre> task &quot;stop_boxes&quot;, sub {
   boxes &quot;stop&quot;, &quot;box1&quot;, &quot;box2&quot;;
 };
    </pre> </dd>
</dl>
