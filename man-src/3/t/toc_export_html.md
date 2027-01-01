---
title: "toc_export_html(3)"
name: "toc_export_html"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_export_html/"
description: "doctools::toc::export::html – HTML export plugin"
---

<p>doctools::toc::export::html – HTML export plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::toc::export::html ?0.2?</p><p>package require doctools::text</p><p>package require doctools::html</p><p>package require doctools::html::cssdefaults</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools table of contents export plugin for the generation of HTML markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling tables of contents, especially <b>doctools::toc::export</b>, the export manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::toc::export</b> and the export manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the doctoc export plugin API version 2.</p>
<dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>This command takes the canonical serialization of a table of contents, as specified in section <b>ToC serialization format</b>, and contained in <i>serial</i>, the <i>configuration</i>, a dictionary, and generates HTML markup encoding the table. The created string is then returned as the result of the command.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The html export plugin recognizes the following configuration variables and changes its behaviour as they specify.</p>
<dl> 
<dt>string <i>user</i></dt> 
<dd>This standard configuration variable contains the name of the user running the process which invoked the export plugin. The plugin puts this information into the provenance comment at the beginning of the generated document.</dd> 
<dt>string <i>file</i></dt> 
<dd>This standard configuration variable contains the name of the file the table of contents came from. This variable may not be set or contain the empty string. The plugin puts this information, if defined, i.e. set and not the empty string, into the provenance comment at the beginning of the generated document.</dd> 
<dt>dictionary <i>map</i></dt> 
<dd>This standard configuration variable contains a dictionary mapping from the (symbolic) document ids in reference entries to the actual filenames and/or urls to be used in the output. <p>Document ids without a mapping are used unchanged.</p> </dd> 
<dt>boolean <i>newlines</i></dt> 
<dd>If this flag is set the plugin will break the generated html code across lines, with each markup command on a separate line. <p>If this flag is not set (the default), the whole document will be written on a single line, with minimum spacing between all elements.</p> </dd> 
<dt>boolean <i>indented</i></dt> 
<dd>If this flag is set the plugin will indent the markup commands according to the structure of indices. To make this work this also implies that <b>newlines</b> is set. <p>If this flag is not set (the default), the output is formatted as per the value of <b>newlines</b>, and no indenting is done.</p> </dd> 
<dt>string <i>meta</i></dt> 
<dd>This variable is meant to hold a fragment of HTML (default: empty). The fragment it contains will be inserted into the generated output in the &lt;head&gt; section of the document, just after the &lt;title&gt; tag.</dd> 
<dt>string <i>header</i></dt> 
<dd>This variable is meant to hold a fragment of HTML (default: empty). The fragment it contains will be inserted into the generated output just after the &lt;h1&gt; title tag in the body of the document, in the class.header &lt;div&gt;'ision.</dd> 
<dt>string <i>footer</i></dt> 
<dd>This variable is meant to hold a fragment of HTML (default: empty). The fragment it contains will be inserted into the generated output just before the &lt;/body&gt; tag, in the class.footer &lt;div&gt;'ision.</dd> 
<dt>dictionary <i>rid</i></dt> 
<dd>The value of this variable (default: empty) maps references to the identifiers to use as their anchor names. Each reference <b>FOO</b> not found in the dictionary uses <b>REF-</b><b>FOO</b> as anchor, i.e. itself prefixed with the string <b>REF-</b>.</dd> 
<dt>string <i>sepline</i></dt> 
<dd>The value of this variable is the string to use for the separator comments inserted into the output when the outpout is broken across lines and/or indented. The default string consists of 60 dashes.</dd> 
<dt>string <i>class.main</i></dt> 
<dd>This variable contains the class name for the main &lt;div&gt;'ivision of the generated document. The default is <b>doctools</b>.</dd> 
<dt>string <i>class.header</i></dt> 
<dd>This variable contains the class name for the header &lt;div&gt;'ision of the generated document. The default is <b>toc-header</b>. This division contains the document title, the user specified <b>header</b>, if any, and a visible separator line.</dd> 
<dt>string <i>class.title</i></dt> 
<dd>This variable contains the class name for the &lt;h1&gt; tag enclosing the document title. The default is <b>toc-title</b>.</dd> 
<dt>string <i>class.navsep</i></dt> 
<dd>This variable contains the class name for the &lt;hr&gt; separators in the header and footer sections of the generated document. The default is <b>toc-navsep</b>.</dd> 
<dt>string <i>class.contents</i></dt> 
<dd>This variable contains the class name for the XXXXX holding the keywords and their references in the generated document. The default is <b>toc-contents</b>.</dd> 
<dt>string <i>class.ref</i></dt> 
<dd>This variable contains the class name for the table elements which are references to other documents. The default is <b>toc-ref</b>.</dd> 
<dt>string <i>class.div</i></dt> 
<dd>This variable contains the class name for the table elements which are divisions. The default is <b>toc-div</b>.</dd> 
<dt>string <i>class.footer</i></dt> 
<dd>This variable contains the class name for the footer &lt;div&gt;'ision of the generated document. The default is <b>toc-footer</b>. This division contains a browser-visible separator line and the user specified <b>footer</b>, if any.</dd>
</dl>
<p><i>Note</i> that this plugin ignores the standard configuration variable <b>format</b>, and its value.</p> <h2>TOC SERIALIZATION FORMAT</h2>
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
<p>HTML, doctools, export, serialization, table of contents, toc</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
