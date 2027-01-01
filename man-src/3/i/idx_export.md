---
title: "idx_export(3)"
name: "idx_export"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idx_export/"
description: "doctools::idx::export – Exporting keyword indices"
---

<p>doctools::idx::export – Exporting keyword indices</p> <h2>SYNOPSIS</h2>
<p>package require doctools::idx::export ?0.2.2?</p><p>package require Tcl 8.5 9</p><p>package require struct::map</p><p>package require doctools::idx::structure</p><p>package require snit</p><p>package require pluginmgr</p><p>::doctools::idx::export objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName export serial serial ?format?</p><p>objectName export object object ?format?</p><p>objectName config names</p><p>objectName config get</p><p>objectName config set name ?value?</p><p>objectName config unset pattern...</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class to manage the plugins for the export of keyword indices to other formats, i.e. their conversion to, for example <i>docidx</i>, <i>HTML</i>, etc.</p>
<p>This is one of the three public pillars the management of keyword indices resides on. The other two pillars are</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Importing keyword indices</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Holding keyword indices</i></dd>
</dl>
<p>For information about the <b>Concepts</b> of keyword indices, and their parts, see the same-named section. For information about the data structure which is the major input to the manager objects provided by this package see the section <b>Keyword index serialization format</b>.</p>
<p>The plugin system of our class is based on the package <b>pluginmgr</b>, and configured to look for plugins using</p>
<dl> 
<dt>[1]</dt> 
<dd>the environment variable <b>DOCTOOLS_IDX_EXPORT_PLUGINS</b>,</dd> 
<dt>[2]</dt> 
<dd>the environment variable <b>DOCTOOLS_IDX_PLUGINS</b>,</dd> 
<dt>[3]</dt> 
<dd>the environment variable <b>DOCTOOLS_PLUGINS</b>,</dd> 
<dt>[4]</dt> 
<dd>the path &quot;<i>~/.doctools/idx/export/plugin</i>&quot;</dd> 
<dt>[5]</dt> 
<dd>the path &quot;<i>~/.doctools/idx/plugin</i>&quot;</dd> 
<dt>[6]</dt> 
<dd>the path &quot;<i>~/.doctools/plugin</i>&quot;</dd> 
<dt>[7]</dt> 
<dd>the path &quot;<i>~/.doctools/idx/export/plugins</i>&quot;</dd> 
<dt>[8]</dt> 
<dd>the path &quot;<i>~/.doctools/idx/plugins</i>&quot;</dd> 
<dt>[9]</dt> 
<dd>the path &quot;<i>~/.doctools/plugins</i>&quot;</dd> 
<dt>[10]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\IDX\EXPORT\PLUGINS&quot;</dd> 
<dt>[11]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\IDX\PLUGINS&quot;</dd> 
<dt>[12]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\DOCTOOLS\PLUGINS&quot;</dd>
</dl>
<p>The last three are used only when the package is run on a machine using Windows(tm) operating system.</p>
<p>The whole system is delivered with six predefined export plugins, namely</p>
<dl> 
<dt>docidx</dt> 
<dd>See <i>docidx export plugin</i> for details.</dd> 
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
<dt><b>::doctools::idx::export</b> <i>objectName</i></dt> 
<dd>This command creates a new export manager object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::doctools::idx::export</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>export serial</b> <i>serial</i> ?<i>format</i>?</dt> 
<dd>This method takes the canonical serialization of a keyword index stored in <i>serial</i> and converts it to the specified <i>format</i>, using the export plugin for the format. An error is thrown if no plugin could be found for the format. The string generated by the conversion process is returned as the result of this method. <p>If no format is specified the method defaults to <b>docidx</b>.</p> <p>The specification of what a <i>canonical</i> serialization is can be found in the section <b>Keyword index serialization format</b>.</p> <p>The plugin has to conform to the interface specified in section <b>Export plugin API v2 reference</b>.</p> </dd> 
<dt><i>objectName</i> <b>export object</b> <i>object</i> ?<i>format</i>?</dt> 
<dd>This method is a convenient wrapper around the <b>export serial</b> method described by the previous item. It expects that <i>object</i> is an object command supporting a <b>serialize</b> method returning the canonical serialization of a keyword index. It invokes that method, feeds the result into <b>export serial</b> and returns the resulting string as its own result.</dd> 
<dt><i>objectName</i> <b>config names</b></dt> 
<dd>This method returns a list containing the names of all configuration variables currently known to the object.</dd> 
<dt><i>objectName</i> <b>config get</b></dt> 
<dd>This method returns a dictionary containing the names and values of all configuration variables currently known to the object.</dd> 
<dt><i>objectName</i> <b>config set</b> <i>name</i> ?<i>value</i>?</dt> 
<dd>This method sets the configuration variable <i>name</i> to the specified <i>value</i> and returns the new value of the variable. <p>If no value is specified it simply returns the current value, without changing it.</p> <p>Note that while the user can set the predefined configuration variables <b>user</b> and <b>format</b> doing so will have no effect, these values will be internally overridden when invoking an import plugin.</p> </dd> 
<dt><i>objectName</i> <b>config unset</b> <i>pattern</i>...</dt> 
<dd>This method unsets all configuration variables matching the specified glob <i>pattern</i>s. If no pattern is specified it will unset all currently defined configuration variables.</dd>
</dl> <h2>EXPORT PLUGIN API V2 REFERENCE</h2>
<p>Plugins are what this package uses to manage the support for any output format beyond the <b>Keyword index serialization format</b>. Here we specify the API the objects created by this package use to interact with their plugins.</p>
<p>A plugin for this package has to follow the rules listed below:</p>
<dl> 
<dt>[1]</dt> 
<dd>A plugin is a package.</dd> 
<dt>[2]</dt> 
<dd>The name of a plugin package has the form doctools::idx::export::<b>FOO</b>, where <b>FOO</b> is the name of the format the plugin will generate output for. This name is also the argument to provide to the various <b>export</b> methods of export manager objects to get a string encoding a keyword index in that format.</dd> 
<dt>[3]</dt> 
<dd>The plugin can expect that the package <b>doctools::idx::export::plugin</b> is present, as indicator that it was invoked from a genuine plugin manager.</dd> 
<dt>[4]</dt> 
<dd>A plugin has to provide one command, with the signature shown below.</dd>
</dl> <dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>Whenever an export manager of <b>doctools::idx</b> has to generate output for an index it will invoke this command.</dd>
</dl> <dl> 
<dt>string <i>serial</i></dt> 
<dd>This argument will contain the <i>canonical</i> serialization of the index for which to generate the output. The specification of what a <i>canonical</i> serialization is can be found in the section <b>Keyword index serialization format</b>.</dd> 
<dt>dictionary <i>configuration</i></dt> 
<dd>This argument will contain the current configuration to apply to the generation, as a dictionary mapping from variable names to values. <p>The following configuration variables have a predefined meaning all plugins have to obey, although they can ignore this information at their discretion. Any other other configuration variables recognized by a plugin will be described in the manpage for that plugin.</p> </dd>
</dl> <dl> 
<dt>user</dt> 
<dd>This variable is expected to contain the name of the user owning the process invoking the plugin.</dd> 
<dt>format</dt> 
<dd>This variable is expected to contain the name of the format whose plugin is invoked.</dd> 
<dt>file</dt> 
<dd>This variable, if defined by the user of the index object is expected to contain the name of the input file for which the plugin is generating its output for.</dd> 
<dt>map</dt> 
<dd>This variable, if defined by the user of the index object is expected to contain a dictionary mapping from symbolic file names used in the references of type <b>manpage</b> to actual paths (or urls). A plugin has to be able to handle the possibility that a symbolic name is without entry in this mapping.</dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>A single usage cycle of a plugin consists of the invokations of the command <b>export</b>. This call has to leave the plugin in a state where another usage cycle can be run without problems.</dd>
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
<p>HTML, conversion, docidx, documentation, export, formatting, generation, index, json, keyword index, manpage, markup, nroff, plugin, reference, tcler's wiki, text, url, wiki</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
