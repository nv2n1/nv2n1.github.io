---
title: "toc_container(3)"
name: "toc_container"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_container/"
description: "doctools::toc – Holding tables of contents"
---

<p>doctools::toc – Holding tables of contents</p> <h2>SYNOPSIS</h2>
<p>package require doctools::toc ?2?</p><p>package require Tcl 8.5 9</p><p>package require doctools::toc::structure</p><p>package require struct::tree</p><p>package require snit</p><p>::doctools::toc objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName + reference id label docid desc</p><p>objectName + division id label ?docid?</p><p>objectName remove id</p><p>objectName up id</p><p>objectName next id</p><p>objectName prev id</p><p>objectName child id label ?...?</p><p>objectName element ?...?</p><p>objectName children id</p><p>objectName type id</p><p>objectName full-label id</p><p>objectName elabel id ?newlabel?</p><p>objectName description id ?newdesc?</p><p>objectName document id ?newdocid?</p><p>objectName title</p><p>objectName title text</p><p>objectName label</p><p>objectName label text</p><p>objectName importer</p><p>objectName importer object</p><p>objectName exporter</p><p>objectName exporter object</p><p>objectName deserialize = data ?format?</p><p>objectName deserialize += data ?format?</p><p>objectName serialize ?format?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class to contain and programmatically manipulate tables of contents.</p>
<p>This is one of the three public pillars the management of tables of contents resides on. The other two pillars are</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Exporting tables of contents</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Importing tables of contents</i></dd>
</dl>
<p>For information about the <b>Concepts</b> of tables of contents, and their parts, see the same-named section. For information about the data structure which is used to encode tables of contents as values see the section <b>ToC serialization format</b>. This is the only format directly known to this class. Conversions from and to any other format are handled by export and import manager objects. These may be attached to a container, but do not have to be, it is merely a convenience.</p> <h2>CONCEPTS</h2>
<dl> 
<dt>[1]</dt> 
<dd>A <i>table of contents</i> consists of a (possibly empty) list of <i>elements</i>.</dd> 
<dt>[2]</dt> 
<dd>Each element in the list is identified by its label.</dd> 
<dt>[3]</dt> 
<dd>Each element is either a <i>reference</i>, or a <i>division</i>.</dd> 
<dt>[4]</dt> 
<dd>Each reference has an associated document, identified by a symbolic id, and a textual description.</dd> 
<dt>[5]</dt> 
<dd>Each division may have an associated document, identified by a symbolic id.</dd> 
<dt>[6]</dt> 
<dd>Each division consists consists of a (possibly empty) list of <i>elements</i>, with each element following the rules as specified in item 2 and above.</dd>
</dl>
<p>A few notes</p>
<dl> 
<dt>[1]</dt> 
<dd>The above rules span up a tree of elements, with references as the leaf nodes, and divisions as the inner nodes, and each element representing an entry in the whole table of contents.</dd> 
<dt>[2]</dt> 
<dd>The identifying labels of any element E are unique within their division (or toc), and the full label of any element E is the list of labels for all nodes on the unique path from the root of the tree to E, including E.</dd>
</dl> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::doctools::toc</b> <i>objectName</i></dt> 
<dd>This command creates a new container object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::doctools::toc</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>+ reference</b> <i>id</i> <i>label</i> <i>docid</i> <i>desc</i></dt> 
<dd>This method adds a new reference element to the table of contents, under the element specified via its handle <i>id</i>. This parent element has to be a division element, or the root. An error is thrown otherwise. The new element will be externally identified by its <i>label</i>, which has to be be unique within the parent element. An error is thrown otherwise. <p>As a reference element it will refer to a document identified by the symbolic <i>docid</i>. This reference must not be the empty string, an error is thrown otherwise. Beyond the label the element also has a longer descriptive string, supplied via <i>desc</i>.</p> <p>The result of the method is the handle (id) of the new element.</p> </dd> 
<dt><i>objectName</i> <b>+ division</b> <i>id</i> <i>label</i> ?<i>docid</i>?</dt> 
<dd>This method adds a new division element to the table of contents, under the element specified via its handle <i>id</i>. This parent element has to be a division element, or the root. An error is thrown otherwise. The new element will be externally identified by its <i>label</i>, which has to be be unique within the parent element. An error is thrown otherwise. <p>As a division element it is can refer to a document, identified by the symbolic <i>docid</i>, but may choose not to.</p> <p>The result of the method is the handle (id) of the new element.</p> </dd> 
<dt><i>objectName</i> <b>remove</b> <i>id</i></dt> 
<dd>This method removes the element identified by the handle <i>id</i> from the table of contents. If the element is a division all of its children, if any, are removed as well. The root element/division of the table of contents cannot be removed however, only its children. <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>up</b> <i>id</i></dt> 
<dd>This method returns the handle of the parent for the element identified by its handle <i>id</i>, or the empty string if <i>id</i> referred to the root element.</dd> 
<dt><i>objectName</i> <b>next</b> <i>id</i></dt> 
<dd>This method returns the handle of the right sibling for the element identified by its handle <i>id</i>, or the handle of the parent if the element has no right sibling, or the empty string if <i>id</i> referred to the root element.</dd> 
<dt><i>objectName</i> <b>prev</b> <i>id</i></dt> 
<dd>This method returns the handle of the left sibling for the element identified by its handle <i>id</i>, or the handle of the parent if the element has no left sibling, or the empty string if <i>id</i> referred to the root element.</dd> 
<dt><i>objectName</i> <b>child</b> <i>id</i> <i>label</i> ?<i>...</i>?</dt> 
<dd>This method returns the handle of a child of the element identified by its handle <i>id</i>. The child itself is identified by a series of labels.</dd> 
<dt><i>objectName</i> <b>element</b> ?<i>...</i>?</dt> 
<dd>This method returns the handle of the element identified by a series of labels, starting from the root of the table of contents. The series of labels is allowed to be empty, in which case the handle of the root element is returned.</dd> 
<dt><i>objectName</i> <b>children</b> <i>id</i></dt> 
<dd>This method returns a list containing the handles of all children of the element identified by the handle <i>id</i>, from first to last, in that order.</dd> 
<dt><i>objectName</i> <b>type</b> <i>id</i></dt> 
<dd>This method returns the type of the element, either <b>reference</b>, or <b>division</b>.</dd> 
<dt><i>objectName</i> <b>full-label</b> <i>id</i></dt> 
<dd>This method is the complement of the method <b>element</b>, converting the handle <i>id</i> of an element into a list of labels full identifying the element within the whole table of contents.</dd> 
<dt><i>objectName</i> <b>elabel</b> <i>id</i> ?<i>newlabel</i>?</dt> 
<dd>This method queries and/or changes the label of the element identified by the handle <i>id</i>. If the argument <i>newlabel</i> is present then the label is changed to that value. Regardless of this, the result of the method is the current value of the label. <p>If the label is changed the new label has to be unique within the containing division, or an error is thrown.</p> <p>Further, of the <i>id</i> refers to the root element of the table of contents, then using this method is equivalent to using the method <i>label</i>, i.e. it is accessing the global label for the whole table.</p> </dd> 
<dt><i>objectName</i> <b>description</b> <i>id</i> ?<i>newdesc</i>?</dt> 
<dd>This method queries and/or changes the description of the element identified by the handle <i>id</i>. If the argument <i>newdesc</i> is present then the description is changed to that value. Regardless of this, the result of the method is the current value of the description. <p>The element this method operates on has to be a reference element, or an error will be thrown.</p> </dd> 
<dt><i>objectName</i> <b>document</b> <i>id</i> ?<i>newdocid</i>?</dt> 
<dd>This method queries and/or changes the document reference of the element identified by the handle <i>id</i>. If the argument <i>newdocid</i> is present then the description is changed to that value. Regardless of this, the result of the method is the current value of the document reference. <p>Setting the reference to the empty string means unsetting it, and is allowed only for division elements. Conversely, if the result is the empty string then the element has no document reference, and this can happen only for division elements.</p> </dd> 
<dt><i>objectName</i> <b>title</b></dt> 
<dd>Returns the currently defined title of the table of contents.</dd> 
<dt><i>objectName</i> <b>title</b> <i>text</i></dt> 
<dd>Sets the title of the table of contents to <i>text</i>, and returns it as the result of the command.</dd> 
<dt><i>objectName</i> <b>label</b></dt> 
<dd>Returns the currently defined label of the table of contents.</dd> 
<dt><i>objectName</i> <b>label</b> <i>text</i></dt> 
<dd>Sets the label of the table of contents to <i>text</i>, and returns it as the result of the command.</dd> 
<dt><i>objectName</i> <b>importer</b></dt> 
<dd>Returns the import manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>importer</b> <i>object</i></dt> 
<dd>Attaches the <i>object</i> as import manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>import text</b> which takes a text and a format name, and returns the canonical serialization of the table of contents contained in the text, assuming the given format.</p> </dd> 
<dt><i>objectName</i> <b>exporter</b></dt> 
<dd>Returns the export manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>exporter</b> <i>object</i></dt> 
<dd>Attaches the <i>object</i> as export manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>export object</b> which takes the container and a format name, and returns a text encoding table of contents stored in the container, in the given format. It is further expected that the <i>object</i> will use the container's method <b>serialize</b> to obtain the serialization of the table of contents from which to generate the text.</p> </dd> 
<dt><i>objectName</i> <b>deserialize =</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This method replaces the contents of the table object with the table contained in the <i>data</i>. If no <i>format</i> was specified it is assumed to be the regular serialization of a table of contents. <p>Otherwise the object will use the attached import manager to convert the data from the specified format to a serialization it can handle. In that case an error will be thrown if the container has no import manager attached to it.</p> <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>deserialize +=</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This method behaves like <b>deserialize =</b> in its essentials, except that it merges the table of contents in the <i>data</i> to its contents instead of replacing it. The method will throw an error if merging is not possible, i.e. would produce an invalid table. The existing content is left unchanged in that case. <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>serialize</b> ?<i>format</i>?</dt> 
<dd>This method returns the table of contents contained in the object. If no <i>format</i> is not specified the returned result is the canonical serialization of its contents. <p>Otherwise the object will use the attached export manager to convert the data to the specified format. In that case an error will be thrown if the container has no export manager attached to it.</p> </dd>
</dl> <h2>TOC SERIALIZATION FORMAT</h2>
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
<p>HTML, TMML, conversion, doctoc markup, documentation, formatting, generation, json, latex, markup, nroff, parsing, plugin, reference, table, table of contents, tcler's wiki, text, wiki</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
