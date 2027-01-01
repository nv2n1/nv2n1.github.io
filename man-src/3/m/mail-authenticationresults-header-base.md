---
title: "Mail::AuthenticationResults::Header::Base(3)"
name: "mail-authenticationresults-header-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-header-base/"
description: "Mail::AuthenticationResults::Header::Base – Base class for modelling parts of the Authentication Results Header"
---

<p>Mail::AuthenticationResults::Header::Base – Base class for modelling parts of the Authentication Results Header</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Set of classes representing the various parts and sub parts of Authentication Results Headers.</p>
<ul> <li>Mail::AuthenticationResults::Header represents a complete Authentication Results Header set</li> <li>Mail::AuthenticationResults::Header::AuthServID represents the AuthServID part of the set</li> <li>Mail::AuthenticationResults::Header::Comment represents a comment</li> <li>Mail::AuthenticationResults::Header::Entry represents a main entry</li> <li>Mail::AuthenticationResults::Header::Group represents a group of parts, typically as a search result</li> <li>Mail::AuthenticationResults::Header::SubEntry represents a sub entry part</li> <li>Mail::AuthenticationResults::Header::Version represents a version part</li>
</ul>

<pre>    Header
        AuthServID
            Version
            Comment
            SubEntry
        Entry
            Comment
        Entry
            Comment
            SubEntry
                Comment
        Entry
            SubEntry
            SubEntry
    Group
        Entry
            Comment
        SubEntry
            Comment
        Entry
            SubEntry
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Return a new instance of this class</p> <h3>set_key( $key )</h3>
<p>Set the key for this instance.</p>
<p>Croaks if $key is invalid.</p> <h3><b>key()</b></h3>
<p>Return the current key for this instance.</p>
<p>Croaks if this instance type can not have a key.</p> <h3>safe_set_value( $value )</h3>
<p>Set the value for this instance.</p>
<p>Munges the value to remove invalid characters before setting.</p>
<p>This method also removes some value characters when their inclusion would be likely to break simple parsers.</p> <h3>set_value( $value )</h3>
<p>Set the value for this instance.</p>
<p>Croaks if the value contains invalid characters.</p> <h3><b>value()</b></h3>
<p>Returns the current value for this instance.</p> <h3>stringify( $value )</h3>
<p>Returns $value with stringify rules applied.</p> <h3><b>children()</b></h3>
<p>Returns a listref of this instances children.</p>
<p>Croaks if this instance type can not have children.</p> <h3><b>orphan()</b></h3>
<p>Removes the parent for this instance.</p>
<p>Croaks if this instance does not have a parent.</p> <h3>copy_children_from( $object )</h3>
<p>Copy (clone) all of the children from the given object into this object.</p> <h3>add_parent( $parent )</h3>
<p>Sets the parent for this instance to the supplied object.</p>
<p>Croaks if the relationship between $parent and $self is not valid.</p> <h3><b>parent()</b></h3>
<p>Returns the parent object for this instance.</p> <h3>remove_child( $child )</h3>
<p>Removes $child as a child of this instance.</p>
<p>Croaks if the relationship between $child and $self is not valid.</p> <h3>add_child( $child )</h3>
<p>Adds $child as a child of this instance.</p>
<p>Croaks if the relationship between $child and $self is not valid.</p> <h3>add_entry ($key, $value)</h3>
<p>Creates a new entry with the given key and value, and then adds that as a child.</p>
<p>Returns the child added.</p> <h3>add_sub_entry ($self, $key, $value)</h3>
<p>Creates a new sub entry with the given key and value, and then adds that as a child.</p>
<p>Returns the child added.</p> <h3>add_comment ($key, $value)</h3>
<p>Creates a new comment with the given key and value, and then adds that as a child.</p>
<p>Returns the child added.</p> <h3><b>ancestor()</b></h3>
<p>Returns the top Header object and depth of this child</p> <h3><b>strict_quotes()</b></h3>
<p>Return the current value of strict quotes flag for this header or for its ancestor if not set locally</p>
<p>If true, we are stricter about which characters result in a quoted string</p> <h3>set_strict_quotes( $value )</h3>
<p>Set the value of strict quotes</p>
<p>If true, we are stricter about which characters result in a quoted string</p>
<p>Default false</p> <h3>as_string_prefix( $header )</h3>
<p>Add the prefix to as_string for this object when calledas a child of another objects as_string method call.</p> <h3><b>as_json()</b></h3>
<p>Return this instance as a JSON serialised string</p> <h3><b>as_string()</b></h3>
<p>Returns this instance as a string.</p> <h3>build_string( $header )</h3>
<p>Build a string using the supplied Mail::AuthenticationResults::FoldableHeader object.</p> <h3>search( $search )</h3>
<p>Apply search rules in $search to this instance and return a Mail::AuthenticationResults::Header::Group object containing the matches.</p>
<p>$search is a HASHREF with the following possible key/value pairs</p>
<dl> 
<dt>key</dt> 
<dd>Match if the instance key matches the supplied value (string or regex)</dd> 
<dt>value</dt> 
<dd>Match if the instance value matches the supplied value (string or regex)</dd> 
<dt>isa</dt> 
<dd>Match is the instance class typs matches the supplied value. This is a lowercase version of the class type, (comment,entry,subentry,etc))</dd> 
<dt>has</dt> 
<dd>An arrayref of searches, match this class if the supplied search queries would return at least 1 result each</dd>
</dl> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
