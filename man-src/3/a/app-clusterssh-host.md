---
title: "App::ClusterSSH::Host(3)"
name: "app-clusterssh-host"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-host/"
description: "App::ClusterSSH::Host – Object representing a host."
---

<pre><code>    use ClusterSSH::Host;
    my $host = ClusterSSH::Host-&gt;new({
        hostname =&gt; 'hostname',
    });
    my $host = ClusterSSH::Host-&gt;parse_host_string('username@hostname:1234');</code></pre><h2>DESCRIPTION</h2>
<p>Object representing a host. Include details to contact the host such as hostname/ipaddress, username and port.</p> <h2>METHODS</h2>
<dl> 
<dt>$host=ClusterSSH::Host-&gt;new ({ hostname =&gt; 'hostname' })</dt> 
<dd>Create a new host object. 'hostname' is a required arg, 'username' and 'port' are optional. Raises exception if an error occurs.</dd> 
<dt>$host-&gt;get_hostname</dt> 
 
<dt>$host-&gt;get_username</dt> 
 
<dt>$host-&gt;get_port</dt> 
 
<dt>$host-&gt;get_master</dt> 
 
<dt>$host-&gt;get_geometry</dt> 
 
<dt>$host-&gt;get_type</dt> 
<dd>Return specific details about the host</dd> 
<dt>$host-&gt;set_username</dt> 
 
<dt>$host-&gt;set_port</dt> 
 
<dt>$host-&gt;set_master</dt> 
 
<dt>$host-&gt;set_geometry</dt> 
 
<dt>$host-&gt;set_type</dt> 
<dd>Set specific details about the host after its been created.</dd> 
<dt>get_realname</dt> 
<dd>If the server name provided is not an IP address (either IPv4 or IPv6) attempt to resolve it and return the discovered names.</dd> 
<dt>get_givenname</dt> 
<dd>Alias to get_hostname, for use when &quot; get_realname &quot; might return something different</dd> 
<dt>parse_host_string</dt> 
<dd>Given a host string, returns a host object. Parses hosts such as</dd> 
<dt>check_ssh_hostname</dt> 
<dd>Check the objects hostname to see whether or not it may be configured within the users <i> </i><i>$HOME</i><i>/.ssh/config </i> configuration file</dd> 
<dt>read_ssh_file</dt> 
<dd>Method to ease reading in ssh configuration files. Used for grabbing hostnames for validation when used in clusters</dd>
</dl> <dl> 
<dt>host</dt> 
 
<dt>192.168.0.1</dt> 
 
<dt>user@host</dt> 
 
<dt>user@192.168.0.1</dt> 
 
<dt>host:port</dt> 
 
<dt>[1234:1234:1234::4567]:port</dt> 
 
<dt>1234:1234:1234::4567</dt> 

</dl> <p>and so on. Cope with IPv4 and IPv6 addresses - raises a warning if the IPv6 address is ambiguous (i.e. in the last example, is the 4567 part of the IPv6 address or a port definition?) and assumes it is part of address. Use brackets to avoid seeing warning.</p>
