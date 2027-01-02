---
title: "chake-chef(7)"
name: "chake-chef"
section: "7"
letter: "c"
url: "/docs/linux/man/7-chake-chef/"
description: "chake-chef – configure chake nodes with chef-solo"
---

<p><b>chake-chef</b> - configure chake nodes with chef-solo</p> <h2>DESCRIPTION</h2>
<p>This configuration manager will allow you to manage nodes by running <b>chef-solo(1)</b> on each remote node.</p>
<p>When <b>chake init</b> runs, the following chef-specific files will be created:</p>
<p>A brief explanation of the created files that are specific to <b>chef</b>:</p>
<ul> <li><b>config.rb</b>: contains the chef-solo configuration. You can modify it, but usually you won't need to.</li> <li><b>config/roles</b>: directory is where you can put your role definitions.</li> <li><b>cookbooks</b>: directory where you will store your cookbooks. A sample cookbook called &quot;basics&quot; is created, but feel free to remove it and add actual cookbooks.</li>
</ul>
<dl> 
 

</dl> <h2>CONFIGURATION</h2>
<p>Nodes can be configured to be managed with chef by having a <b>run_list</b> key in their configuration:</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  run_list:
    - role[server]
    - recipe[service1]
  service1:
    option1: &quot;here we go&quot;</pre> </dd> 
 

</dl>
<p>Any extra configuration under <b>host1.mycompany.com</b> will be saved to a JSON file and given to the chef-solo --node-json option in the command line. For example, the above configuration will produce a JSON file that looks like this:</p>
<dl> 
 
<dd> <pre>{
  &quot;run_list&quot;: [
    &quot;role[server]&quot;,
    &quot;recipe[service1]&quot;
  ]
  ,
  &quot;service1&quot;: {
    &quot;option1&quot;: &quot;here we go&quot;
  }
}</pre> </dd> 
 

</dl>
<p>Inside Chef recipes, you can access those values by using the <b>node</b> object. For example:</p>
<dl> 
 
<dd> <pre>template &quot;/etc/service1.conf.d/option1.conf&quot; do
  variables option1: node[&quot;option1&quot;]
end</pre> </dd> 
 

</dl> <h2>BOOTSTRAPPING</h2>
<p>The bootstrap process for <i>chef</i> involves getting chef-solo installed. The node hostname will also be set based on the hostname informed in the configuration file.</p> <h2>SEE ALSO</h2>
<ul> <li><b>chake(1)</b></li> <li><i>https://docs.chef.io/</i></li> <li><i>https://docs.chef.io/chef_solo.html</i></li>
</ul>
<dl> 
 

</dl>
