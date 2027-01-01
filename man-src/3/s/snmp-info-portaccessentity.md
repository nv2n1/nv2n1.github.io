---
title: "SNMP::Info::PortAccessEntity(3)"
name: "snmp-info-portaccessentity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-portaccessentity/"
description: "SNMP::Info::PortAccessEntity – SNMP Interface to data stored in IEEE8021-PAE-MIB."
---

<p>SNMP::Info::PortAccessEntity – SNMP Interface to data stored in IEEE8021-PAE-MIB.</p> <h2>AUTHOR</h2>
<p>Christian Ramseyer</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $pae = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $pae-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p><i>IEEE8021-PAE-MIB</i> is used to describe Port Access Entities, aka NAC/dot1x features.</p>
<p>Create or use a device subclass that inherit this class. Do not use directly.</p>
<p>For debugging purposes you can call this class directly as you would SNMP::Info</p>

<pre> my $pae = new SNMP::Info::PortAccessEntity (...);
</pre> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>IEEE8021-PAE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>$pae-&gt;<b>pae_control()</b></dt> 
<dd>The administrative enable/disable state for Port Access Control in a System. Possible values are enabled and disabled. <p>&quot;dot1xPaeSystemAuthControl&quot;</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$pae-&gt;<b>pae_authconfig_state()</b></dt> 
<dd>Authentication state: is the port authenticated, disconnected, etc. <p>&quot;dot1xAuthPaeState&quot;</p> </dd> 
<dt>$pae-&gt;<b>pae_authconfig_port_status()</b></dt> 
<dd>Controlled Port status parameter for the Port: can only be authorized or unauthorized <p>&quot;dot1xAuthAuthControlledPortStatus&quot;</p> </dd> 
<dt>$pae-&gt;<b>pae_authsess_user()</b></dt> 
<dd>The User-Name representing the identity of the Supplicant PAE. This can be a pretty arbitrary string besides an actual username, e.g. a MAC address for MAB or a hostname for dot1x. <p>&quot;dot1xAuthSessionUserName&quot;</p> </dd> 
<dt>$pae-&gt;<b>pae_authsess_mab()</b></dt> 
<dd>Helper method, guess if this a mac address bypass port: contains the string &quot;mab&quot; for indexes where the pae_authsess_user looks like a MAC address.</dd>
</dl>
