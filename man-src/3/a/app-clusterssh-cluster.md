---
title: "App::ClusterSSH::Cluster(3)"
name: "app-clusterssh-cluster"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-cluster/"
description: "Object representing application configuration"
---

<p>Object representing application configuration</p> <h2>METHODS</h2>
<dl> 
<dt>$cluster=ClusterSSH::Cluster-&gt;<b>new()</b>;</dt> 
<dd>Create a new object. Object should be common across all invocations.</dd> 
<dt>$cluster-&gt;get_cluster_entries($filename);</dt> 
<dd>Read in /etc/clusters, $HOME/.clusterssh/clusters and any other given file name and register the tags found.</dd> 
<dt>@external_tags=<b>list_external_clusters()</b></dt> 
<dd>Call an external script suing &quot;-L&quot; to list available tags</dd> 
<dt>@resolved_tags=get_external_clusters(@tags)</dt> 
<dd>Use an external script to resolve @tags into hostnames.</dd> 
<dt>$cluster-&gt;get_tag_entries($filename);</dt> 
<dd>Read in /etc/tags, $HOME/.clusterssh/tags and any other given file name and register the tags found.</dd> 
<dt>$cluster-&gt;read_cluster_file($filename);</dt> 
<dd>Read in the given cluster file and register the tags found</dd> 
<dt>$cluster-&gt;expand_filename($filename);</dt> 
<dd>Expand ~ or $HOME in a filename</dd> 
<dt>$cluster-&gt;read_tag_file($filename);</dt> 
<dd>Read in the given tag file and register the tags found</dd> 
<dt>$cluster-&gt;register_tag($tag,@hosts);</dt> 
<dd>Register the given tag name with the given host names.</dd> 
<dt>$cluster-&gt;register_host($host,@tags);</dt> 
<dd>Register the given host on the provided tags.</dd> 
<dt>@entries = $cluster-&gt;get_tag('tag');</dt> 
 
<dt>$entries = $cluster-&gt;get_tag('tag');</dt> 
<dd>Retrieve all entries for the given tag. Returns an array of hosts or the number of hosts in the array depending on context.</dd> 
<dt>@tags = $cluster-&gt;<b>list_tags()</b>;</dt> 
<dd>Return an array of all available tag names</dd> 
<dt>%tags = $cluster-&gt;<b>dump_tags()</b>;</dt> 
<dd>Returns a hash of all tag data.</dd> 
<dt>@tags = $cluster-&gt;expand_glob( $type, $name, @items );</dt> 
<dd>Use shell expansion against each item in @items, where $type is either 'node', or 'tag' and $name is the node or tag name. These attributes are presented to the user in the event of an issue with the expanion to track down the source.</dd>
</dl>
