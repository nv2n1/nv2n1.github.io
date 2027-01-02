---
title: "kafs-client.conf(5)"
name: "kafs-client-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kafs-client-conf/"
description: "/etc/kafs/client.conf – kAFS filesystem configuration"
---

<p>/etc/kafs/client.conf – kAFS filesystem configuration</p> <h2>DESCRIPTION</h2>
<p>Configuration information for the in-kernel kAFS filesystem can be provided in the &quot;/etc/kafs/&quot; directory. This may include the following:</p>
<dl> 
<dt>- A list of cells to be preconfigured</dt> 
 
<dt>- Fallback addresses for each cell</dt> 
 
<dt>- The name of the default cell (the @cell substitution)</dt> 
 
<dt>- A list of strings for (the @sys substitution)</dt> 

</dl>
<p>When the &quot;afs.mount&quot; service is started by systemd (1), a configuration service (&quot;kafs-config.service&quot;) runs first and loads the configuration into the kernel from the &quot;client.conf&quot; file. This contains directives to include other things, such as the contents of the &quot;client.d/&quot; directory and the generic public cell database.</p>
<p>Once the &quot;afs.mount&quot; service is started (or if an AFS volume is manually mounted), if a mountpoint is triggered, the kernel will upcall by means of &quot;request-key (8)&quot; to look up addresses for the Volume Location servers for the named cell. This will also parse the configuration.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The file format is based on the MIT Kerberos configuration file format. There are a couple of general directives:</p>
<dl> 
<dt>include /path/to/file</dt> 
<dd>This includes the contents of the named file in the parse at this point.</dd> 
<dt>includedir /path/to/dir/</dt> 
<dd>This includes the files in the named directory in the parse at this point. Files that have names beginning with &quot;.&quot; or ending with &quot;~&quot; are ignored.</dd>
</dl>
<p>Leading and trailing whitespace on a line is ignored. Any line otherwise beginning with a &quot;#&quot; character is considered a comment and ignored.</p>
<p>Any line that contains a label bounded by square brackets, e.g. &quot;[cells]&quot;, by itself on that line denotes a switch to the section specified by that label.</p>
<p>Configuration data is specified within a named section as a series of &quot;key = value&quot; pairs, where a value may be one of nothing, an unquoted string, a quoted string or a braced lists containing further key=value pairs. Whitespace either side of the &quot;=&quot; symbol is ignored.</p>
<p>For example:</p>

<pre>      [cells]
      rivendell.example.com = {
        description = &quot;Last Homely Cell&quot;
        use_dns = yes
        servers = {
                elrond.rivendell.example.com = {
                        address = 192.0.2.23
                }
        }
      }
</pre>
<p>If two or more consecutive clauses specify values for the same key sequence (so cells:rivendell.example.com:use_dns, for example), then they are merged together to form a single list. If a single value is expected for a configuration item, the last element in the list is taken.</p>
<p>To prevent overriding by subsequent conflicting configuration, an asterisk can be placed after the closing brace in a braced list to indicate that that list is closed, for example:</p>

<pre>      [cells]
      rivendell.example.com = {
        description = &quot;Foo&quot;
        use_dns = no
      }*
</pre>
<p>Strings that are interpreted as boolean values are classed as false if they match one of: &quot;0&quot;, &quot;f&quot;, &quot;false&quot;, &quot;n&quot;, &quot;no&quot;, or &quot;off&quot;. Boolean values are classed as true if they match one off: &quot;1&quot;, &quot;t&quot;, &quot;true&quot;, &quot;y&quot;, &quot;yes&quot;, or &quot;on&quot;. Boolean matches are case-independent.</p> <h2>GENERAL SETTINGS</h2>
<p>The first section contains general system-level settings shared between all utilities and the kernel. This is denoted by the section label &quot;[defaults]&quot;.</p>
<p>The system settings that may be changed are configured in this section with the following key-value pairs:</p>
<dl> 
<dt>thiscell = &lt;cellname&gt;</dt> 
<dd>This sets the name of the local cell. This will be used to configure the @cell path substitution and will also supply the default cellname for aklog-kafs (1).</dd> 
<dt>sysname = [&lt;systype&gt;]*</dt> 
<dd>This specifies a (potentially empty) list of strings which the kernel should attempt to substitute in turn for @sys at the end of a filename until a match is found.</dd>
</dl> <h2>CELL DEFINITIONS</h2>
<p>The second section contains a list of preconfigured cells, to be used in preloading the cell list in /afs and also to provide fallback or override address data for locating Volume Location servers. This is denoted by the section label &quot;[cells]&quot;.</p>
<p>Within the cell list, each cell is declared with a key=value pair, where the key is the name of the cell and the value is a braced list indicating the details, e.g.:</p>

<pre>      [cells]
      rivendell.example.com = {
        ...
      }
</pre>
<p>A cell definition may contain any number of key=value pairs. The keys that are taken note of are:</p>
<dl> 
<dt>description = &lt;string&gt;</dt> 
<dd>This is a text description for the cell.</dd> 
<dt>show_cell = &lt;boolean&gt;</dt> 
<dd>Whether a cell should be shown in /afs.</dd> 
<dt>use_dns = &lt;boolean&gt;</dt> 
<dd>Whether address look ups for a cell may use the DNS.</dd> 
<dt>kerberos_realm = &lt;string&gt;</dt> 
<dd>The name of the Kerberos realm to use for a cell by default.</dd> 
<dt>servers = { ... }</dt> 
<dd>A list of servers for the cell, where each element in the list is a key=value pair, where the key is the name of a server and the value is a braced section of the details for that server. <p>The elements in the list of server details attached to each server can comprise the following keys:</p> </dd>
</dl> <dl> 
<dt>type = vlserver</dt> 
<dd>The server is an AFS Volume Location server. This is the default.</dd> 
<dt>type = ptserver</dt> 
<dd>The server is an AFS Protection server.</dd> 
<dt>address = [&lt;protocol&gt;/]&lt;address&gt;[:&lt;port&gt;]</dt> 
<dd>Specify a single address for a server. The &quot;address&quot; is required and can be a single IPv4 or a single IPv6 address, and may be brackets with square brackets (to avoid confusion with the port number, if specified). The &quot;protocol&quot; is optional; currently only &quot;udp&quot; is supported. The &quot;port&quot; is also optional and may be specified to change the UDP port from the default for the server type.</dd>
</dl>  <h2>EXAMPLE</h2>
<pre>      [defaults]
      thiscell = rivendell.example.com
      sysname = fedora28_x86 amd64_linux
      [cells]
      corp.example.com = {
        description = &quot;Valinor Corporation cell&quot;
        use_dns = yes
        servers = {
                manwe.corp.example.com = {
                        address = 2001:db8:123::13
                        address = 203.0.113.19
                }
                ulmo.corp.example.com = {
                        address = [2001:db8:123::750c:1234]:6666
                        address = 203.0.113.3:6666
                }
                aule.corp.example.com = {
                        address = udp/[2001:db8:123::abcd:9090]
                        address = udp/203.0.113.189
                }
                namo.corp.example.com = {
                        type = ptserver
                        address = 2001:db8:123::8888
                        address = 203.0.113.88
                }
        }
      }
      rivendell.example.com = {
        description = &quot;Last Homely Cell&quot;
        servers = {
                elrond.rivendell.example.com = {
                        address = 192.0.2.23
                }
                arwen.rivendell.example.com = {
                        address = 192.0.2.75
                }
        }
      }
</pre> <h2>SEE ALSO</h2>
<p><b>kafs</b>(7), <b>kafs-check-config</b>(8), <b>kafs-preload</b>(8), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
