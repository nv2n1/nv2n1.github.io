---
title: "toc_import_json(3)"
name: "toc_import_json"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_import_json/"
description: "doctools::toc::import::json – JSON import plugin"
---

<p>doctools::toc::import::json – JSON import plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::toc::import::json ?0.2.1?</p><p>package require doctools::toc::structure</p><p>package require json</p><p>import string configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools table of contents import plugin for the parsing of JSON markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling tables of contents, especially <b>doctools::toc::import</b>, the import manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::toc::import</b> and the import manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the doctoc import plugin API version 2.</p>
<dl> 
<dt><b>import</b> <i>string</i> <i>configuration</i></dt> 
<dd>This command takes the <i>string</i> and parses it as JSON markup encoding a table of contents, in the context of the specified <i>configuration</i> (a dictionary). The result of the command is the canonical serialization of that table of contents, in the form specified in section <b>ToC serialization format</b>.</dd>
</dl> <h2>JSON NOTATION OF TABLES OF CONTENTS</h2>
<p>The JSON format used for tables of contents is a direct translation of the <b>ToC serialization format</b>, mapping Tcl dictionaries as JSON objects and Tcl lists as JSON arrays. For example, the Tcl serialization</p> <pre>doctools::toc {
    items {
        {reference {
	    desc {DocTools - Tables of Contents}
	     id introduction.man
	     label doctools::toc::introduction
	}}
	{division {
	     id processing.man
	     items {
	         {reference {
		     desc {doctoc serialization utilities}
		     id structure.man
		     label doctools::toc::structure
		 }}
		 {reference {
		     desc {Parsing text in doctoc format}
		     id parse.man
		     label doctools::toc::parse
		 }}
	     }
             label Processing
        }}
    }
    label {Table of Contents}
    title TOC
}
</pre><p>is equivalent to the JSON string</p><pre>{
    &quot;doctools::toc&quot; : {
        &quot;items&quot; : [{
            &quot;reference&quot; : {
                &quot;desc&quot;  : &quot;DocTools - Tables of Contents&quot;,
                &quot;id&quot;    : &quot;introduction.man&quot;,
                &quot;label&quot; : &quot;doctools::toc::introduction&quot;
            }
        },{
            &quot;division&quot; : {
                &quot;id&quot;    : &quot;processing.man&quot;,
                &quot;items&quot; : [{
                    &quot;reference&quot; : {
                        &quot;desc&quot;  : &quot;doctoc serialization utilities&quot;,
                        &quot;id&quot;    : &quot;structure.man&quot;,
                        &quot;label&quot; : &quot;doctools::toc::structure&quot;
                    }
                },{
                    &quot;reference&quot; : {
                        &quot;desc&quot;  : &quot;Parsing text in doctoc format&quot;,
                        &quot;id&quot;    : &quot;parse.man&quot;,
                        &quot;label&quot; : &quot;doctools::toc::parse&quot;
                    }
                }],
                &quot;label&quot; : &quot;Processing&quot;
            }
        }],
        &quot;label&quot; : &quot;Table of Contents&quot;,
        &quot;title&quot; : &quot;TOC&quot;
    }
}
</pre> <h2>TOC SERIALIZATION FORMAT</h2>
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
<p>JSON, deserialization, doctools, import, table of contents, toc</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
