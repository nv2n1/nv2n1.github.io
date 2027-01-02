---
title: "Data::UUID::LibUUID::DataUUIDCompat(3)"
name: "data-uuid-libuuid-datauuidcompat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-uuid-libuuid-datauuidcompat/"
description: "Data::UUID::LibUUID::DataUUIDCompat – Drop in Data::UUID replacement"
---

<p>Data::UUID::LibUUID::DataUUIDCompat – Drop in Data::UUID replacement</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::UUID::LibUUID::DataUUIDCompat;
    my $uuid_gen = Data::UUID::LibUUID::DataUUIDCompat-&gt;new; # Data::UUID-&gt;new;
    my $bin_uuid = $uuid_gen-&gt;create;</code></pre><h2>DESCRIPTION</h2>
<p>See Data::UUID for the API.</p>
<p>Note that this module does not support version 3 UUIDs (namespace based UUIDs), so &quot;create_from_name&quot; is faked. The UUID</p>
