---
title: "Rex::Box::Docker(3)"
name: "rex-box-docker"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-box-docker/"
description: "Rex::Box::Docker – Rex/Boxes Docker Module"
---

<p>Rex::Box::Docker – Rex/Boxes Docker Module</p> <h2>DESCRIPTION</h2>
<p>This is a Rex/Boxes module to use Docker Images. You need to have dockerd installed.</p> <h2>EXAMPLES</h2>
<p>To use this module inside your Rexfile you can use the following commands.</p>

<pre> use Rex::Commands::Box;
 set box =&gt; &quot;Docker&quot;;
 task &quot;prepare_box&quot;, sub {
    box {
       my ($box) = @_;
       $box-&gt;name(&quot;mybox&quot;);
       $box-&gt;url(&quot;http://box.rexify.org/box/ubuntu-server-12.10-amd64.tar.gz&quot;);
       $box-&gt;url(&quot;debian:latest&quot;);
       $box-&gt;network(1 =&gt; {
          name =&gt; &quot;default&quot;,
       });
       $box-&gt;auth(
          user =&gt; &quot;root&quot;,
          password =&gt; &quot;box&quot;,
       );
       $box-&gt;setup(&quot;setup_task&quot;);
    };
 };
</pre>
<p>If you want to use a YAML file you can use the following template.</p>

<pre> type: Docker
 vms:
    vmone:
       url: debian:latest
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

<pre> my $box = Rex::Box::Docker-&gt;new(name =&gt; &quot;vmname&quot;);
</pre> <h3>memory($memory_size)</h3>
<p>Sets the memory of a VM in megabyte.</p> <h3>info</h3>
<p>Returns a hashRef of vm information.</p> <h3>ip</h3>
<p>This method return the ip of a vm on which the ssh daemon is listening.</p>
