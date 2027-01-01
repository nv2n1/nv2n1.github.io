---
title: "idx_container(3)"
name: "idx_container"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idx_container/"
description: "doctools::idx – Holding keyword indices"
---

<p>doctools::idx – Holding keyword indices</p> <h2>SYNOPSIS</h2>
<p>package require doctools::idx ?2.1?</p><p>package require Tcl 8.5 9</p><p>package require doctools::idx::structure</p><p>package require snit</p><p>::doctools::idx objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName key add name</p><p>objectName key remove name</p><p>objectName key references name</p><p>objectName keys</p><p>objectName reference add type key name label</p><p>objectName reference remove name</p><p>objectName reference label name</p><p>objectName reference keys name</p><p>objectName reference type name</p><p>objectName references</p><p>objectName title</p><p>objectName title text</p><p>objectName label</p><p>objectName label text</p><p>objectName importer</p><p>objectName importer object</p><p>objectName exporter</p><p>objectName exporter object</p><p>objectName deserialize = data ?format?</p><p>objectName deserialize += data ?format?</p><p>objectName serialize ?format?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class to contain and programmatically manipulate keyword indices</p>
<p>This is one of the three public pillars the management of keyword indices resides on. The other two pillars are</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Exporting keyword indices</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Importing keyword indices</i></dd>
</dl>
<p>For information about the <b>Concepts</b> of keyword indices, and their parts, see the same-named section. For information about the data structure which is used to encode keyword indices as values see the section <b>Keyword index serialization format</b>. This is the only format directly known to this class. Conversions from and to any other format are handled by export and import manager objects. These may be attached to a container, but do not have to be, it is merely a convenience.</p> <h2>CONCEPTS</h2>
<dl> 
<dt>[1]</dt> 
<dd>A <i>keyword index</i> consists of a (possibly empty) set of <i>keywords</i>.</dd> 
<dt>[2]</dt> 
<dd>Each keyword in the set is identified by its name.</dd> 
<dt>[3]</dt> 
<dd>Each keyword has a (possibly empty) set of <i>references</i>.</dd> 
<dt>[4]</dt> 
<dd>A reference can be associated with more than one keyword.</dd> 
<dt>[5]</dt> 
<dd>A reference not associated with at least one keyword is not possible however.</dd> 
<dt>[6]</dt> 
<dd>Each reference is identified by its target, specified as either an url or symbolic filename, depending on the type of reference (<b>url</b>, or <b>manpage</b>).</dd> 
<dt>[7]</dt> 
<dd>The type of a reference (url, or manpage) depends only on the reference itself, and not the keywords it is associated with.</dd> 
<dt>[8]</dt> 
<dd>In addition to a type each reference has a descriptive label as well. This label depends only on the reference itself, and not the keywords it is associated with.</dd>
</dl>
<p>A few notes</p>
<dl> 
<dt>[1]</dt> 
<dd>Manpage references are intended to be used for references to the documents the index is made for. Their target is a symbolic file name identifying the document, and export plugins may replace symbolic with actual file names, if specified.</dd> 
<dt>[2]</dt> 
<dd>Url references are intended on the othre hand are inteded to be used for links to anything else, like websites. Their target is an url.</dd> 
<dt>[3]</dt> 
<dd>While url and manpage references share a namespace for their identifiers, this should be no problem, given that manpage identifiers are symbolic filenames and as such they should never look like urls, the identifiers for url references.</dd>
</dl> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::doctools::idx</b> <i>objectName</i></dt> 
<dd>This command creates a new container object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::doctools::idx</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>key add</b> <i>name</i></dt> 
<dd>This method adds the keyword <i>name</i> to the index. If the keyword is already known nothing is done. The result of the method is the empty string.</dd> 
<dt><i>objectName</i> <b>key remove</b> <i>name</i></dt> 
<dd>This method removes the keyword <i>name</i> from the index. If the keyword is already gone nothing is done. Any references for whom this keyword was the last association are removed as well. The result of the method is the empty string.</dd> 
<dt><i>objectName</i> <b>key references</b> <i>name</i></dt> 
<dd>This method returns a list containing the names of all references associated with the keyword <i>name</i>. An error is thrown in the keyword is not known to the index. The order of the references in the list is undefined.</dd> 
<dt><i>objectName</i> <b>keys</b></dt> 
<dd>This method returns a list containing the names of all keywords known to the index. The order of the keywords in the list is undefined.</dd> 
<dt><i>objectName</i> <b>reference add</b> <i>type</i> <i>key</i> <i>name</i> <i>label</i></dt> 
<dd>This method adds the reference <i>name</i> to the index and associates it with the keyword <i>key</i>. The other two arguments hold the <i>type</i> and <i>label</i> of the reference, respectively. The type has to match the stored information, should the reference exist already, i.e. this information is immutable after the reference is known. The only way to change it is delete and recreate the reference. The label on the other hand is automatically updated to the value of the argument, overwriting any previously stored information. Should the reference exists already it is simply associated with the <i>key</i>. If that is true already as well nothing is done, but the <i>label</i> updated to the new value. The result of the method is the empty string. <p>The <i>type</i> argument has be to one of <b>manpage</b> or <b>url</b>.</p> </dd> 
<dt><i>objectName</i> <b>reference remove</b> <i>name</i></dt> 
<dd>The reference <i>name</i> is removed from the index. All associations with keywords are released and the relevant reference labels removed. The result of the method is the empty string.</dd> 
<dt><i>objectName</i> <b>reference label</b> <i>name</i></dt> 
<dd>This method returns the label associated with the reference <i>name</i>. An error is thrown if the reference is not known.</dd> 
<dt><i>objectName</i> <b>reference keys</b> <i>name</i></dt> 
<dd>This method returns a list containing the names of all keywords associated with the reference <i>name</i>. An error is thrown in the reference is not known to the index. The order of the keywords in the list is undefined.</dd> 
<dt><i>objectName</i> <b>reference type</b> <i>name</i></dt> 
<dd>This method returns the type of the reference <i>name</i>. An error is thrown in the reference is not known to the index.</dd> 
<dt><i>objectName</i> <b>references</b></dt> 
<dd>This method returns a list containing the names of all references known to the index. The order of the references in the list is undefined.</dd> 
<dt><i>objectName</i> <b>title</b></dt> 
<dd>Returns the currently defined title of the keyword index.</dd> 
<dt><i>objectName</i> <b>title</b> <i>text</i></dt> 
<dd>Sets the title of the keyword index to <i>text</i>, and returns it as the result of the command.</dd> 
<dt><i>objectName</i> <b>label</b></dt> 
<dd>Returns the currently defined label of the keyword index.</dd> 
<dt><i>objectName</i> <b>label</b> <i>text</i></dt> 
<dd>Sets the label of the keyword index to <i>text</i>, and returns it as the result of the command.</dd> 
<dt><i>objectName</i> <b>importer</b></dt> 
<dd>Returns the import manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>importer</b> <i>object</i></dt> 
<dd>Attaches the <i>object</i> as import manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>import text</b> which takes a text and a format name, and returns the canonical serialization of the keyword index contained in the text, assuming the given format.</p> </dd> 
<dt><i>objectName</i> <b>exporter</b></dt> 
<dd>Returns the export manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>exporter</b> <i>object</i></dt> 
<dd>Attaches the <i>object</i> as export manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>export object</b> which takes the container and a format name, and returns a text encoding keyword index stored in the container, in the given format. It is further expected that the <i>object</i> will use the container's method <b>serialize</b> to obtain the serialization of the keyword index from which to generate the text.</p> </dd> 
<dt><i>objectName</i> <b>deserialize =</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This method replaces the contents of the index object with the index contained in the <i>data</i>. If no <i>format</i> was specified it is assumed to be the regular serialization of a keyword index. <p>Otherwise the object will use the attached import manager to convert the data from the specified format to a serialization it can handle. In that case an error will be thrown if the container has no import manager attached to it.</p> <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>deserialize +=</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This method behaves like <b>deserialize =</b> in its essentials, except that it merges the keyword index in the <i>data</i> to its contents instead of replacing it. The method will throw an error if merging is not possible, i.e. would produce an invalid index. The existing content is left unchanged in that case. <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>serialize</b> ?<i>format</i>?</dt> 
<dd>This method returns the keyword index contained in the object. If no <i>format</i> is not specified the returned result is the canonical serialization of its contents. <p>Otherwise the object will use the attached export manager to convert the data to the specified format. In that case an error will be thrown if the container has no export manager attached to it.</p> </dd>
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
<p>HTML, TMML, conversion, docidx markup, documentation, formatting, generation, index, json, keyword index, latex, manpage, markup, nroff, parsing, plugin, reference, tcler's wiki, text, url, wiki</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
