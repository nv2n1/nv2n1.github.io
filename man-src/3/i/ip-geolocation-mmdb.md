---
title: "IP::Geolocation::MMDB(3)"
name: "ip-geolocation-mmdb"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ip-geolocation-mmdb/"
description: "IP::Geolocation::MMDB – Read MaxMind DB files"
---

<p>IP::Geolocation::MMDB – Read MaxMind DB files</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>SYNOPSIS</h2>
<pre><code>  use IP::Geolocation::MMDB;
  my $db = IP::Geolocation::MMDB-&gt;new(file =&gt; '/path/to/Country.mmdb');
  my $metadata = $db-&gt;metadata;
  my $data = $db-&gt;get('1.2.3.4');
  my $country_code = $db-&gt;getcc('2620:fe::9');</code></pre><h2>DESCRIPTION</h2>
<p>A Perl module that reads MaxMind DB files and maps IP addresses to location information such as country and city names.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<pre>  my $db = IP::Geolocation::MMDB-&gt;new(file =&gt; '/path/to/Country.mmdb');
</pre>
<p>Returns a new database object. Dies if the specified file cannot be read.</p> <h3>get</h3>
<pre>  my $data = $db-&gt;get($ip_address);
  my ($data, $prefix_length) = $db-&gt;get($ip_address);
</pre>
<p>Takes an IPv4 or IPv6 address as a string and returns the data associated with the IP address or the undefined value. In list context, the data and the network prefix length associated with the IP address are returned. Dies if the address is not a valid IP address.</p>
<p>The returned data is usually a hash reference but could also be a an array reference or a scalar for custom databases. Here's an example from an IP to city database:</p>

<pre>  {
    city =&gt; {
      geoname_id =&gt; 2950159,
      names      =&gt; {
        en =&gt; &quot;Berlin&quot;
      }
    },
    country =&gt; {
      geoname_id =&gt; 2921044,
      iso_code   =&gt; &quot;DE&quot;,
      names      =&gt; {
        en =&gt; &quot;Germany&quot;,
        fr =&gt; &quot;Allemagne&quot;
      }
    },
    location =&gt; {
      latitude  =&gt; 52.524,
      longitude =&gt; 13.411
    }
  }
</pre> <h3>getcc</h3>
<pre>  my $country_code = $db-&gt;getcc($ip_address);
</pre>
<p>Takes an IPv4 or IPv6 address as a string and returns a two-letter country code or the undefined value. Dies if the address is not a valid IP address.</p> <h3>record_for_address</h3>
<pre>  my $data = $db-&gt;record_for_address($ip_address);
</pre>
<p>An alias for &quot;get&quot; that always returns a scalar.</p> <h3>iterate_search_tree</h3>
<pre>  sub data_callback {
    my ($numeric_ip, $prefix_length, $data) = @_;
  }
  sub node_callback {
    my ($node_number, $left_node_number, $right_node_number) = @_;
  }
  $db-&gt;iterate_search_tree(\&amp;data_callback, \&amp;node_callback);
</pre>
<p>Iterates over the entire search tree. Calls the provided callbacks for each data record and node in the tree. Both callbacks are optional.</p>
<p>The data callback is called with a numeric IP address as a Math::BigInt object, a network prefix length and the data associated with the network.</p>
<p>The node callback is called with the node's number in the tree and the children's node numbers.</p> <h3>metadata</h3>
<pre>  my $metadata = $db-&gt;metadata;
</pre>
<p>Returns an IP::Geolocation::MMDB::Metadata object for the database.</p> <h3>file</h3>
<pre>  my $file = $db-&gt;file;
</pre>
<p>Returns the file path passed to the constructor.</p> <h3>libmaxminddb_version</h3>
<pre>  my $version = IP::Geolocation::MMDB::libmaxminddb_version;
</pre>
<p>Returns the libmaxminddb version.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>The &quot;file&quot; parameter is mandatory</b></dt> 
<dd>The constructor was called without a database filename.</dd> 
<dt><b>Error opening database file</b></dt> 
<dd>The database file could not be read.</dd> 
<dt><b>The IP address you provided is not a valid IPv4 or IPv6 address</b></dt> 
<dd>A parameter did not contain a valid IP address.</dd> 
<dt><b>Error looking up IP address</b></dt> 
<dd>A database error occurred while looking up an IP address.</dd> 
<dt><b>Entry data error looking up</b></dt> 
<dd>A database error occurred while reading the data associated with an IP address.</dd> 
<dt><b>Error getting metadata</b></dt> 
<dd>An error occurred while reading the database's metadata.</dd> 
<dt><b>Invalid record when reading node</b></dt> 
<dd>Either an invalid node was looked up or the database is corrupt.</dd> 
<dt><b>Unknown record type</b></dt> 
<dd>An unknown record type was found in the database.</dd> 
<dt><b>Invalid depth when reading node</b></dt> 
<dd>An error occurred while traversing the search tree.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<p>Requires Math::BigInt version 1.999806, which is distributed with Perl 5.26 and newer. Requires libmaxminddb 1.2.0 or newer.</p>
<p>Requires a database in the MaxMind DB file format from MaxMind &lt;https://www.maxmind.com/&gt; or DP-IP.com &lt;https://db-ip.com/&gt;.</p>
<p>Alien::libmaxminddb from CPAN is a build dependency. The built module does only depend on modules that are distributed with Perl.</p>
<p>Install &quot;pkg-config&quot; and &quot;libmaxminddb-devel&quot; or &quot;libmaxminddb-dev&quot; if you would like to use your operating system's libmaxminddb library.</p> <h2>INCOMPATIBILITIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>If your Perl interpreter does not support 64-bit integers, MMDB_DATA_TYPE_UINT64 values are put into Math::BigInt objects.</p>
<p>MMDB_DATA_TYPE_UINT128 values are put into Math::BigInt objects.</p>
<p>IP::Geolocation::MMDB can replace MaxMind::DB::Reader in many cases with the following differences:</p>
<ul> <li>The classes aren't Moo classes.</li> <li>There is no replacement for MaxMind::DB::Reader::Decoder.</li>
</ul>
<p>Create the file <i>MaxMind/DB/Reader.pm</i> in your @INC path if you want to try IP::Geolocation::MMDB as a replacement for MaxMind::DB::Reader:</p>

<pre>  use IP::Geolocation::MMDB;
  @MaxMind::DB::Reader::ISA = qw(IP::Geolocation::MMDB);
  1;
</pre> <h2>SEE ALSO</h2>
<p>See Geo::Location::IP for object-oriented wrapper classes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to all who have contributed patches and reported bugs:</p>
<dl> 
<dt>•</dt> 
<dd>Yujuan Jiang</dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Vögele &lt;voegelas@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2025 Andreas Vögele</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
