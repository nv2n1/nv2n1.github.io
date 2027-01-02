---
title: "Statistics::R::IO::REXPFactory(3)"
name: "statistics-r-io-rexpfactory"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-rexpfactory/"
description: "Statistics::R::IO::REXPFactory – Functions for parsing R data files"
---

<p>Statistics::R::IO::REXPFactory – Functions for parsing R data files</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::REXPFactory qw( unserialize );
    # Assume $data was created by reading, say, an RDS file
    my ($rexp, $state) = @{unserialize($data)}
        or die "couldn't parse";
    
    # If we're reading an RDS file, there should be no data left
    # unparsed
    die 'Unread data remaining in the RDS file' unless $state-&gt;eof;
    # the result of the unserialization is a REXP
    say $rexp;
    # REXPs can be converted to the closest native Perl data type
    print $rexp-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the actual reading of serialized R objects and their conversion to a Statistics::R::REXP. You are not expected to use it directly, as it's normally wrapped by &quot;readRDS&quot; in Statistics::R::IO and &quot;readRData&quot; in Statistics::R::IO.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>unserialize $data</dt> 
<dd>Constructs a Statistics::R::REXP object from its serialization in $data. Returns a pair of the object and the Statistics::R::IO::ParserState at the end of serialization.</dd> 
<dt>intsxp, langsxp, lglsxp, listsxp, rawsxp, realsxp, refsxp, strsxp, symsxp, vecsxp, envsxp, charsxp, cplxsxp, closxp, expsxp, s4sxp</dt> 
<dd>Parsers for the corresponding R SEXP-types.</dd> 
<dt>object_content</dt> 
<dd>Parses object info and its data by sequencing &quot;unpack_object_info&quot; and &quot;object_data&quot;.</dd> 
<dt>unpack_object_info</dt> 
<dd>Parser for serialized object info structure. Returns a hash with keys &quot;is_object&quot;, &quot;has_attributes&quot;, &quot;has_tag&quot;, &quot;object_type&quot;, and &quot;levels&quot;, each corresponding to the field in R serialization described in &lt;http://cran.r-project.org/doc/manuals/r-release/R-ints.html#Serialization-Formats&gt;. An additional key &quot;flags&quot; contains the full 32-bit value as stored in the file.</dd> 
<dt>object_data $obj_info</dt> 
<dd>Parser for a serialized R object, using the object type stored in $obj_info hash's &quot;object_type&quot; key to use the correct parser for the particular type.</dd> 
<dt>vector_and_attributes $object_info, $element_parser, $rexp_class</dt> 
<dd>Convenience parser for vectors, which are serialized first with a SEXP for the vector elements, followed by attributes stored as a tagged pairlist. Attributes are stored only if $object_info indicates their presence, while vector elements are parsed using $element_parser. Finally, the parsed attributes and elements are used as arguments to the constructor of the $rexp_class, which should be a subclass of Statistics::R::REXP::Vector.</dd> 
<dt>header</dt> 
<dd>Parser for header of R serialization: the serialization format (XDR, binary, etc.), the version number of the serialization (currently 2), and two 32-bit integers indicating the version of R which wrote the file followed by the minimal version of R needed to read the format.</dd> 
<dt>xdr, bin</dt> 
<dd>Parsers for RDS header indicating files in XDR or native-binary format.</dd> 
<dt>maybe_long_length</dt> 
<dd>Parser for vector length, allowing for the encoding of 64-bit long vectors introduced in R 3.0.</dd> 
<dt>tagged_pairlist_to_rexp_hash</dt> 
<dd>Converts a pairlist to a REXP hash whose keys are the pairlist's element tags and values the pairlist elements themselves.</dd> 
<dt>tagged_pairlist_to_attribute_hash</dt> 
<dd>Converts object attributes, which are serialized as a pairlist with attribute name in the element's tag, to a hash that can be used as the &quot;attributes&quot; argument to Statistics::R::REXP constructors. <p>Some attributes are serialized using a compact encoding (for instance, when a table's row names are just integers 1:nrows), and this function will decode them to a complete REXP.</p> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
