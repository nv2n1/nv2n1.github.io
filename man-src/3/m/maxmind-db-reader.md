---
title: "MaxMind::DB::Reader(3)"
name: "maxmind-db-reader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-maxmind-db-reader/"
description: "MaxMind::DB::Reader – Read MaxMind DB files and look up IP addresses"
---

<p>MaxMind::DB::Reader – Read MaxMind DB files and look up IP addresses</p> <h2>VERSION</h2>
<p>version 1.000014</p> <h2>SYNOPSIS</h2>
<pre><code>    my $reader = MaxMind::DB::Reader-&gt;new( file =&gt; 'path/to/database.mmdb' );
    my $record = $reader-&gt;record_for_address('1.2.3.4');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a low-level interface to the MaxMind DB file format &lt;http://maxmind.github.io/MaxMind-DB/&gt;.</p>
<p>If you are looking for an interface to MaxMind's GeoIP2 or GeoLite2 downloadable databases &lt;http://dev.maxmind.com/geoip/&gt;, you should also check out the GeoIP2 distribution. That distribution provides a higher level OO interface to those databases.</p>
<p>This API will work with any MaxMind DB databases, regardless of whether it is a GeoIP2 database or not. In addition, if speed is critical, this API will always be faster than the GeoIP2 modules, since it returns results as a raw Perl data structure rather than as an object.</p> <h2>PURE PERL VERSUS XS</h2>
<p>The MaxMind-DB-Reader distribution ships with a single pure Perl implementation of the Reader API. There is a separate distribution on CPAN, MaxMind::DB::Reader::XS, that provides an XS implementation which links against libmaxminddb &lt;http://maxmind.github.io/libmaxminddb/&gt;.</p>
<p>The XS implementation is approximately 100 times faster than the pure Perl implementation, so if speed is important to you, we highly recommend that you install it!</p>
<p>If you install the XS implementation it will be automatically loaded. You do not need to change your code to take advantage of it.</p> <h2>API</h2>
<p>This module provides the following API:</p> <h3>MaxMind::DB::Reader-&gt;new( file =&gt; $path )</h3>
<p>This method returns a new reader object. Note that the class of the object returned will actually be either MaxMind::DB::Reader::PP or MaxMind::DB::Reader::XS.</p>
<p>If you need to check that an object is a valid reader, you should check that the object does the &quot;MaxMind::DB::Reader::Role::Reader&quot; role.</p>
<p>The &quot;file&quot; parameter is a required attribute for the constructor. It must be a string containing a path to a file. The constructor will die if the file provided is not readable.</p>
<p>You can also pass an additional parameter, &quot;data_source&quot;, which must be a valid filehandle. This is useful in testing. For example, you can have the reader read from a filehandle opened to a scalar reference. Under normal usage, the reader simply opens the provided file to read from.</p> <h3>$reader-&gt;record_for_address($ip_address)</h3>
<p>This method takes an IPv4 or IPv6 address as a string. This can be either a dotted quad (1.2.3.4) or any valid IPv6 format (&quot;abcd::1234&quot;, &quot;::1.2.3.4&quot;, etc.).</p>
<p>This method will die if the address is not a valid IP address.</p>
<p>The method returns the data associated with the IP address. Depending on the contents of the database, this can be a scalar or a reference to an array or hash.</p> <h3>$reader-&gt;iterate_search_tree( $data_callback, $node_callback )</h3>
<p>This method iterates over the entire search tree, calling the callbacks you provided for each data record and node in the tree.</p>
<p>Both callbacks are optional (although calling this with neither will do a lot of work for no good reason).</p>
<p>The node callback is called for every node in the database's search tree. This callback is called with three arguments. These are the node's number (which is based on its position in the file) and the values of its left and right records. These values are themselves numbers. See the MaxMind DB spec &lt;http://maxmind.github.io/MaxMind-DB/&gt; for more details on what node record values mean.</p>
<p>The data callback is called for records that point to the database's data section. The first two arguments identify the network that the data record applies to. The first argument is an IP address as an integer and the second is a network mask length. The final argument is the data associated with the network.</p> <h3>$reader-&gt;<b>metadata()</b></h3>
<p>This method returns a MaxMind::DB::Metadata object for the database.</p> <h3>$reader-&gt;<b>file()</b></h3>
<p>This method returns the file path passed to the constructor.</p> <h2>VERSIONING POLICY</h2>
<p>This module uses semantic versioning as described by &lt;http://semver.org/&gt;. Version numbers can be read as X.YYYZZZ, where X is the major number, YYY is the minor number, and ZZZ is the patch number.</p> <h2>SUPPORT</h2>
<p>This module is deprecated and will only receive fixes for major bugs and security vulnerabilities. New features and functionality will not be added.</p>
<p>Please report all issues with this code using the GitHub issue tracker at &lt;https://github.com/maxmind/MaxMind-DB-Reader-perl/issues&gt;.</p>
<p>Bugs may be submitted through &lt;https://github.com/maxmind/MaxMind-DB-Reader-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;drolsky@maxmind.com&gt;</li> <li>Olaf Alders &lt;oalders@maxmind.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Greg Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Mateu X Hunter &lt;mhunter@maxmind.com&gt;</li> <li>Ran Eilam &lt;reilam@maxmind.com&gt;</li> <li>William Stevenson &lt;skyblue@skybluecircles.com&gt;</li> <li>Will Storey &lt;wstorey@maxmind.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019 by MaxMind, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
