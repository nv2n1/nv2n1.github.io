---
title: "export_docidx(3)"
name: "export_docidx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-export_docidx/"
description: "doctools::idx::export::docidx – docidx export plugin"
---

<p>doctools::idx::export::docidx – docidx export plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::idx::export::docidx ?0.2.2?</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools keyword index export plugin for the generation of docidx markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling keyword indices, especially <b>doctools::idx::export</b>, the export manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::idx::export</b> and the export manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the docidx export plugin API version 2.</p>
<dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>This command takes the canonical serialization of a keyword index, as specified in section <b>Keyword index serialization format</b>, and contained in <i>serial</i>, the <i>configuration</i>, a dictionary, and generates docidx markup encoding the index. The created string is then returned as the result of the command.</dd>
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
<p>to get a thorough understanding of the language.</p> <h2>CONFIGURATION</h2>
<p>The docidx export plugin recognizes the following configuration variables and changes its behaviour as they specify.</p>
<dl> 
<dt>string <i>user</i></dt> 
<dd>This standard configuration variable contains the name of the user running the process which invoked the export plugin. The plugin puts this information into the provenance comment at the beginning of the generated document.</dd> 
<dt>string <i>file</i></dt> 
<dd>This standard configuration variable contains the name of the file the index came from. This variable may not be set or contain the empty string. The plugin puts this information, if defined, i.e. set and not the empty string, into the provenance comment at the beginning of the generated document.</dd> 
<dt>boolean <i>newlines</i></dt> 
<dd>If this flag is set the plugin will break the generated docidx code across lines, with each markup command on a separate line. <p>If this flag is not set (the default), the whole document will be written on a single line, with minimum spacing between all elements.</p> </dd> 
<dt>boolean <i>indented</i></dt> 
<dd>If this flag is set the plugin will indent the markup commands according to the structure of indices. To make this work this also implies that <b>newlines</b> is set. This effect is independent of the value for <b>aligned</b> however. <p>If this flag is not set (the default), the output is formatted as per the values of <b>newlines</b> and <b>aligned</b>, and no indenting is done.</p> </dd> 
<dt>boolean <i>aligned</i></dt> 
<dd>If this flag is set the generator ensures that the arguments for the <b>manpage</b> and <b>url</b> commands in a keyword section are aligned vertically for a nice table effect. To make this work this also implies that <b>newlines</b> is set. This effect is independent of the value for <b>indented</b> however. <p>If this flag is not set (the default), the output is formatted as per the values of <b>newlines</b> and <b>indented</b>, and no alignment is done.</p> </dd>
</dl>
<p><i>Note</i> that this plugin ignores the standard configuration variables <b>format</b>, and <b>map</b>, and their values.</p> <h2>KEYWORD INDEX SERIALIZATION FORMAT</h2>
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
<p>docidx, doctools, export, index, serialization</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
