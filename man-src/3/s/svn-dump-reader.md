---
title: "SVN::Dump::Reader(3)"
name: "svn-dump-reader"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump-reader/"
description: "SVN::Dump::Reader – A Subversion dump reader"
---

<p>SVN::Dump::Reader – A Subversion dump reader</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    # !!! You should use SVN::Dump, not SVN::Dump::Reader !!!
    use SVN::Dump::Reader;
    my $reader = SVN::Dump::Reader-&gt;new( $fh );
    my $record = $reader-&gt;read_record();</code></pre><h2>DESCRIPTION</h2>
<p>The SVN::Dump::Reader class implements a reader object for Subversion dumps.</p> <h2>METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt>new( $fh, \%options )</dt> 
<dd>Create a new SVN::Dump::Reader attached to the $fh filehandle. <p>The only supported option is &quot;check_digest&quot;, which is disabled by default.</p> </dd> 
<dt>read_record( )</dt> 
<dd>Read and return a new SVN::Dump::Record object from the dump filehandle. <p>If the option &quot;check_digest&quot; is enabled, this method will recompute the digests for a dump without deltas, based on the information in the &quot;Text-content-md5&quot; and &quot;Text-content-sha1&quot; headers (if the corresponding Digest module is available). In case of a mismatch, the routine will &quot;die()&quot; with an exception complaining about a &quot;checksum mismatch&quot;.</p> </dd> 
<dt>read_header_block( )</dt> 
<dd>Read and return a new SVN::Dump::Headers object from the dump filehandle.</dd> 
<dt>read_property_block( )</dt> 
<dd>Read and return a new SVN::Dump::Property object from the dump filehandle.</dd> 
<dt>read_text_block( )</dt> 
<dd>Read and return a new SVN::Dump::Text object from the dump filehandle.</dd>
</dl>
<p>The &quot;read_...&quot; methods will die horribly if asked to read inconsistent data from a stream.</p> <h2>SEE ALSO</h2>
<p>SVN::Dump, SVN::Dump::Record, SVN::Dump::Headers, SVN::Dump::Property, SVN::Dump::Text.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2013 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
