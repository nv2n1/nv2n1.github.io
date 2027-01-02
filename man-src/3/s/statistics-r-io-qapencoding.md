---
title: "Statistics::R::IO::QapEncoding(3)"
name: "statistics-r-io-qapencoding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-qapencoding/"
description: "Statistics::R::IO::QapEncoding – Functions for parsing Rserve packets"
---

<p>Statistics::R::IO::QapEncoding – Functions for parsing Rserve packets</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::QapEncoding qw( decode );
    # Assume $data comes from an Rserve response body
    my ($rexp, $state) = @{ decode($data) }
        or die "couldn't parse";
    
    # If we're reading a QAP response, there should be no data left
    # unparsed
    die 'Unread data remaining' unless $state-&gt;eof;
    # the result of the unserialization is a REXP
    say $rexp;
    # REXPs can be converted to the closest native Perl data type
    print $rexp-&gt;to_pl;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the actual reading of serialized R objects encoded with Rserve's QAP protocol and their conversion to a Statistics::R::REXP. You are not expected to use it directly, as it's normally wrapped by &quot;evalRserve&quot; in Statistics::R::IO and &quot;eval&quot; in Statistics::R::IO::Rserve.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>decode $data</dt> 
<dd>Constructs a Statistics::R::REXP object from its serialization in $data. Returns a pair of the object and the Statistics::R::IO::ParserState at the end of serialization.</dd> 
<dt>decode_sexp, decode_int</dt> 
<dd>Parsers for Rserve's &quot;DT_SEXP&quot; and &quot;DT_INT&quot; data types, respectively.</dd> 
<dt>dt_sexp_data</dt> 
<dd>Parses the body of an RServe &quot;DT_SEXP&quot; object by parsing its header (&quot;XT_&quot; type and length) and content (done by sequencing &quot;unpack_sexp_info&quot; and &quot;sexp_data&quot;.</dd> 
<dt>unpack_sexp_info</dt> 
<dd>Parser for the header (consisting of the &quot;XT_*&quot; type, flags, and object length) of a serialized SEXP. Returns a hash with keys &quot;object_type&quot;, &quot;has_attributes&quot;, and &quot;length&quot;, each corresponding to the field in R serialization described in QAP1 protocol description &lt;http://www.rforge.net/Rserve/dev.html&gt;.</dd> 
<dt>sexp_data $obj_info</dt> 
<dd>Parser for a QAP-serialized R object, using the object type stored in $obj_info hash's &quot;object_type&quot; key to use the correct parser for the particular type.</dd> 
<dt>intsxp, langsxp, lglsxp, listsxp, rawsxp, dblsxp, cplxsxp, strsxp, symsxp, vecsxp, expsxp, closxp, s4sxp</dt> 
<dd>Parsers for the corresponding R SEXP-types.</dd> 
<dt>nosxp</dt> 
<dd>Parser for the Rserve's &quot;XT_UNKNOWN&quot; type, encoding an R SEXP-type that does not have a corresponding representation in QAP.</dd> 
<dt>maybe_attributes $object_info</dt> 
<dd>Convenience parser for SEXP attributes, which are serialized as a tagged pairlist &quot;XT_LIST_TAG&quot; followed by a SEXP for the object value. Attributes are stored only if $object_info indicates their presence. Returns a pair of $object_info and a hash reference to the attributes, as returned by &quot;tagged_pairlist_to_attribute_hash&quot;.</dd> 
<dt>tagged_pairlist</dt> 
<dd>Parses a pairlist (optionally tagged) and returns an array where each element is a hash containing keys &quot;value&quot; (the REXP of the pairlist element) and, optionally, &quot;tag&quot;.</dd> 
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
