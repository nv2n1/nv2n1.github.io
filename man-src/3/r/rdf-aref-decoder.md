---
title: "RDF::aREF::Decoder(3)"
name: "rdf-aref-decoder"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-aref-decoder/"
description: "RDF::aREF::Decoder – decode another RDF Encoding Form (to RDF triples)"
---

<p>RDF::aREF::Decoder – decode another RDF Encoding Form (to RDF triples)</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::aREF::Decoder;
    RDF::aREF::Decoder-&gt;new( %options )-&gt;decode( $aref );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a decoder from another RDF Encoding Form (aREF), given as in form of Perl arrays, hashes, and Unicode strings, to RDF triples.</p> <h2>OPTIONS</h2> <h3>ns</h3>
<p>A default namespace map, given either as hash reference or as version string of module RDF::NS. Set to the most recent version of RDF::NS by default, but relying on a default value is not recommended!</p> <h3>callback</h3>
<p>A code reference that is called for each triple with a list of three to five elements:</p>
<dl> 
<dt>subject</dt> 
<dd>The subject IRI or subject blank node as string. Blank nodes always start with &quot;_:&quot;.</dd> 
<dt>predicate</dt> 
<dd>The predicate IRI.</dd> 
<dt>object</dt> 
<dd>The object IRI or object blank node or literal object as string. Blank nodes always start with &quot;_:&quot; and literal objects can be detected by existence of the (possibly empty) language or datatype element.</dd> 
<dt>language</dt> 
<dd>The language tag (possible the empty string) for literal objects.</dd> 
<dt>datatype</dt> 
<dd>The object's datatype if object is a literal and datatype is not &quot;http://www.w3.org/2001/XMLSchema#string&quot;.</dd>
</dl>
<p>For convenience an instance of RDF::Trine::Model can also be used as callback.</p> <h3>complain</h3>
<p>What to do on errors. Set to 1 be default (warn). Set to 0 to ignore. Other values will die on errors.</p> <h3>strict</h3>
<p>Enables errors on undefined subjects, predicates, and objects. By default the Perl value &quot;undef&quot; in any part of an encoded RDF triple will silently ignore the triple, so aREF structures can easily be used as templates with optional values.</p> <h3>null</h3>
<p>A null object that is treated equivalent to &quot;undef&quot; if found as object. For instance setting this to the empty string will ignore all triples with the empty string as literal value.</p> <h3>bnode_prefix</h3>
<p>A prefix for blank node identifiers. Defaults to &quot;b&quot;, so blank node identifiers will be &quot;b1&quot;, &quot;b2&quot;, &quot;b3&quot; etc.</p> <h3>bnode_count</h3>
<p>An integer to start creating blank node identifiers with. The default value &quot;0&quot; results in blank node identifiers starting from &quot;b1&quot;. This option can be useful to avoid collision of blank node identifiers when merging multiple aREF instances. The current counter value is accessible as accessor.</p> <h2>METHODS</h2> <h3>decode( $aref [, keep_bnode_map =&gt; 1 ] )</h3>
<p>Encode RDF data given in aREF. Resets all blank node identifier mappings unless option c&lt;keep_bnode_map&gt; is set.</p> <h3>clean_bnodes</h3>
<p>Delete blank node identifier mapping and reset bnode_count.</p> <h2>EXPORTABLE CONSTANTS</h2>
<p>On request this module exports the following regular expressions, as defined in the aREF specification &lt;http://gbv.github.io/aREF/aREF.html&gt;:</p>
<dl> 
<dt>qName</dt> 
 
<dt>blankNode</dt> 
 
<dt>IRIlike</dt> 
 
<dt>languageString</dt> 
 
<dt>languageTag</dt> 
 
<dt>datatypeString</dt> 

</dl> <h2>SEE ALSO</h2>
<p>RDF::aREF::Encoder</p>
