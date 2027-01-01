---
title: "idx_parse(3)"
name: "idx_parse"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idx_parse/"
description: "doctools::idx::parse – Parsing text in docidx format"
---

<p>doctools::idx::parse – Parsing text in docidx format</p> <h2>SYNOPSIS</h2>
<p>package require doctools::idx::parse ?0.2?</p><p>package require Tcl 8.5 9</p><p>package require doctools::idx::structure</p><p>package require doctools::msgcat</p><p>package require doctools::tcl::parse</p><p>package require fileutil</p><p>package require logger</p><p>package require snit</p><p>package require struct::list</p><p>package require struct::stack</p><p>::doctools::idx::parse text text</p><p>::doctools::idx::parse file path</p><p>::doctools::idx::parse includes</p><p>::doctools::idx::parse include add path</p><p>::doctools::idx::parse include remove path</p><p>::doctools::idx::parse include clear</p><p>::doctools::idx::parse vars</p><p>::doctools::idx::parse var set name value</p><p>::doctools::idx::parse var unset name</p><p>::doctools::idx::parse var clear ?pattern?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to parse text written in the <i>docidx</i> markup language and convert it into the canonical serialization of the keyword index encoded in the text. See the section <b>Keyword index serialization format</b> for specification of their format.</p>
<p>This is an internal package of doctools, for use by the higher level packages handling <i>docidx</i> documents.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::idx::parse</b> <b>text</b> <i>text</i></dt> 
<dd>The command takes the string contained in <i>text</i> and parses it under the assumption that it contains a document written using the <i>docidx</i> markup language. An error is thrown if this assumption is found to be false. The format of these errors is described in section <b>Parse errors</b>. <p>When successful the command returns the canonical serialization of the keyword index which was encoded in the text. See the section <b>Keyword index serialization format</b> for specification of that format.</p> </dd> 
<dt><b>::doctools::idx::parse</b> <b>file</b> <i>path</i></dt> 
<dd>The same as <b>text</b>, except that the text to parse is read from the file specified by <i>path</i>.</dd> 
<dt><b>::doctools::idx::parse</b> <b>includes</b></dt> 
<dd>This method returns the current list of search paths used when looking for include files.</dd> 
<dt><b>::doctools::idx::parse</b> <b>include add</b> <i>path</i></dt> 
<dd>This method adds the <i>path</i> to the list of paths searched when looking for an include file. The call is ignored if the path is already in the list of paths. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::idx::parse</b> <b>include remove</b> <i>path</i></dt> 
<dd>This method removes the <i>path</i> from the list of paths searched when looking for an include file. The call is ignored if the path is not contained in the list of paths. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::idx::parse</b> <b>include clear</b></dt> 
<dd>This method clears the list of search paths for include files.</dd> 
<dt><b>::doctools::idx::parse</b> <b>vars</b></dt> 
<dd>This method returns a dictionary containing the current set of predefined variables known to the <b>vset</b> markup command during processing.</dd> 
<dt><b>::doctools::idx::parse</b> <b>var set</b> <i>name</i> <i>value</i></dt> 
<dd>This method adds the variable <i>name</i> to the set of predefined variables known to the <b>vset</b> markup command during processing, and gives it the specified <i>value</i>. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::idx::parse</b> <b>var unset</b> <i>name</i></dt> 
<dd>This method removes the variable <i>name</i> from the set of predefined variables known to the <b>vset</b> markup command during processing. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::idx::parse</b> <b>var clear</b> ?<i>pattern</i>?</dt> 
<dd>This method removes all variables matching the <i>pattern</i> from the set of predefined variables known to the <b>vset</b> markup command during processing. The method returns the empty string as its result. <p>The pattern matching is done with <b>string match</b>, and the default pattern used when none is specified, is <b>*</b>.</p> </dd>
</dl> <h2>PARSE ERRORS</h2>
<p>The format of the parse error messages thrown when encountering violations of the <i>docidx</i> markup syntax is human readable and not intended for processing by machines. As such it is not documented.</p>
<p><i>However</i>, the errorCode attached to the message is machine-readable and has the following format:</p>
<dl> 
<dt>[1]</dt> 
<dd>The error code will be a list, each element describing a single error found in the input. The list has at least one element, possibly more.</dd> 
<dt>[2]</dt> 
<dd>Each error element will be a list containing six strings describing an error in detail. The strings will be</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The path of the file the error occurred in. This may be empty.</dd> 
<dt>[2]</dt> 
<dd>The range of the token the error was found at. This range is a two-element list containing the offset of the first and last character in the range, counted from the beginning of the input (file). Offsets are counted from zero.</dd> 
<dt>[3]</dt> 
<dd>The line the first character after the error is on. Lines are counted from one.</dd> 
<dt>[4]</dt> 
<dd>The column the first character after the error is at. Columns are counted from zero.</dd> 
<dt>[5]</dt> 
<dd>The message code of the error. This value can be used as argument to <b>msgcat::mc</b> to obtain a localized error message, assuming that the application had a suitable call of <b>doctools::msgcat::init</b> to initialize the necessary message catalogs (See package <b>doctools::msgcat</b>).</dd> 
<dt>[6]</dt> 
<dd>A list of details for the error, like the markup command involved. In the case of message code <b>docidx/include/syntax</b> this value is the set of errors found in the included file, using the format described here.</dd>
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
<p>docidx, doctools, lexer, parser</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
