---
title: "import_docidx(3)"
name: "import_docidx"
section: "3"
letter: "i"
url: "/docs/linux/man/3-import_docidx/"
description: "doctools::idx::import::docidx – docidx import plugin"
---

<p>doctools::idx::import::docidx – docidx import plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::idx::import::docidx ?0.2.1?</p><p>package require doctools::idx::parse</p><p>package require doctools::idx::structure</p><p>package require doctools::msgcat</p><p>package require doctools::tcl::parse</p><p>package require fileutil</p><p>package require logger</p><p>package require snit</p><p>package require struct::list</p><p>package require struct::set</p><p>package require struct::stack</p><p>package require struct::tree</p><p>package require treeql</p><p>import string configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools keyword index import plugin for the parsing of docidx markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling keyword indices, especially <b>doctools::idx::import</b>, the import manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::idx::import</b> and the import manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the docidx import plugin API version 2.</p>
<dl> 
<dt><b>import</b> <i>string</i> <i>configuration</i></dt> 
<dd>This command takes the <i>string</i> and parses it as docidx markup encoding a keyword index, in the context of the specified <i>configuration</i> (a dictionary). The result of the command is the canonical serialization of that keyword index, in the form specified in section <b>Keyword index serialization format</b>.</dd>
</dl> <h2>[DOCIDX] NOTATION OF KEYWORD INDICES</h2>
<p>The docidx format for keyword indices, also called the <i>docidx markup language</i>, is too large to be covered in single section. The interested reader should start with the document</p>
<dl> 
<dt>[1]</dt> 
<dd><i>docidx language introduction</i></dd>
</dl>
<p>and then proceed from there to the formal specifications, i.e. the documents</p>
<dl> 
<dt>[1]</dt> 
<dd><i>docidx language syntax</i> and</dd> 
<dt>[2]</dt> 
<dd><i>docidx language command reference</i>.</dd>
</dl>
<p>to get a thorough understanding of the language.</p> <h2>KEYWORD INDEX SERIALIZATION FORMAT</h2>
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
<p>deserialization, docidx, doctools, import, index</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
