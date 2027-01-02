---
title: "SVN::Dump::Record(3)"
name: "svn-dump-record"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-dump-record/"
description: "SVN::Dump::Record – A SVN dump record"
---

<p>SVN::Dump::Record – A SVN dump record</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    # SVN::Dump::Record objects are returned by the next_record()
    # method of SVN::Dump</code></pre><h2>DESCRIPTION</h2>
<p>An SVN::Dump::Record object represents a Subversion dump record.</p> <h2>METHODS</h2>
<p>SVN::Dump provides the following gourps of methods:</p> <h3>Record methods</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a new empty SVN::Dump::Record object.</dd> 
<dt><b>type()</b></dt> 
<dd>Return the record type, as guessed from its headers. <p>The method dies if the record type cannot be determined.</p> </dd> 
<dt>set_header( $h, $v )</dt> 
<dd>Set the header $h to the value $v.</dd> 
<dt>get_header( $h )</dt> 
<dd>Get the value of header $h.</dd> 
<dt>set_property( $p, $v )</dt> 
<dd>Set the property $p to the value $v.</dd> 
<dt>get_property( $p )</dt> 
<dd>Get the value of property $p.</dd> 
<dt>delete_property( @k )</dt> 
<dd>Delete the properties named in @p. Properties that do not exist in the record will be silently ignored.</dd> 
<dt>set_text( $t )</dt> 
<dd>Set the value of the text block.</dd> 
<dt><b>get_text()</b></dt> 
<dd>Get the value of the text block.</dd>
</dl> <h3>Inner blocks manipulation</h3>
<p>A SVN::Dump::Record is composed of several inner blocks of various kinds: SVN::Dump::Headers, SVN::Dump::Property and SVN::Dump::Text.</p>
<p>The following methods provide access to these blocks:</p>
<dl> 
<dt>set_headers_block( $headers )</dt> 
 
<dt><b>get_headers_block()</b></dt> 
<dd>Get or set the SVN::Dump::Headers object that represents the record headers.</dd> 
<dt>set_property_block( $property )</dt> 
 
<dt><b>get_property_block()</b></dt> 
<dd>Get or set the SVN::Dump::Property object that represents the record property block.</dd> 
<dt>delete_property( @keys )</dt> 
<dd>Delete the given properties. Behaves like the builtin &quot;delete()&quot;.</dd> 
<dt>set_text_block( $text )</dt> 
 
<dt><b>get_text_block()</b></dt> 
<dd>Get or set the SVN::Dump::Text object that represents the record text block.</dd> 
<dt>set_included_record( $record )</dt> 
 
<dt><b>get_included_record()</b></dt> 
<dd>Some special record are actually output recursiveley by <b>svnadmin dump</b>. The &quot;record in the record&quot; is stored within the parent record, so they are parsed as a single record with an included record. <p>&quot;get_record()&quot; / &quot;set_record()&quot; give access to the included record.</p> <p>According to the Subversion sources (<i>subversion/libsvn_repos/dump.c</i>), this is a &quot;delete original, then add-with-history&quot; node. The dump looks like this:</p>  <pre>    Node-path: tags/mytag/myfile
    Node-kind: file
    Node-action: delete
    
    Node-path: tags/mytag/myfile
    Node-kind: file
    Node-action: add
    Node-copyfrom-rev: 23
    Node-copyfrom-path: trunk/myfile
    </pre> <p>Note that there is a single blank line after the first header block, and four after the included one.</p> </dd> 
<dt><b>update_headers()</b></dt> 
<dd>Update the various &quot;...-length&quot; headers. Used internally. <p><b>You must call this method if you update the inner property or text</b> <b>blocks directly, or the results of </b><b>&quot;as_string()&quot;</b><b> will be inconsistent.</b></p> </dd>
</dl> <h3>Information methods</h3>
<dl> 
<dt><b>has_prop()</b></dt> 
<dd>Return a boolean value indicating if the record has a property block.</dd> 
<dt><b>has_text()</b></dt> 
<dd>Return a boolean value indicating if the record has a text block.</dd> 
<dt><b>has_prop_only()</b></dt> 
<dd>Return a boolean value indicating if the record has only a property block (and no text block).</dd> 
<dt><b>has_prop_or_text()</b></dt> 
<dd>Return a boolean value indicating if the record has a property block or a text block.</dd> 
<dt><b>property_length()</b></dt> 
<dd>Return the length of the property block.</dd> 
<dt><b>text_length()</b></dt> 
<dd>Return the length of the text block.</dd>
</dl> <h3>Output method</h3>
<dl> 
<dt><b>as_string()</b></dt> 
<dd>Return a string representation of the record that will be understood by other Subversion tools, such as &quot;svnadmin&quot;. <p><b>Warning:</b> dumping a record currently returns the information that was read from the original dump. This means that if you modified the property or text block of a record, the headers will be inconsistent.</p> </dd>
</dl> <h2>ENCAPSULATION</h2>
<p>When using SVN::Dump to manipulate a SVN dump, one should not access the SVN::Dump::Headers, SVN::Dump::Property and SVN::Dump::Text components of a SVN::Dump::Record object directly, but use the appropriate &quot;set_...()&quot; and &quot;get_...()&quot; methods of the record object.</p>
<p>These methods compute the appropriate modifications of the header values, so that the &quot;as_string()&quot; method outputs the correct information after any modification of the record.</p> <h2>SEE ALSO</h2>
<p>SVN::Dump, SVN::Dump::Reader, SVN::Dump::Headers, SVN::Dump::Property, SVN::Dump::Text.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2013 Philippe Bruhat (BooK), All Rights Reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
