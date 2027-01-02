---
title: "Munin::Master::Host(3)"
name: "munin-master-host"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-host/"
description: "Munin::Master::Host – Holds information on hosts we are interested in collecting data from."
---

<p>Munin::Master::Host – Holds information on hosts we are interested in collecting data from.</p> <h2>DESCRIPTION</h2>
<p>NOTE that a host and a node are not the same thing -- some hosts may report services for several nodes, for example if they have SNMP plugins installed.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $host = Munin::Master::Host-&gt;new($hostname, $group, \%attrs);
    </pre> <p>Constructor. $group is the &quot;Munin::Master::Group&quot; object this host belongs to. Valid attributes include &quot;port&quot;, &quot;update&quot;, and c&lt;use_node_name&gt;.</p> </dd> 
<dt><b>get_full_path</b></dt> 
<dd>Returns the full nested named path of the host object (eg. &quot;group1;group2;hostname&quot;).</dd> 
<dt><b>add_attributes_if_not_exists</b></dt> 
<dd> <pre>  $host-&gt;add_attributes_if_not_exists(\%attrs);
    </pre> <p>Merges the new attributes from %attrs into the host object, without overwriting any existing</p> </dd> 
<dt><b>get_canned_ds_config</b></dt> 
<dd>FIX</dd>
</dl>
