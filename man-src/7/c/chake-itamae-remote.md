---
title: "chake-itamae-remote(7)"
name: "chake-itamae-remote"
section: "7"
letter: "c"
url: "/docs/linux/man/7-chake-itamae-remote/"
description: "chake-itamae-remote – configure chake nodes with a remote itamae"
---

<p><b>chake-itamae-remote</b> - configure chake nodes with a remote itamae</p> <h2>DESCRIPTION</h2>
<p>This configuration manager will run <b>itamae(1)</b> on each remote node. This is different from the <i>itamae</i> configuration manager, which runs itamae on your workstation (the host running chake). <i>itamae-remote</i> will run itamae individually on each node, which is one order of magnitude faster. This requires itamae to be installed on each node, and that will be taken care of automatically by the bootstrapping process.</p> <h2>CONFIGURATION</h2>
<p>The <i>itamae-remote</i> configuration manager requires one key called <b>itamae-remote</b>, and the value must be a list of strings representing the list of recipes to apply to the node when converging.</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  itamae-remote:
    - cookbooks/basic/default.rb
    - roles/server.rb
  service1:
    option1: &quot;here we go&quot;</pre> </dd> 
 

</dl>
<p>Any extra configuration under <b>host1.mycompany.com</b> will be saved to a JSON file and given to the itamae --node-json option in the command line. For example, the above configuration will produce a JSON file that looks like this:</p>
<dl> 
 
<dd> <pre>{
  &quot;itamae&quot;: [
    &quot;cookbooks/basic.rb&quot;,
    &quot;roles/server.rb&quot;
  ]
  ,
  &quot;service1&quot;: {
    &quot;option1&quot;: &quot;here we go&quot;
  }
}</pre> </dd> 
 

</dl>
<p>Inside itamae recipes, you can access those values by using the <b>node</b> object. For example:</p>
<dl> 
 
<dd> <pre>template &quot;/etc/service1.conf.d/option1.conf&quot; do
  variables option1: node[&quot;option1&quot;]
end</pre> </dd> 
 

</dl> <h2>BOOTSTRAPPING</h2>
<p>The bootstrapping process will make sure itamae is installed. The node hostname will be set according to your chake configuration.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>chake(1)</b></dd>
</dl>
