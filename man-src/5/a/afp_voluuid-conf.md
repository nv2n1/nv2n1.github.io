---
title: "afp_voluuid.conf(5)"
name: "afp_voluuid-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afp_voluuid-conf/"
description: "afp_voluuid.conf – Configuration file used by afpd to specify UUID for AFP volumes"
---

<p>afp_voluuid.conf – Configuration file used by afpd to specify UUID for AFP volumes</p> <h2>Description</h2>
<p><b>afp_voluuid.conf</b> is the configuration file used by <b>afpd</b> to store UUID of all AFP volumes. The configuration lines are composed like:</p>
<dl> 
 
<dd> <pre>&quot;volume-name&quot; &quot;uuid-string&quot;
</pre> </dd>
</dl>
<p>The first field is the volume name. Volume names must be quoted if they contain spaces. The second field is the 36 character hexadecimal ASCII string representation of a UUID.</p>
<p>All leading spaces and tabs are ignored. Blank lines are ignored. The lines prefixed with # are ignored. Any illegal lines are ignored.</p>
<p>This UUID is advertised by Zeroconf in order to provide robust disambiguation of Time Machine volumes.</p>
<p>It is also used by the MySQL and SQLite CNID backends as the name of the database table storing the CNID information for the volume.</p> <p><i></i><b>NOTE:</b><i></i><b> This file should not be thoughtlessly edited or copied onto another</b> <b>server.</b></p>
<p>If you want to set a particular UUID for your volume, use the option “volume uuid =” in afp.conf. In this case, afp_voluuid.conf is not used.</p> <h2>Examples</h2> <h3>Example: afp_voluuid.conf with three volumes</h3>
<dl> 
 
<dd> <pre># This is a comment.
&quot;Backup for John Smith&quot; 1573974F-0ABD-69CC-C40A-8519B681A0E1
&quot;bob&quot; 39A487F4-55AA-8240-E584-69AA01800FE9
mary 6331E2D1-446C-B68C-3066-D685AADBE911
</pre> </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/8-afpd/">afpd</a>(8), afp.conf(5), <a href="/docs/linux/man/8-avahi-daemon/">avahi-daemon</a>(8), mDNSResponder(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
