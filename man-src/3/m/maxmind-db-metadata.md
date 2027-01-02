---
title: "MaxMind::DB::Metadata(3)"
name: "maxmind-db-metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-maxmind-db-metadata/"
description: "MaxMind::DB::Metadata – A class for metadata related to a MaxMind DB database"
---

<p>MaxMind::DB::Metadata – A class for metadata related to a MaxMind DB database</p> <h2>VERSION</h2>
<p>version 0.040001</p> <h2>SYNOPSIS</h2>
<pre><code>    my $reader = MaxMind::DB::Reader-&gt;new( file =&gt; $path );
    my $metadata = $reader-&gt;metadata();
    print $metadata-&gt;description()-&gt;{en};</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an API for representing the metadata of a MaxMind DB database. See http://maxmind.github.io/MaxMind-DB/ for the official format spec.</p> <h2>API</h2>
<p>This class provides methods for each metadata attribute in a database.</p> <h3>$metadata-&gt;<b>binary_format_major_version()</b></h3>
<p>Returns the binary format major version number.</p> <h3>$metadata-&gt;<b>binary_format_minor_version()</b></h3>
<p>Returns the binary format minor version number.</p> <h3>$metadata-&gt;<b>build_epoch()</b></h3>
<p>Returns the database's build timestamp as an epoch value.</p> <h3>$metadata-&gt;<b>database_type()</b></h3>
<p>Returns a string indicating the database's type.</p> <h3>$metadata-&gt;<b>languages()</b></h3>
<p>Returns an arrayref of locale codes indicating what languages this database has information for.</p> <h3>$metadata-&gt;<b>description()</b></h3>
<p>Returns a hashref of descriptions. The keys should be locale codes like &quot;en&quot; or &quot;pt-BR&quot; and the values are the description in that language.</p> <h3>$metadata-&gt;<b>ip_version()</b></h3>
<p>Returns a 4 or 6 indicating what type of IP addresses this database can be used to look up.</p> <h3>$metadata-&gt;<b>node_count()</b></h3>
<p>Returns the number of nodes in the database's search tree.</p> <h3>$metadata-&gt;<b>record_size()</b></h3>
<p>Returns the record size for nodes in the database's search tree.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by MaxMind, Inc..</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
