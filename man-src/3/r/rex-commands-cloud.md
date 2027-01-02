---
title: "Rex::Commands::Cloud(3)"
name: "rex-commands-cloud"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-cloud/"
description: "Rex::Commands::Cloud – Cloud Management Commands"
---

<p>Rex::Commands::Cloud – Cloud Management Commands</p> <h2>DESCRIPTION</h2>
<p>With this Module you can manage different Cloud services. Currently it supports Amazon EC2, Jiffybox and OpenStack.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Cloud;
 cloud_service "Amazon";
 cloud_auth "your-access-key", "your-private-access-key";
 cloud_region "ec2.eu-west-1.amazonaws.com";
 task "list", sub {
   print Dumper cloud_instance_list;
   print Dumper cloud_volume_list;
 };
 task "create", sub {
   my $vol_id = cloud_volume create =&gt; { size =&gt; 1, zone =&gt; "eu-west-1a", };
   cloud_instance create =&gt; {
       image_id =&gt; "ami-xxxxxxx",
       name    =&gt; "test01",
       key    =&gt; "my-key",
       volume  =&gt; $vol_id,
       zone    =&gt; "eu-west-1a",
     };
 };
 task "destroy", sub {
   cloud_volume detach =&gt; "vol-xxxxxxx";
   cloud_volume delete =&gt; "vol-xxxxxxx";
   cloud_instance terminate =&gt; "i-xxxxxxx";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>cloud_service($cloud_service)</h3>
<p>Define which cloud service to use.</p>
<dl> 
<dt>Services</dt> 

</dl> <dl> 
<dt>Amazon</dt> 
 
<dt>Jiffybox</dt> 
 
<dt>OpenStack</dt> 

</dl>  <h3>cloud_auth($param1, $param2, ...)</h3>
<p>Set the authentication for the cloudservice.</p>
<p>For example for Amazon it is:</p>

<pre> cloud_auth($access_key, $secret_access_key);
</pre>
<p>For JiffyBox:</p>

<pre> cloud_auth($auth_key);
</pre>
<p>For OpenStack:</p>

<pre> cloud_auth(
  tenant_name =&gt; 'tenant',
  username    =&gt; 'user',
  password    =&gt; 'password',
 );
</pre> <h3>cloud_region($region)</h3>
<p>Set the cloud region.</p> <h3>cloud_instance_list</h3>
<p>Get all instances of a cloud service.</p>

<pre> task &quot;list&quot;, sub {
   for my $instance (cloud_instance_list()) {
     say &quot;Arch  : &quot; . $instance-&gt;{&quot;architecture&quot;};
     say &quot;IP   : &quot; . $instance-&gt;{&quot;ip&quot;};
     say &quot;ID   : &quot; . $instance-&gt;{&quot;id&quot;};
     say &quot;State : &quot; . $instance-&gt;{&quot;state&quot;};
   }
 };
</pre>
<p>There are some parameters for this function that can change the gathering of ip addresses for some cloud providers (like OpenStack).</p>

<pre> task &quot;list&quot;, sub {
   my @instances = cloud_instance_list
                      private_network =&gt; 'private',
                      public_network  =&gt; 'public',
                      public_ip_type  =&gt; 'floating',
                      private_ip_type =&gt; 'fixed';
 };
</pre> <h3>cloud_volume_list</h3>
<p>Get all volumes of a cloud service.</p>

<pre> task &quot;list-volumes&quot;, sub {
   for my $volume (cloud_volume_list()) {
     say &quot;ID     : &quot; . $volume-&gt;{&quot;id&quot;};
     say &quot;Zone    : &quot; . $volume-&gt;{&quot;zone&quot;};
     say &quot;State   : &quot; . $volume-&gt;{&quot;state&quot;};
     say &quot;Attached : &quot; . $volume-&gt;{&quot;attached_to&quot;};
   }
 };
</pre> <h3>cloud_network_list</h3>
<p>Get all networks of a cloud service.</p>

<pre> task &quot;network-list&quot;, sub {
   for my $network (cloud_network_list()) {
     say &quot;network  : &quot; . $network-&gt;{network};
     say &quot;name    : &quot; . $network-&gt;{name};
     say &quot;id     : &quot; . $network-&gt;{id};
   }
 };
</pre> <h3>cloud_image_list</h3>
<p>Get a list of all available cloud images.</p> <h3>cloud_upload_key</h3>
<p>Upload public SSH key to cloud provider</p>

<pre> private_key '~/.ssh/mykey
 public_key  '~/.ssh/mykey.pub';
 task &quot;cloudprovider&quot;, sub {
   cloud_upload_key;
   cloud_instance create =&gt; {
     ...
   };
 };
</pre> <h3>get_cloud_instances_as_group</h3>
<p>Get a list of all running instances of a cloud service. This can be used for a <i>group</i> definition.</p>

<pre> group fe  =&gt; &quot;fe01&quot;, &quot;fe02&quot;, &quot;fe03&quot;;
 group ec2 =&gt; get_cloud_instances_as_group();
</pre> <h3>cloud_instance($action, $data)</h3>
<p>This function controls all aspects of a cloud instance.</p> <h3>create</h3>
<p>Create a new instance.</p>

<pre> cloud_instance create =&gt; {
     image_id =&gt; &quot;ami-xxxxxx&quot;,
     key    =&gt; &quot;ssh-key&quot;,
     name    =&gt; &quot;fe-ec2-01&quot;,  # name is not necessary
     volume  =&gt; &quot;vol-yyyyy&quot;,  # volume is not necessary
     zone    =&gt; &quot;eu-west-1a&quot;,  # zone is not necessary
     floating_ip  =&gt; &quot;89.39.38.160&quot; # floating_ip is not necessary
   };
</pre> <h3>start</h3>
<p>Start an existing instance</p>

<pre> cloud_instance start =&gt; &quot;instance-id&quot;;
</pre> <h3>stop</h3>
<p>Stop an existing instance</p>

<pre> cloud_instance stop =&gt; &quot;instance-id&quot;;
</pre> <h3>terminate</h3>
<p>Terminate an instance. This will destroy all data and remove the instance.</p>

<pre> cloud_instance terminate =&gt; &quot;i-zzzzzzz&quot;;
</pre> <h3>get_cloud_regions</h3>
<p>Returns all regions as an array.</p> <h3>cloud_volume($action , $data)</h3>
<p>This function controls all aspects of a cloud volume.</p> <h3>create</h3>
<p>Create a new volume. Size is in Gigabytes.</p>

<pre> task &quot;create-vol&quot;, sub {
   my $vol_id = cloud_volume create =&gt; { size =&gt; 1, zone =&gt; &quot;eu-west-1a&quot;, };
 };
</pre> <h3>attach</h3>
<p>Attach a volume to an instance.</p>

<pre> task &quot;attach-vol&quot;, sub {
   cloud_volume attach =&gt; &quot;vol-xxxxxx&quot;, to =&gt; &quot;server-id&quot;;
 };
</pre> <h3>detach</h3>
<p>Detach a volume from an instance.</p>

<pre> task &quot;detach-vol&quot;, sub {
   cloud_volume detach =&gt; &quot;vol-xxxxxx&quot;, from =&gt; &quot;server-id&quot;;
 };
</pre> <h3>delete</h3>
<p>Delete a volume. This will destroy all data.</p>

<pre> task &quot;delete-vol&quot;, sub {
   cloud_volume delete =&gt; &quot;vol-xxxxxx&quot;;
 };
</pre> <h3>get_cloud_floating_ip</h3>
<p>Returns first available floating IP</p>

<pre> task &quot;get_floating_ip&quot;, sub {
   my $ip = get_cloud_floating_ip;
   my $instance = cloud_instance create =&gt; {
      image_id =&gt; 'edffd57d-82bf-4ffe-b9e8-af22563741bf',
      name =&gt; 'instance1',
      plan_id =&gt; 17,
      floating_ip =&gt; $ip
    };
 };
</pre> <h3>cloud_network</h3> <h3>create</h3>
<p>Create a new network.</p>

<pre> task &quot;create-net&quot;, sub {
   my $net_id = cloud_network create =&gt; { cidr =&gt; '192.168.0.0/24', name =&gt; &quot;mynetwork&quot;, };
 };
</pre> <h3>delete</h3>
<p>Delete a network.</p>

<pre> task &quot;delete-net&quot;, sub {
   cloud_network delete =&gt; '18a4ccf8-f14a-a10d-1af4-4ac7fee08a81';
 };
</pre> <h3>get_cloud_availability_zones</h3>
<p>Returns all availability zones of a cloud services. If available.</p>

<pre> task &quot;get-zones&quot;, sub {
   print Dumper get_cloud_availability_zones;
 };
</pre> <h3>get_cloud_plans</h3>
<p>Retrieve information of the available cloud plans. If supported.</p> <h3>get_cloud_operating_systems</h3>
<p>Retrieve information of the available cloud plans. If supported.</p> <h3>cloud_object</h3>
<p>Returns the cloud object itself.</p>
