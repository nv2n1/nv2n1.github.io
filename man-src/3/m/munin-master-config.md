---
title: "Munin::Master::Config(3)"
name: "munin-master-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-config/"
description: "Munin::Master::Config – Holds the master configuration."
---

<p>Munin::Master::Config – Holds the master configuration.</p> <h2>METHODS</h2>
<dl> 
<dt><b>instance</b></dt> 
<dd> <pre>  my $config = Munin::Master::Config-&gt;instance;
    </pre> <p>Returns the (possibly newly created) singleton configuration instance.</p> </dd> 
<dt><b>set_value</b></dt> 
<dd> <pre>  $config-&gt;set_value($longkey, $value);
    </pre> <p>Set a value in the config, where $longkey is the full ;:. separated value.</p> </dd> 
<dt><b>parse_config</b></dt> 
<dd> <pre>  $config-&gt;parse_config($io);
    </pre> <p>Populates the fields of $config from the configuration file referred to by filehandle $io.</p> </dd> 
<dt><b>look_up</b></dt> 
<dd> <pre>  my $value = $config-&gt;look_up($key);
    </pre> <p>Look up a group/host by a key such as &quot;localdomain;localhost&quot; etc. If the path does not exist create it with correct class and so on.</p> <p>Lookup ends at host name. If something is missing along the way undef is returned.</p> </dd> 
<dt><b>get_groups_and_hosts</b></dt> 
<dd> <pre>  my $gah = $config-&gt;get_groups_and_hosts();
    </pre> <p>Returns all the groups and hosts defined in the configuration.</p> </dd> 
<dt><b>get_all_hosts</b></dt> 
<dd> <pre>  my $hosts = $config-&gt;get_all_hosts();
    </pre> <p>Returns a list of all the hosts defined in the configuration.</p> </dd> 
<dt><b>set</b></dt> 
<dd> <pre>  $config-&gt;set(\%attrs);
    </pre> <p>Sets the keys and values in $config to those in %attrs.</p> </dd>
</dl>
