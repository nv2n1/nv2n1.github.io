---
title: "toc_structure(3)"
name: "toc_structure"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_structure/"
description: "doctools::toc::structure – Doctoc serialization utilities"
---

<p>doctools::toc::structure – Doctoc serialization utilities</p> <h2>SYNOPSIS</h2>
<p>package require doctools::toc::structure ?0.2?</p><p>package require Tcl 8.5 9</p><p>package require logger</p><p>package require snit</p><p>::doctools::toc::structure verify serial ?canonvar?</p><p>::doctools::toc::structure verify-as-canonical serial</p><p>::doctools::toc::structure canonicalize serial</p><p>::doctools::toc::structure print serial</p><p>::doctools::toc::structure merge seriala serialb</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to work with the serializations of tables of contents as managed by the doctools system v2, and specified in section <b>ToC serialization format</b>.</p>
<p>This is an internal package of doctools, for use by the higher level packages handling tables of contents and their conversion into and out of various other formats, like documents written using <i>doctoc</i> markup.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::toc::structure</b> <b>verify</b> <i>serial</i> ?<i>canonvar</i>?</dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>regular</i> serialization of a table of contents and will throw an error if that is not the case. The result of the command is the empty string. <p>If the argument <i>canonvar</i> is specified it is interpreted as the name of a variable in the calling context. This variable will be written to if and only if <i>serial</i> is a valid regular serialization. Its value will be a boolean, with <b>True</b> indicating that the serialization is not only valid, but also <i>canonical</i>. <b>False</b> will be written for a valid, but non-canonical serialization.</p> <p>For the specification of regular and canonical serializations see the section <b>ToC serialization format</b>.</p> </dd> 
<dt><b>::doctools::toc::structure</b> <b>verify-as-canonical</b> <i>serial</i></dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>canonical</i> serialization of a table of contents and will throw an error if that is not the case. The result of the command is the empty string. <p>For the specification of canonical serializations see the section <b>ToC serialization format</b>.</p> </dd> 
<dt><b>::doctools::toc::structure</b> <b>canonicalize</b> <i>serial</i></dt> 
<dd>This command assumes that the content of <i>serial</i> is a valid <i>regular</i> serialization of a table of contents and will throw an error if that is not the case. <p>It will then convert the input into the <i>canonical</i> serialization of the contained table of contents and return it as its result. If the input is already canonical it will be returned unchanged.</p> <p>For the specification of regular and canonical serializations see the section <b>ToC serialization format</b>.</p> </dd> 
<dt><b>::doctools::toc::structure</b> <b>print</b> <i>serial</i></dt> 
<dd>This command assumes that the argument <i>serial</i> contains a valid regular serialization of a table of contents and returns a string containing that table in a human readable form. <p>The exact format of this form is not specified and cannot be relied on for parsing or other machine-based activities.</p> <p>For the specification of regular serializations see the section <b>ToC serialization format</b>.</p> </dd> 
<dt><b>::doctools::toc::structure</b> <b>merge</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command accepts the regular serializations of two tables of contents and uses them to create their union. The result of the command is the canonical serialization of this unified table of contents. <p>Title and label of the resulting table are taken from the table contained in <i>serialb</i>.</p> <p>The whole table and its divisions are merged recursively in the same manner:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>All reference elements which occur in both divisions (identified by their label) are unified with document id's and descriptions taken from the second table.</dd> 
<dt>[2]</dt> 
<dd>All division elements which occur in both divisions (identified by their label) are unified with the optional document id taken from the second table, if any, or from the first if none is in the second. The elements in the division are merged recursively using the same algorithm as described in this list.</dd> 
<dt>[3]</dt> 
<dd>Type conflicts between elements, i.e. finding two elements with the same label but different types result in a merge error.</dd> 
<dt>[4]</dt> 
<dd>All elements found in the second division but not in the first are added to the end of the list of elements in the merge result.</dd>
</dl> <p>For the specification of regular and canonical serializations see the section <b>ToC serialization format</b>.</p> <h2>TOC SERIALIZATION FORMAT</h2>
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
<p>deserialization, doctoc, doctools, serialization</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
