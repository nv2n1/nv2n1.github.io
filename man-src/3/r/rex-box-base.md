---
title: "Rex::Box::Base(3)"
name: "rex-box-base"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-box-base/"
description: "Rex::Box::Base – Rex/Boxes Base Module"
---

<p>Rex::Box::Base – Rex/Boxes Base Module</p> <h2>DESCRIPTION</h2>
<p>This is a Rex/Boxes base module.</p> <h2>METHODS</h2>
<p>These methods are shared across all other Rex::Box modules.</p> <h3>info</h3>
<p>Returns a hashRef of vm information.</p> <h3>name($vmname)</h3>
<p>Sets the name of the virtual machine.</p> <h3>setup(@tasks)</h3>
<p>Sets the tasks that should be executed as soon as the VM is available through SSH.</p> <h3>storage('path/to/vm/disk')</h3>
<p>Sets the disk path of the virtual machine. Works only on KVM</p> <h3><b>import_vm()</b></h3>
<p>This method must be overwritten by the implementing class.</p> <h3><b>stop()</b></h3>
<p>Stops the VM.</p> <h3><b>destroy()</b></h3>
<p>Destroy the VM.</p> <h3><b>start()</b></h3>
<p>Starts the VM.</p> <h3><b>ip()</b></h3>
<p>Return the ip:port to which rex will connect to.</p> <h3><b>status()</b></h3>
<p>Returns the status of a VM.</p>
<p>Valid return values are &quot;running&quot; and &quot;stopped&quot;.</p> <h3>provision_vm([@tasks])</h3>
<p>Executes the given tasks on the VM.</p> <h3>cpus($count)</h3>
<p>Set the amount of CPUs for the VM.</p> <h3>memory($memory_size)</h3>
<p>Sets the memory of a VM in megabyte.</p> <h3>network(%option)</h3>
<p>Configure the network for a VM.</p>
<p>Currently it supports 2 modes: <i>nat</i> and <i>bridged</i>. Currently it supports only one network card.</p>

<pre> $box-&gt;network(
   1 =&gt; {
     type =&gt; &quot;nat&quot;,
   },
 }
 $box-&gt;network(
   1 =&gt; {
     type =&gt; &quot;bridged&quot;,
     bridge =&gt; &quot;eth0&quot;,
   },
 );
</pre> <h3>forward_port(%option)</h3>
<p>Set ports to be forwarded to the VM. This is not supported by all Box providers.</p>

<pre> $box-&gt;forward_port(
   name =&gt; [$from_host_port, $to_vm_port],
   name2 =&gt; [$from_host_port_2, $to_vm_port_2],
   ...
 );
</pre> <h3>list_boxes</h3>
<p>List all available boxes.</p> <h3>url($url)</h3>
<p>The URL where to download the Base VM Image. You can use self-made images or prebuild images from &lt;http://box.rexify.org/&gt;.</p> <h3>auth(%option)</h3>
<p>Configure the authentication to the VM.</p>

<pre> $box-&gt;auth(
   user =&gt; $user,
   password =&gt; $password,
   private_key =&gt; $private_key,
   public_key =&gt; $public_key,
 );
</pre> <h3>options(%option)</h3>
<p>Addition options for boxes</p>

<pre> $box-&gt;options(
   opt1 =&gt; $val1,
   opt2 =&gt; $val2,
 );
</pre>
