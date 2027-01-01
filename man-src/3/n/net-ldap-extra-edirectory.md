---
title: "Net::LDAP::Extra::eDirectory(3)"
name: "net-ldap-extra-edirectory"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extra-edirectory/"
description: "Net::LDAP::Extra::eDirectory – extensions for Novell eDirectory"
---

<p>Net::LDAP::Extra::eDirectory -- extensions for Novell eDirectory</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Extra qw(eDirectory);
  $ldap = Net::LDAP-&gt;new( ... );
  ...
  if ($ldap-&gt;is_eDirectory)
    my $mesg $ldap-&gt;list_replicas($server_dn);
    print "Replicas on $server_dn\n* " . join("\n* ", $mesg-&gt;replicas) . "\n"
      if (!$mesg-&gt;code);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Net::LDAP::Extra::eDirectory provides functions / LDAP extensions specific to Novell eDirectory.</p>
<p>To do so, it provides the following methods:</p> <h2>METHODS</h2>
<dl> 
<dt>is_eDirectory ( )</dt> 
<dd>Tell if the LDAP server queried is Novell eDirectory server. <p>As the check is done by querying the root DSE of the directory, it works without being bound to the directory.</p> <p>In contrast to other Net::LDAP methods this method returns TRUE / FALSE respectively undef on error.</p> </dd> 
<dt>list_replicas ( SERVER_DN, OPTIONS )</dt> 
<dd>Query the replicas on the given server <i>SERVER_DN</i>. <p>On success, the resulting Net::LDAP::Message object supports the method &quot;replicas&quot; that returns the list of replicas on <i>SERVER_DN</i>.</p> </dd> 
<dt>get_replica_info ( SERVER_DN, REPLICA_DN, OPTIONS )</dt> 
<dd>Query information of <i>REPLICA_DN</i> on <i>SERVER_DN</i>. <p>On success, the resulting Net::LDAP::Message object supports the method &quot;replica_info&quot; that returns a hash containing information on <i>REPLICA_DN</i>.</p> </dd> 
<dt>trigger_backlinker ( OPTIONS )</dt> 
<dd>Trigger the BackLinker process, which resolves external references to ensure they refer to real entries.</dd> 
<dt>trigger_janitor ( OPTIONS )</dt> 
<dd>Trigger the Janitor process, which checks connectivity to all servers in database.</dd> 
<dt>trigger_limber ( OPTIONS )</dt> 
<dd>Trigger the Limber process, which verifies the server name, internal ipx address and tree connectivity of all replicas.</dd> 
<dt>trigger_skulker ( OPTIONS )</dt> 
<dd>Trigger the Skulker process, which checks the synchronization status of every server in the replica ring.</dd> 
<dt>trigger_schemasync ( OPTIONS )</dt> 
<dd>Trigger SchemaSync.</dd> 
<dt>trigger_partitionpurge ( OPTIONS )</dt> 
<dd>Trigger PartitionPurge.</dd> 
<dt>refresh_ldap_server ( OPTIONS )</dt> 
<dd>Trigger refreshing the NLDAP service.</dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
