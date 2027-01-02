---
title: "Rex::Commands::Sync(3)"
name: "rex-commands-sync"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-sync/"
description: "Rex::Commands::Sync – Sync directories"
---

<p>Rex::Commands::Sync – Sync directories</p> <h2>DESCRIPTION</h2>
<p>This module can sync directories between your Rex system and your servers without the need of rsync.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Sync;
 task "prepare", "mysystem01", sub {
   # upload directory recursively to remote system.
   sync_up "/local/directory", "/remote/directory";
   sync_up "/local/directory", "/remote/directory", {
     # setting custom file permissions for every file
     files =&gt; {
       owner =&gt; "foo",
       group =&gt; "bar",
       mode  =&gt; 600,
     },
     # setting custom directory permissions for every directory
     directories =&gt; {
       owner =&gt; "foo",
       group =&gt; "bar",
       mode  =&gt; 700,
     },
     exclude =&gt; [ '*.tmp' ],
     parse_templates =&gt; TRUE|FALSE,
     on_change =&gt; sub {
      my (@files_changed) = @_;
     },
   };
   # download a directory recursively from the remote system to the local machine
   sync_down "/remote/directory", "/local/directory";
 };</code></pre>
