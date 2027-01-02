---
title: "Parse::Binary::FixedFormat::Variants(3)"
name: "parse-binary-fixedformat-variants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-binary-fixedformat-variants/"
description: "Parse::Binary::FixedFormat::Variants – Convert between variant records and hashes"
---

<p>Parse::Binary::FixedFormat::Variants – Convert between variant records and hashes</p> <h2>DESCRIPTION</h2>
<p><b>Parse::Binary::FixedFormat</b> supports variant record formats. To describe a variant structure, pass a hash reference containing the following elements to <b>new</b>. The object returned to handle variant records will be a <b>Parse::Binary::FixedFormat::Variants</b>.</p>
<dl> 
<dt>Chooser</dt> 
<dd>When converting a buffer to a hash, this subroutine is invoked after applying the first format to the buffer. The generated hash reference is passed to this routine. Any field names specified in the first format are available to be used in making a decision on which format to use to decipher the buffer. This routine should return the index of the proper format specification. <p>When converting a hash to a buffer, this subroutine is invoked first to choose a packing format. Since the same function is used for both conversions, this function should restrict itself to field names that exist in format 0 and those fields should exist in the same place in all formats.</p> </dd> 
<dt>Formats</dt> 
<dd>This is a reference to a list of formats. Each format contains a list of field specifications.</dd>
</dl>
<p>For example:</p>

<pre>    my $cvt = new Parse::Binary::FixedFormat {
        Chooser =&gt; sub { my $rec=shift;
                         $rec-&gt;{RecordType} eq '0' ? 1 : 2
                       },
        Formats =&gt; [ [ 'RecordType:A1' ],
                     [ 'RecordType:A1', 'FieldA:A6', 'FieldB:A4:4' ],
                     [ 'RecordType:A1', 'FieldC:A4', 'FieldD:A18' ] ]
        };
    my $rec0 = $cvt-&gt;unformat(&quot;0FieldAB[0]B[1]B[2]B[3]&quot;);
    my $rec1 = $cvt-&gt;unformat(&quot;1FldC&lt;-----FieldD-----&gt;&quot;);
</pre>
<p>In the above example, the &quot;Chooser&quot; function looks at the contents of the &quot;RecordType&quot; field. If it contains a '0', format 1 is used. Otherwise, format 2 is used.</p>
<p><b>Parse::Binary::FixedFormat::Variants</b> can be used is if it were a <b>Parse::Binary::FixedFormat</b>. The &quot;format&quot; and &quot;unformat&quot; methods will determine which variant to use automatically. The &quot;blank&quot; method requires an argument that specifies the variant number.</p> <h2>ATTRIBUTES</h2>
<p>Each Parse::Binary::FixedFormat::Variants instance contains the following attributes.</p>
<dl> 
<dt>Layouts</dt> 
<dd>Contains an array of Parse::Binary::FixedFormat objects. Each of these objects is responsible for converting a single record format variant.</dd> 
<dt>Chooser</dt> 
<dd>This attribute contains the function that chooses which variant to apply to the record.</dd>
</dl> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Based on Data::FixedFormat::Variants, written by Thomas Pfau &lt;pfau@nbpfaus.net&gt; http://nbpfaus.net/~pfau/.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2009 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>Copyright (C) 2000,2002 Thomas Pfau. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
