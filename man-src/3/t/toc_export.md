---
title: "toc_export(3)"
name: "toc_export"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_export/"
description: "doctools::toc::export – Exporting tables of contents"
---

<p>doctools::toc::export – Exporting tables of contents</p> <h2>SYNOPSIS</h2>
<p>package require doctools::toc::export ?0.2.2?</p><p>package require Tcl 8.5 9</p><p>package require struct::map</p><p>package require doctools::toc::structure</p><p>package require snit</p><p>package require pluginmgr</p><p>::doctools::toc::export objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName export serial serial ?format?</p><p>objectName export object object ?format?</p><p>objectName config names</p><p>objectName config get</p><p>objectName config set name ?value?</p><p>objectName config unset pattern...</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class to manage the plugins for the export of tables of contents to other formats, i.e. their conversion to, for example <i>doctoc</i>, <i>HTML</i>, etc.</p>
<p>This is one of the three public pillars the management of tables of contents resides on. The other two pillars are</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Importing tables of contents</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Holding tables of contents</i></dd>
</dl>
<p>For information about the <b>Concepts</b> of tables of contents, and their parts, see the same-named section. For information about the data structure which is the major input to the manager objects provided by this package see the section <b>ToC serialization format</b>.</p>
<p>The plugin system of our class is based on the package <b>pluginmgr</b>, and configured to look for plugins using</p>
<dl> 
<dt>[1]</dt> 
<dd>the environment variable <b>DOCTOOLS_TOC_EXPORT_PLUGINS</b>,</dd> 
<dt>[2]</dt> 
<dd>the environment variable <b>DOCTOOLS_TOC_PLUGINS</b>,</dd> 
<dt>[3]</dt> 
<dd>the environment variable <b>DOCTOOLS_PLUGINS</b>,</dd> 
<dt>[4]</dt> 
<dd>the path &quot;<i>~/.doctools/toc/export/plugin</i>&quot;</dd> 
<dt>[5]</dt> 
<dd>the path &quot;<i>~/.doctools/toc/plugin</i>&quot;</dd> 
<dt>[6]</dt> 
<dd>the path &quot;<i>~/.doctools/plugin</i>&quot;</dd> 
<dt>[7]</dt> 
<dd>the path &quot;<i>~/.doctools/toc/export/plugins</i>&quot;</dd> 
<dt>[8]</dt> 
<dd>the path &quot;<i>~/.doctools/toc/plugins</i>&quot;</dd> 
<dt>[9]</dt> 
<dd>the path &quot;<i>~/.doctools/plugins</i>&quot;</dd> 
<dt>[10]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\TOC\EXPORT\PLUGINS&quot;</dd> 
<dt>[11]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\TOC\PLUGINS&quot;</dd> 
<dt>[12]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\PLUGINS&quot;</dd>
</dl>
<p>The last three are used only when the package is run on a machine using Windows(tm) operating system.</p>
<p>The whole system is delivered with six predefined export plugins, namely</p>
<dl> 
<dt>doctoc</dt> 
<dd>See <i>doctoc export plugin</i> for details.</dd> 
<dt>html</dt> 
<dd>See <i>html export plugin</i> for details.</dd> 
<dt>json</dt> 
<dd>See <i>json export plugin</i> for details.</dd> 
<dt>nroff</dt> 
<dd>See <i>nroff export plugin</i> for details.</dd> 
<dt>text</dt> 
<dd>See <i>text export plugin</i> for details.</dd> 
<dt>wiki</dt> 
<dd>See <i>wiki export plugin</i> for details.</dd>
</dl>
<p>Readers wishing to write their own export plugin for some format, i.e. <i>plugin writer</i>s reading and understanding the section containing the <b>Export plugin API v2 reference</b> is an absolute necessity, as it specifies the interaction between this package and its plugins in detail.</p> <h2>CONCEPTS</h2>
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
<dt><b>::doctools::toc::export</b> <i>objectName</i></dt> 
<dd>This command creates a new export manager object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::doctools::toc::export</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>export serial</b> <i>serial</i> ?<i>format</i>?</dt> 
<dd>This method takes the canonical serialization of a table of contents stored in <i>serial</i> and converts it to the specified <i>format</i>, using the export plugin for the format. An error is thrown if no plugin could be found for the format. The string generated by the conversion process is returned as the result of this method. <p>If no format is specified the method defaults to <b>doctoc</b>.</p> <p>The specification of what a <i>canonical</i> serialization is can be found in the section <b>ToC serialization format</b>.</p> <p>The plugin has to conform to the interface specified in section <b>Export plugin API v2 reference</b>.</p> </dd> 
<dt><i>objectName</i> <b>export object</b> <i>object</i> ?<i>format</i>?</dt> 
<dd>This method is a convenient wrapper around the <b>export serial</b> method described by the previous item. It expects that <i>object</i> is an object command supporting a <b>serialize</b> method returning the canonical serialization of a table of contents. It invokes that method, feeds the result into <b>export serial</b> and returns the resulting string as its own result.</dd> 
<dt><i>objectName</i> <b>config names</b></dt> 
<dd>This method returns a list containing the names of all configuration variables currently known to the object.</dd> 
<dt><i>objectName</i> <b>config get</b></dt> 
<dd>This method returns a dictionary containing the names and values of all configuration variables currently known to the object.</dd> 
<dt><i>objectName</i> <b>config set</b> <i>name</i> ?<i>value</i>?</dt> 
<dd>This method sets the configuration variable <i>name</i> to the specified <i>value</i> and returns the new value of the variable. <p>If no value is specified it simply returns the current value, without changing it.</p> <p>Note that while the user can set the predefined configuration variables <b>user</b> and <b>format</b> doing so will have no effect, these values will be internally overridden when invoking an import plugin.</p> </dd> 
<dt><i>objectName</i> <b>config unset</b> <i>pattern</i>...</dt> 
<dd>This method unsets all configuration variables matching the specified glob <i>pattern</i>s. If no pattern is specified it will unset all currently defined configuration variables.</dd>
</dl> <h2>EXPORT PLUGIN API V2 REFERENCE</h2>
<p>Plugins are what this package uses to manage the support for any output format beyond the <b>ToC serialization format</b>. Here we specify the API the objects created by this package use to interact with their plugins.</p>
<p>A plugin for this package has to follow the rules listed below:</p>
<dl> 
<dt>[1]</dt> 
<dd>A plugin is a package.</dd> 
<dt>[2]</dt> 
<dd>The name of a plugin package has the form doctools::toc::export::<b>FOO</b>, where <b>FOO</b> is the name of the format the plugin will generate output for. This name is also the argument to provide to the various <b>export</b> methods of export manager objects to get a string encoding a table of contents in that format.</dd> 
<dt>[3]</dt> 
<dd>The plugin can expect that the package <b>doctools::toc::export::plugin</b> is present, as indicator that it was invoked from a genuine plugin manager.</dd> 
<dt>[4]</dt> 
<dd>A plugin has to provide one command, with the signature shown below.</dd>
</dl> <dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>Whenever an export manager of <b>doctools::toc</b> has to generate output for a table of contents it will invoke this command.</dd>
</dl> <dl> 
<dt>string <i>serial</i></dt> 
<dd>This argument will contain the <i>canonical</i> serialization of the table of contents for which to generate the output. The specification of what a <i>canonical</i> serialization is can be found in the section <b>ToC serialization format</b>.</dd> 
<dt>dictionary <i>configuration</i></dt> 
<dd>This argument will contain the current configuration to apply to the generation, as a dictionary mapping from variable names to values. <p>The following configuration variables have a predefined meaning all plugins have to obey, although they can ignore this information at their discretion. Any other other configuration variables recognized by a plugin will be described in the manpage for that plugin.</p> </dd>
</dl> <dl> 
<dt>user</dt> 
<dd>This variable is expected to contain the name of the user owning the process invoking the plugin.</dd> 
<dt>format</dt> 
<dd>This variable is expected to contain the name of the format whose plugin is invoked.</dd> 
<dt>file</dt> 
<dd>This variable, if defined by the user of the table object is expected to contain the name of the input file for which the plugin is generating its output for.</dd> 
<dt>map</dt> 
<dd>This variable, if defined by the user of the table object is expected to contain a dictionary mapping from symbolic document ids used in the table entries to actual paths (or urls). A plugin has to be able to handle the possibility that a document id is without entry in this mapping.</dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>A single usage cycle of a plugin consists of the invokations of the command <b>export</b>. This call has to leave the plugin in a state where another usage cycle can be run without problems.</dd>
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
<p>HTML, conversion, doctoc, documentation, export, formatting, generation, json, manpage, markup, nroff, plugin, reference, table, table of contents, tcler's wiki, text, url, wiki</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
