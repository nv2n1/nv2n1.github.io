---
title: "IP::Geolocation::MMDB::Metadata(3)"
name: "ip-geolocation-mmdb-metadata"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ip-geolocation-mmdb-metadata/"
description: "IP::Geolocation::MMDB::Metadata – Metadata from a MaxMind DB file"
---

<p>IP::Geolocation::MMDB::Metadata – Metadata from a MaxMind DB file</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>SYNOPSIS</h2>
<pre><code>  use IP::Geolocation::MMDB;
  my $db = IP::Geolocation::MMDB-&gt;new(file =&gt; '/path/to/City.mmdb');
  my $metadata = $db-&gt;metadata;</code></pre><h2>DESCRIPTION</h2>
<p>A class for metadata from a MaxMind DB file.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>  my $metadata = IP::Geolocation::MMDB::Metadata-&gt;new(
    binary_format_major_version =&gt; 2,
    binary_format_minor_version =&gt; 0,
    build_epoch   =&gt; time,
    database_type =&gt; 'City',
    languages     =&gt; [qw(en fr pt-BR)],
    description   =&gt; {
      en =&gt; 'IP to city',
      fr =&gt; 'IP vers ville',
    },
    ip_version    =&gt; 6,
    node_count    =&gt; 3829268,
    record_size   =&gt; 28,
  );
</pre>
<p>Returns a new metadata object.</p> <h3>binary_format_major_version</h3>
<pre>  my $major_version = $metadata-&gt;binary_format_major_version;
</pre>
<p>Returns the database format's major version number.</p> <h3>binary_format_minor_version</h3>
<pre>  my $minor_version = $metadata-&gt;binary_format_minor_version;
</pre>
<p>Returns the database format's minor version number.</p> <h3>build_epoch</h3>
<pre>  my $t = gmtime $metadata-&gt;build_epoch;
</pre>
<p>Returns the database's build timestamp as an epoch number.</p> <h3>database_type</h3>
<pre>  my $database_type = $metadata-&gt;database_type;
</pre>
<p>Returns a free-form string indicating the database type.</p> <h3>languages</h3>
<pre>  for my $language (@{$metadata-&gt;languages}) {
    say $language;
  }
</pre>
<p>Returns a reference to an array of locale codes indicating what languages this database has information for.</p> <h3>description</h3>
<pre>  my %description_for = %{$metadata-&gt;description};
  for my $language (keys %description_for) {
    my $description = $description_for{$language};
    say &quot;$language: $description&quot;;
  }
</pre>
<p>Returns a reference to a hash that maps locale codes to strings that describe the database content.</p> <h3>ip_version</h3>
<pre>  my $ip_version = $metadata-&gt;ip_version;
</pre>
<p>Returns 4 or 6.</p> <h3>node_count</h3>
<pre>  my $node_count = $metadata-&gt;node_count;
</pre>
<p>Returns the number of nodes in the database's search tree.</p> <h3>record_size</h3>
<pre>  my $record_size = $metadata-&gt;record_size;
</pre>
<p>Returns the record size for nodes in the database's search tree.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>INCOMPATIBILITIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p>IP::Geolocation::MMDB</p> <h2>AUTHOR</h2>
<p>Andreas Vögele &lt;voegelas@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2025 Andreas Vögele</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
