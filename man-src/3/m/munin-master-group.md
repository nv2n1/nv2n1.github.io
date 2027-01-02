---
title: "Munin::Master::Group(3)"
name: "munin-master-group"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-group/"
description: "Munin::Master::Group – Holds information on host groups."
---

<p>Munin::Master::Group – Holds information on host groups.</p>
<p>Groups can be nested.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $group = Munin::Master::Group-&gt;new($name, $parent);
    </pre> <p>Constructor. $name is the name of the group.</p> </dd> 
<dt><b>add_attributes</b></dt> 
<dd> <pre>  $group-&gt;add_attributes(\%attrs);
    </pre> <p>Sets attributes %attrs for the group. Valid attributes are:</p> </dd>
</dl> <dl> 
<dt>node_order</dt> 
<dd>Override the order of the hosts within the group.</dd> 
<dt>local_address</dt> 
<dd>The local address the update process should bind to when contacting the nodes in this group.</dd> 
<dt>contacts</dt> 
<dd>The contacts for this group. See &lt;http://munin-monitoring.org/wiki/HowToContact&gt;.</dd>
</dl> <p>An exception will be thrown if invalid attributes are provided.</p>
<p>(Full details here: &lt;http://munin-monitoring.org/wiki/munin.conf#Groupleveldirectives&gt;.)</p> <dl> 
<dt><b>add_host</b></dt> 
<dd> <pre>  $group-&gt;add_host($host);
    </pre> <p>Adds host $host to the group.</p> </dd> 
<dt><b>give_attributes_to_hosts</b></dt> 
<dd> <pre>  $group-&gt;give_attributes_to_hosts();
    </pre> <p>Propagates the attributes of $group to all hosts in the group. (This does <b>not</b> apply to hosts belonging to sub-groups.)</p> </dd> 
<dt><b>get_all_hosts</b></dt> 
<dd> <pre>  my @hosts = $group-&gt;get_all_hosts();
    </pre> <p>Returns the list of all hosts associated with this group, including those belonging to any sub-groups.</p> </dd>
</dl>
