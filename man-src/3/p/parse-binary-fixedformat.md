---
title: "Parse::Binary::FixedFormat(3)"
name: "parse-binary-fixedformat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-binary-fixedformat/"
description: "Parse::Binary::FixedFormat – Convert between fixed-length fields and hashes"
---

<p>Parse::Binary::FixedFormat – Convert between fixed-length fields and hashes</p> <h2>SYNOPSIS</h2>
<pre><code>   use Parse::Binary::FixedFormat;
   my $tarhdr =
      new Parse::Binary::FixedFormat [ qw(name:a100 mode:a8 uid:a8 gid:a8 size:a12
                                 mtime:a12 chksum:a8 typeflag:a1 linkname:a100
                                 magic:a6 version:a2 uname:a32 gname:a32
                                 devmajor:a8 devminor:a8 prefix:a155) ];
   my $buf;
   read TARFILE, $buf, 512;
   # create a hash from the buffer read from the file
   my $hdr = $tarhdr-&gt;unformat($buf);   # $hdr gets a hash ref
   # create a flat record from a hash reference
   my $buf = $tarhdr-&gt;format($hdr);     # $hdr is a hash ref
   # create a hash for a new record
   my $newrec = $tarhdr-&gt;blank();</code></pre><h2>DESCRIPTION</h2>
<p><b>Parse::Binary::FixedFormat</b> can be used to convert between a buffer with fixed-length field definitions and a hash with named entries for each field. The perl &quot;pack&quot; and &quot;unpack&quot; functions are used to perform the conversions. <b>Parse::Binary::FixedFormat</b> builds the format string by concatenating the field descriptions and converts between the lists used by &quot;pack&quot; and &quot;unpack&quot; and a hash that can be reference by field name.</p> <h2>METHODS</h2>
<p><b>Parse::Binary::FixedFormat</b> provides the following methods.</p> <h3>new</h3>
<p>To create a converter, invoke the <b>new</b> method with a reference to a list of field specifications.</p>

<pre>    my $cvt =
        new Parse::Binary::FixedFormat [ 'field-name:descriptor:count', ... ];
</pre>
<p>Field specifications contain the following information.</p>
<dl> 
<dt>field-name</dt> 
<dd>This is the name of the field and will be used as the hash index.</dd> 
<dt>descriptor</dt> 
<dd>This describes the content and size of the field. All of the descriptors get strung together and passed to <b>pack</b> and <b>unpack</b> as part of the template argument. See <b>perldoc -f pack</b> for information on what can be specified here. <p>Don't use repeat counts in the descriptor except for string types (&quot;a&quot;, &quot;A&quot;, &quot;h, &quot;H&quot;, and &quot;Z&quot;). If you want to get an array out of the buffer, use the &quot;count&quot; argument.</p> </dd> 
<dt>count</dt> 
<dd>This specifies a repeat count for the field. If specified as a non-zero value, this field's entry in the resultant hash will be an array reference instead of a scalar.</dd>
</dl> <h3>unformat</h3>
<p>To convert a buffer of data into a hash, pass the buffer to the <b>unformat</b> method.</p>

<pre>    $hashref = $cvt-&gt;unformat($buf);
</pre>
<p>Parse::Binary::FixedFormat applies the constructed format to the buffer with &quot;unpack&quot; and maps the returned list of elements to hash entries. Fields can now be accessed by name though the hash:</p>

<pre>    print $hashref-&gt;{field-name};
    print $hashref-&gt;{array-field}[3];
</pre> <h3>format</h3>
<p>To convert the hash back into a fixed-format buffer, pass the hash reference to the <b>format</b> method.</p>

<pre>    $buf = $cvt-&gt;format($hashref);
</pre> <h3>blank</h3>
<p>To get a hash that can be used to create a new record, call the <b>blank</b> method.</p>

<pre>    $newrec = $cvt-&gt;blank();
</pre> <h2>ATTRIBUTES</h2>
<p>Each Parse::Binary::FixedFormat instance contains the following attributes.</p>
<dl> 
<dt>Names</dt> 
<dd>Names contains a list of the field names for this variant.</dd> 
<dt>Count</dt> 
<dd>Count contains a list of occurrence counts. This is used to indicate which fields contain arrays.</dd> 
<dt>Format</dt> 
<dd>Format contains the template string for the Perl <b>pack</b> and <b>unpack</b> functions.</dd>
</dl> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Based on Data::FixedFormat, written by Thomas Pfau &lt;pfau@nbpfaus.net&gt; http://nbpfaus.net/~pfau/.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>Copyright (C) 2000,2002 Thomas Pfau. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
