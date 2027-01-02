---
title: "pgagroal_hba.conf(5)"
name: "pgagroal_hba-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgagroal_hba-conf/"
description: "pgagroal_hba.conf – Host based access configuration file for pgagroal"
---

<p>pgagroal_hba.conf - Host based access configuration file for pgagroal</p> <h2>DESCRIPTION</h2>
<p>pgagroal_hba.conf specifies the host based access pattern for pgagroal.</p> <h2>FORMAT</h2> <dl> 
<dt><b>TYPE</b></dt> 
<dd>Specifies the access method for clients. Only host supported</dd> 
<dt><b>DATABASE</b></dt> 
<dd>Specifies the database for the rule. Either specific name or all for all databases</dd> 
<dt><b>USER</b></dt> 
<dd>Specifies the user for the rule. Either specific name or all for all users</dd> 
<dt><b>ADDRESS</b></dt> 
<dd>Specifies the network for the rule. all for all networks, or IPv4 address with a mask (0.0.0.0/0) or IPv6 address with a mask (::0/0)</dd> 
<dt><b>METHOD</b></dt> 
<dd>Specifies the authentication mode for the user. all for all methods, otherwise trust, reject, password, md5 or scram-sha-256</dd>
</dl><h2>EXAMPLE</h2> 
<pre>#
# TYPE  DATABASE USER  ADDRESS  METHOD
#
host    all      all   all      all
</pre>
<h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal(1), pgagroal-cli(1), pgagroal-admin(1), pgagroal-vault(1)</p>
