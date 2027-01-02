---
title: "chake-itamae(7)"
name: "chake-itamae"
section: "7"
letter: "c"
url: "/docs/linux/man/7-chake-itamae/"
description: "chake-itamae – configure chake nodes with itamae"
---

<p><b>chake-itamae</b> - configure chake nodes with itamae</p> <h2>DESCRIPTION</h2>
<p>This configuration manager will run <b>itamae(1)</b> against your nodes.</p> <h2>CONFIGURATION</h2>
<p>The <i>itamae</i> configuration manager requires one key called <b>itamae</b>, and the value must be a list of strings representing the list of recipes to apply to the node when converging.</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  itamae:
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
<p>Very little bootstrapping is required for this configuration manager, as itamae requires no setup on the node site since the Ruby code in the recipes is interpreted locally and not on the nodes. During bootstrapping, only the node hostname will be set according to your chake configuration.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>chake(1)</b></dd>
</dl>
