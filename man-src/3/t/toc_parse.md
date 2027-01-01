---
title: "toc_parse(3)"
name: "toc_parse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_parse/"
description: "doctools::toc::parse – Parsing text in doctoc format"
---

<p>doctools::toc::parse – Parsing text in doctoc format</p> <h2>SYNOPSIS</h2>
<p>package require doctools::toc::parse ?0.2?</p><p>package require Tcl 8.5 9</p><p>package require doctools::toc::structure</p><p>package require doctools::msgcat</p><p>package require doctools::tcl::parse</p><p>package require fileutil</p><p>package require logger</p><p>package require snit</p><p>package require struct::list</p><p>package require struct::stack</p><p>::doctools::toc::parse text text</p><p>::doctools::toc::parse file path</p><p>::doctools::toc::parse includes</p><p>::doctools::toc::parse include add path</p><p>::doctools::toc::parse include remove path</p><p>::doctools::toc::parse include clear</p><p>::doctools::toc::parse vars</p><p>::doctools::toc::parse var set name value</p><p>::doctools::toc::parse var unset name</p><p>::doctools::toc::parse var clear ?pattern?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to parse text written in the <i>doctoc</i> markup language and convert it into the canonical serialization of the table of contents encoded in the text. See the section <b>ToC serialization format</b> for specification of their format.</p>
<p>This is an internal package of doctools, for use by the higher level packages handling <i>doctoc</i> documents.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::toc::parse</b> <b>text</b> <i>text</i></dt> 
<dd>The command takes the string contained in <i>text</i> and parses it under the assumption that it contains a document written using the <i>doctoc</i> markup language. An error is thrown if this assumption is found to be false. The format of these errors is described in section <b>Parse errors</b>. <p>When successful the command returns the canonical serialization of the table of contents which was encoded in the text. See the section <b>ToC serialization format</b> for specification of that format.</p> </dd> 
<dt><b>::doctools::toc::parse</b> <b>file</b> <i>path</i></dt> 
<dd>The same as <b>text</b>, except that the text to parse is read from the file specified by <i>path</i>.</dd> 
<dt><b>::doctools::toc::parse</b> <b>includes</b></dt> 
<dd>This method returns the current list of search paths used when looking for include files.</dd> 
<dt><b>::doctools::toc::parse</b> <b>include add</b> <i>path</i></dt> 
<dd>This method adds the <i>path</i> to the list of paths searched when looking for an include file. The call is ignored if the path is already in the list of paths. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::toc::parse</b> <b>include remove</b> <i>path</i></dt> 
<dd>This method removes the <i>path</i> from the list of paths searched when looking for an include file. The call is ignored if the path is not contained in the list of paths. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::toc::parse</b> <b>include clear</b></dt> 
<dd>This method clears the list of search paths for include files.</dd> 
<dt><b>::doctools::toc::parse</b> <b>vars</b></dt> 
<dd>This method returns a dictionary containing the current set of predefined variables known to the <b>vset</b> markup command during processing.</dd> 
<dt><b>::doctools::toc::parse</b> <b>var set</b> <i>name</i> <i>value</i></dt> 
<dd>This method adds the variable <i>name</i> to the set of predefined variables known to the <b>vset</b> markup command during processing, and gives it the specified <i>value</i>. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::toc::parse</b> <b>var unset</b> <i>name</i></dt> 
<dd>This method removes the variable <i>name</i> from the set of predefined variables known to the <b>vset</b> markup command during processing. The method returns the empty string as its result.</dd> 
<dt><b>::doctools::toc::parse</b> <b>var clear</b> ?<i>pattern</i>?</dt> 
<dd>This method removes all variables matching the <i>pattern</i> from the set of predefined variables known to the <b>vset</b> markup command during processing. The method returns the empty string as its result. <p>The pattern matching is done with <b>string match</b>, and the default pattern used when none is specified, is <b>*</b>.</p> </dd>
</dl> <h2>PARSE ERRORS</h2>
<p>The format of the parse error messages thrown when encountering violations of the <i>doctoc</i> markup syntax is human readable and not intended for processing by machines. As such it is not documented.</p>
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
<dd>A list of details for the error, like the markup command involved. In the case of message code <b>doctoc/include/syntax</b> this value is the set of errors found in the included file, using the format described here.</dd>
</dl> <h2>[DOCTOC] NOTATION OF TABLES OF CONTENTS</h2>
<p>The doctoc format for tables of contents, also called the <i>doctoc markup language</i>, is too large to be covered in single section. The interested reader should start with the document</p>
<dl> 
<dt>[1]</dt> 
<dd><i>doctoc language introduction</i></dd>
</dl>
<p>and then proceed from there to the formal specifications, i.e. the documents</p>
<dl> 
<dt>[1]</dt> 
<dd><i>doctoc language syntax</i> and</dd> 
<dt>[2]</dt> 
<dd><i>doctoc language command reference</i>.</dd>
</dl>
<p>to get a thorough understanding of the language.</p> <h2>TOC SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the doctools v2 packages to serialize tables of contents as immutable values for transport, comparison, etc.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a table of contents may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>regular serialization</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>The serialization of any table of contents is a nested Tcl dictionary.</dd> 
<dt>[2]</dt> 
<dd>This dictionary holds a single key, <b>doctools::toc</b>, and its value. This value holds the contents of the table of contents.</dd> 
<dt>[3]</dt> 
<dd>The contents of the table of contents are a Tcl dictionary holding the title of the table of contents, a label, and its elements. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>title</b></dt> 
<dd>The value is a string containing the title of the table of contents.</dd> 
<dt><b>label</b></dt> 
<dd>The value is a string containing a label for the table of contents.</dd> 
<dt><b>items</b></dt> 
<dd>The value is a Tcl list holding the elements of the table, in the order they are to be shown. <p>Each element is a Tcl list holding the type of the item, and its description, in this order. An alternative description would be that it is a Tcl dictionary holding a single key, the item type, mapped to the item description.</p> <p>The two legal item types and their descriptions are</p> </dd>
</dl> <dl> 
<dt><b>reference</b></dt> 
<dd>This item describes a single entry in the table of contents, referencing a single document. To this end its value is a Tcl dictionary containing an id for the referenced document, a label, and a longer textual description which can be associated with the entry. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>id</b></dt> 
<dd>The value is a string containing the id of the document associated with the entry.</dd> 
<dt><b>label</b></dt> 
<dd>The value is a string containing a label for this entry. This string also identifies the entry, and no two entries (references and divisions) in the containing list are allowed to have the same label.</dd> 
<dt><b>desc</b></dt> 
<dd>The value is a string containing a longer description for this entry.</dd>
</dl> <dl> 
<dt><b>division</b></dt> 
<dd>This item describes a group of entries in the table of contents, inducing a hierarchy of entries. To this end its value is a Tcl dictionary containing a label for the group, an optional id to a document for the whole group, and the list of entries in the group. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>id</b></dt> 
<dd>The value is a string containing the id of the document associated with the whole group. This key is optional.</dd> 
<dt><b>label</b></dt> 
<dd>The value is a string containing a label for the group. This string also identifies the entry, and no two entries (references and divisions) in the containing list are allowed to have the same label.</dd> 
<dt><b>items</b></dt> 
<dd>The value is a Tcl list holding the elements of the group, in the order they are to be shown. This list has the same structure as the value for the keyword <b>items</b> used to describe the whole table of contents, see above. This closes the recusrive definition of the structure, with divisions holding the same type of elements as the whole table of contents, including other divisions.</dd>
</dl> <dl> 
<dt>canonical serialization</dt> 
<dd>The canonical serialization of a table of contents has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of this table of contents.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The keys found in all the nested Tcl dictionaries are sorted in ascending dictionary order, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>doctoc, doctools, lexer, parser</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
