---
title: "Rex::Box::VBox(3)"
name: "rex-box-vbox"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-box-vbox/"
description: "Rex::Box::VBox – Rex/Boxes VirtualBox Module"
---

<p>Rex::Box::VBox – Rex/Boxes VirtualBox Module</p> <h2>DESCRIPTION</h2>
<p>This is a Rex/Boxes module to use VirtualBox VMs.</p> <h2>EXAMPLES</h2>
<p>To use this module inside your Rexfile you can use the following commands.</p>

<pre> use Rex::Commands::Box;
 set box =&gt; &quot;VBox&quot;;
 task &quot;prepare_box&quot;, sub {
   box {
     my ($box) = @_;
     $box-&gt;name(&quot;mybox&quot;);
     $box-&gt;url(&quot;http://box.rexify.org/box/ubuntu-server-12.10-amd64.ova&quot;);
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
     $box-&gt;setup(&quot;setup_task&quot;);
   };
 };
</pre>
<p>If you want to use a YAML file you can use the following template.</p>

<pre> type: VBox
 vms:
   vmone:
     url: http://box.rexify.org/box/ubuntu-server-12.10-amd64.ova
     forward_port:
       ssh:
         - 2222
         - 22
     share_folder:
       myhome: /home/myhome
     setup: setup_task
</pre>
<p>And then you can use it the following way in your Rexfile.</p>

<pre> use Rex::Commands::Box init_file =&gt; &quot;file.yml&quot;;
 task &quot;prepare_vms&quot;, sub {
   boxes &quot;init&quot;;
 };
</pre> <h2>HEADLESS MODE</h2>
<p>It is also possible to run VirtualBox in headless mode. This only works on Linux and MacOS. If you want to do this you can use the following option at the top of your <i>Rexfile</i>.</p>

<pre> set box_options =&gt; { headless =&gt; TRUE };
</pre> <h2>METHODS</h2>
<p>See also the Methods of Rex::Box::Base. This module inherits all methods of it.</p> <h3>new(name =&gt; $vmname)</h3>
<p>Constructor if used in OO mode.</p>

<pre> my $box = Rex::Box::VBox-&gt;new(name =&gt; &quot;vmname&quot;);
</pre> <h3>share_folder(%option)</h3>
<p>Creates a shared folder inside the VM with the content from a folder from the Host machine. This only works with VirtualBox.</p>

<pre> $box-&gt;share_folder(
   name =&gt; &quot;/path/on/host&quot;,
   name2 =&gt; &quot;/path_2/on/host&quot;,
 );
</pre> <h3>info</h3>
<p>Returns a hashRef of vm information.</p> <h3>ip</h3>
<p>This method return the ip of a vm on which the ssh daemon is listening.</p>
