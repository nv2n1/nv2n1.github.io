---
title: "Rex::Group::Lookup::INI(3)"
name: "rex-group-lookup-ini"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-ini/"
description: "Rex::Group::Lookup::INI – read host names and groups from an INI style file"
---

<p>Rex::Group::Lookup::INI – read host names and groups from an INI style file</p> <h2>DESCRIPTION</h2>
<p>With this module you can define host groups in an INI style file.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::INI;
 groups_file 'file.ini';</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>groups_file($file)</h3>
<p>With this function you can read groups from INI style files.</p>
<p>File example:</p>

<pre> # servers.ini
 [webservers]
 fe01
 fe02
 [backends]
 be[01..03]
</pre>
<p>It supports the same expressions as the group command.</p>
<p>Since 0.42, it also supports custom host properties if the use_server_auth feature flag is enabled:</p>

<pre> # servers.ini
 [webservers]
 server01 user=root password=foob4r sudo=true services=apache,memcache
 # Rexfile
 use Rex -feature =&gt; ['use_server_auth'];
 task 'list_services', group =&gt; 'webservers', sub {
   say connection-&gt;server-&gt;option('services');
 }
</pre>
