---
title: "aklog-kafs(1)"
name: "aklog-kafs"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aklog-kafs/"
description: "aklog-kafs – AFS Kerberos authentication tool"
---

<p>aklog-kafs – AFS Kerberos authentication tool</p> <h2>SYNOPSIS</h2>
<pre><code>aklog-kafs [-dhkV] [&lt;cell&gt; [&lt;realm&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to get an authentication ticket from Kerberos that can be used by the in-kernel AFS filesystem (kAFS) to perform authenticated and encrypted accesses to the an AFS cell. Without this only unencrypted anonymous accesses can be made.</p>
<p>Before calling this, the &quot;kinit&quot; program or similar should be invoked to authenticate with the appropriate Kerberos server.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>&lt;cell&gt;</dt> 
<dd>This is the name of the cell with which the ticket is intended to be used. If not given, the name of the default cell will be read from &quot;/proc/net/afs/rootcell&quot; and used instead. <p>The root cell can be set in the &quot;/etc/kafs/client&quot; configuration file by setting the &quot;thiscell&quot; in the &quot;[defaults]&quot; section. If the value of thiscell is changed in the configuration file than &quot;kafs-preload&quot; needs to be run to refresh the value in the &quot;/proc/net/afs/rootcell&quot; file.</p> </dd> 
<dt>&lt;realm&gt;</dt> 
<dd>This is the name of the Kerberos realm from which the ticket will be obtained.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-h&quot;</dt> 
<dd>Display help text and exit.</dd> 
<dt>&quot;-d&quot;</dt> 
<dd>Display processing messages. Specifying &quot;-d&quot; more than once increases the verbosity of the messages.</dd> 
<dt>&quot;-k&quot;</dt> 
<dd>Manually specify keyring to add AFS key into. Otherwise, a session keyring will be used first if found before automatically switching to the uid-session keyring. <p>Valid values are:</p>  <pre>         session
         uid-session
    </pre> </dd> 
<dt>&quot;-V&quot;</dt> 
<dd>Show version and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>      # aklog-kafs -d
      Default cell from /proc/net/afs/rootcell: ca-zephyr.org
      Realm: CA-ZEPHYR.ORG
      CELL ca-zephyr.org
      PRINC afs/ca-zephyr.org@CA-ZEPHYR.ORG
      successfully added key: 44095043 to session keyring
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b>keyctl</b> (1), <b>kafs-preload</b> (8), <b>kafs-client.conf</b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells &lt;dhowells@redhat.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
