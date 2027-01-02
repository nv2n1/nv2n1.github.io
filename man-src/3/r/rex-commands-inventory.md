---
title: "Rex::Commands::Inventory(3)"
name: "rex-commands-inventory"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-inventory/"
description: "Rex::Commands::Inventory – Get an inventory of your systems"
---

<p>Rex::Commands::Inventory – Get an inventory of your systems</p> <h2>DESCRIPTION</h2>
<p>With this module you can get an inventory of your system.</p>
<p>All these functions will not be reported. These functions don't modify anything.</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 task "inventory", "remoteserver", sub {
   my $inventory = inventory();
   print Dumper($inventory);
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>inventory</h3>
<p>This function returns a hashRef of all gathered hardware. Use the Data::Dumper module to see its structure.</p>

<pre> task &quot;get_inventory&quot;, sub {
   my $inventory = inventory();
   print Dumper($inventory);
 };
</pre>
