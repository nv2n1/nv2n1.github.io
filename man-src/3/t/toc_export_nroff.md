---
title: "toc_export_nroff(3)"
name: "toc_export_nroff"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_export_nroff/"
description: "doctools::toc::export::nroff – nroff export plugin"
---

<p>doctools::toc::export::nroff – nroff export plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::toc::export::nroff ?0.3?</p><p>package require doctools::text</p><p>package require doctools::nroff::man_macros</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools table of contents export plugin for the generation of nroff markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling tables of contents, especially <b>doctools::toc::export</b>, the export manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::toc::export</b> and the export manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the doctoc export plugin API version 2.</p>
<dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>This command takes the canonical serialization of a table of contents, as specified in section <b>ToC serialization format</b>, and contained in <i>serial</i>, the <i>configuration</i>, a dictionary, and generates nroff markup encoding the table. The created string is then returned as the result of the command.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The nroff export plugin recognizes the following configuration variables and changes its behaviour as they specify.</p>
<dl> 
<dt>string <i>user</i></dt> 
<dd>This standard configuration variable contains the name of the user running the process which invoked the export plugin. The plugin puts this information into the provenance comment at the beginning of the generated document.</dd> 
<dt>string <i>file</i></dt> 
<dd>This standard configuration variable contains the name of the file the table of contents came from. This variable may not be set or contain the empty string. The plugin puts this information, if defined, i.e. set and not the empty string, into the provenance comment at the beginning of the generated document.</dd> 
<dt>boolean <i>inline</i></dt> 
<dd>If this flag is set (default) the plugin will place the definitions of the man macro set directly into the output. <p>If this flag is not set, the plugin will place a reference to the definitions of the man macro set into the output, but not the macro definitions themselves.</p> </dd>
</dl>
<p><i>Note</i> that this plugin ignores the standard configuration variables <b>format</b>, and <b>map</b>, and their values.</p> <h2>TOC SERIALIZATION FORMAT</h2>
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
<p>doctools, export, nroff, serialization, table of contents, toc</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
