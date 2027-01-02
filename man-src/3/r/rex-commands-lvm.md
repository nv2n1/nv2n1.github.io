---
title: "Rex::Commands::LVM(3)"
name: "rex-commands-lvm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-lvm/"
description: "Rex::Commands::LVM – Get LVM Information"
---

<p>Rex::Commands::LVM – Get LVM Information</p> <h2>DESCRIPTION</h2>
<p>With this module you can get information of your lvm setup.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::LVM;
 my @physical_devices = pvs;
 my @volume_groups = vgs;
 my @logical_volumes = lvs;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>pvs</h3>
<p>Get Information for all your physical volumes.</p>

<pre> use Data::Dumper;
 use Rex::Commands::LVM;
 task &quot;lvm&quot;, sub {
   my @physical_volumes = pvs;
   for my $physical_volume (@physical_volumes) {
     say Dumper($physical_volume);
   }
 };
</pre> <h3>vgs</h3>
<p>Get Information for all your volume groups.</p>

<pre> use Data::Dumper;
 use Rex::Commands::LVM;
 task &quot;lvm&quot;, sub {
   my @volume_groups = vgs;
   for my $volume_group (@volume_groups) {
     say Dumper($volume_group);
   }
 };
</pre> <h3>lvs</h3>
<p>Get Information for all your logical volumes.</p>

<pre> use Data::Dumper;
 use Rex::Commands::LVM;
 task &quot;lvm&quot;, sub {
   my @logical_volumes = lvs;
   for my $logical_volume (@logical_volumes) {
     say Dumper($logical_volume);
   }
 };
</pre>
