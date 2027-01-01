---
title: "idx_structure(3)"
name: "idx_structure"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idx_structure/"
description: "doctools::idx::structure – Docidx serialization utilities"
---

<p>doctools::idx::structure – Docidx serialization utilities</p> <h2>SYNOPSIS</h2>
<p>package require doctools::idx::structure ?0.2?</p><p>package require Tcl 8.5 9</p><p>package require logger</p><p>package require snit</p><p>::doctools::idx::structure verify serial ?canonvar?</p><p>::doctools::idx::structure verify-as-canonical serial</p><p>::doctools::idx::structure canonicalize serial</p><p>::doctools::idx::structure print serial</p><p>::doctools::idx::structure merge seriala serialb</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to work with the serializations of keyword indices as managed by the doctools system v2, and specified in section <b>Keyword index serialization format</b>.</p>
<p>This is an internal package of doctools, for use by the higher level packages handling keyword indices and their conversion into and out of various other formats, like documents written using <i>docidx</i> markup.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::idx::structure</b> <b>verify</b> <i>serial</i> ?<i>canonvar</i>?</dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>regular</i> serialization of a keyword index and will throw an error if that is not the case. The result of the command is the empty string. <p>If the argument <i>canonvar</i> is specified it is interpreted as the name of a variable in the calling context. This variable will be written to if and only if <i>serial</i> is a valid regular serialization. Its value will be a boolean, with <b>True</b> indicating that the serialization is not only valid, but also <i>canonical</i>. <b>False</b> will be written for a valid, but non-canonical serialization.</p> <p>For the specification of regular and canonical keyword index serializations see the section <b>Keyword index serialization format</b>.</p> </dd> 
<dt><b>::doctools::idx::structure</b> <b>verify-as-canonical</b> <i>serial</i></dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>canonical</i> serialization of a keyword index and will throw an error if that is not the case. The result of the command is the empty string. <p>For the specification of canonical keyword index serializations see the section <b>Keyword index serialization format</b>.</p> </dd> 
<dt><b>::doctools::idx::structure</b> <b>canonicalize</b> <i>serial</i></dt> 
<dd>This command assumes that the content of <i>serial</i> is a valid <i>regular</i> serialization of a keyword index and will throw an error if that is not the case. <p>It will then convert the input into the <i>canonical</i> serialization of the contained keyword index and return it as its result. If the input is already canonical it will be returned unchanged.</p> <p>For the specification of regular and canonical keyword index serializations see the section <b>Keyword index serialization format</b>.</p> </dd> 
<dt><b>::doctools::idx::structure</b> <b>print</b> <i>serial</i></dt> 
<dd>This command assumes that the argument <i>serial</i> contains a valid regular serialization of a keyword index and returns a string containing that index in a human readable form. <p>The exact format of this form is not specified and cannot be relied on for parsing or other machine-based activities.</p> <p>For the specification of regular keyword index serializations see the section <b>Keyword index serialization format</b>.</p> </dd> 
<dt><b>::doctools::idx::structure</b> <b>merge</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command accepts the regular serializations of two keyword indices and uses them to create their union. The result of the command is the canonical serialization of this unified keyword index. <p>Title and label of the resulting index are taken from the index contained in <i>serialb</i>. The set of keys, references and their connections is the union of the set of keys and references of the two inputs.</p> <p>For the specification of regular and canonical keyword index serializations see the section <b>Keyword index serialization format</b>.</p> </dd>
</dl> <h2>KEYWORD INDEX SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the doctools v2 packages to serialize keyword indices as immutable values for transport, comparison, etc.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a keyword index may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>regular serialization</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>An index serialization is a nested Tcl dictionary.</dd> 
<dt>[2]</dt> 
<dd>This dictionary holds a single key, <b>doctools::idx</b>, and its value. This value holds the contents of the index.</dd> 
<dt>[3]</dt> 
<dd>The contents of the index are a Tcl dictionary holding the title of the index, a label, and the keywords and references. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>title</b></dt> 
<dd>The value is a string containing the title of the index.</dd> 
<dt><b>label</b></dt> 
<dd>The value is a string containing a label for the index.</dd> 
<dt><b>keywords</b></dt> 
<dd>The value is a Tcl dictionary, using the keywords known to the index as keys. The associated values are lists containing the identifiers of the references associated with that particular keyword. <p>Any reference identifier used in these lists has to exist as a key in the <b>references</b> dictionary, see the next item for its definition.</p> </dd> 
<dt><b>references</b></dt> 
<dd>The value is a Tcl dictionary, using the identifiers for the references known to the index as keys. The associated values are 2-element lists containing the type and label of the reference, in this order. <p>Any key here has to be associated with at least one keyword, i.e. occur in at least one of the reference lists which are the values in the <b>keywords</b> dictionary, see previous item for its definition.</p> </dd>
</dl> <dl> 
<dt>[4]</dt> 
<dd>The <i>type</i> of a reference can be one of two values,</dd>
</dl> <dl> 
<dt><b>manpage</b></dt> 
<dd>The identifier of the reference is interpreted as symbolic file name, referring to one of the documents the index was made for.</dd> 
<dt><b>url</b></dt> 
<dd>The identifier of the reference is interpreted as an url, referring to some external location, like a website, etc.</dd>
</dl> <dl> 
<dt>canonical serialization</dt> 
<dd>The canonical serialization of a keyword index has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of the keyword index.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The keys found in all the nested Tcl dictionaries are sorted in ascending dictionary order, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd> 
<dt>[2]</dt> 
<dd>The references listed for each keyword of the index, if any, are listed in ascending dictionary order of their <i>labels</i>, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>deserialization, docidx, doctools, serialization</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
