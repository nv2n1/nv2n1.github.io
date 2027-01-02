---
title: "AnyEvent::XMPP::Ext::DataForm(3)"
name: "anyevent-xmpp-ext-dataform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-dataform/"
description: "AnyEvent::XMPP::Ext::DataForm – XEP-0004 DataForm"
---

<p>AnyEvent::XMPP::Ext::DataForm – XEP-0004 DataForm</p>  <h2>DESCRIPTION</h2>
<p>This module represents a Data Form as specified in XEP-0004.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
 
<dt><b>append_field ($field)</b></dt> 
<dd>This method appends a field to the form. $field must have the structure as described in &quot;FIELD STRUCTURE&quot; below.</dd> 
<dt><b>from_node ($node)</b></dt> 
<dd>This method interprets the AnyEvent::XMPP::Node object in $node as data form XML node and reads out the fields and all associated information. <p>($node must be the XML node of the &lt;x xmlns='jabber:x:data'&gt; tag).</p> </dd> 
<dt><b>make_answer_form ($request_form)</b></dt> 
<dd>This method initializes this form with default answers and other neccessary fields from $request_form, which must be of type AnyEvent::XMPP::Ext::DataForm or compatible. <p>The result will be a form with a copy of all fields which are not of type &quot;fixed&quot;. The fields will also have the default value copied over.</p> <p>The form type will be set to &quot;submit&quot;.</p> <p>The idea is: this creates a template answer form from $request_form.</p> <p>To strip out the unneccessary fields later you don't need call the &quot;clear_empty_fields&quot; method.</p> </dd> 
<dt><b>clear_empty_fields</b></dt> 
<dd>This method removes all fields that have no values and options.</dd> 
<dt><b>remove_field ($field_or_var)</b></dt> 
<dd>This method removes a field either by it's unique name or by reference. $field_or_var can either be the unique name or the actual field hash reference you get from &quot;get_field&quot; or &quot;get_fields&quot;.</dd> 
<dt><b>set_form_type ($type)</b></dt> 
<dd>This method sets the type of the form, which must be one of:  <pre>   form, submit, cancel, result
    </pre> </dd> 
<dt><b>form_type</b></dt> 
<dd>This method returns the type of the form, which is one of the options described in &quot;set_form_type&quot; above or undef if no type was yet set.</dd> 
<dt><b>get_reported_fields</b></dt> 
<dd>If this is a search result this method returns more than one element here. The returned list consists of fields as described in &quot;FIELD STRUCTURE&quot;, only that they lack values and options. <p>See also the &quot;get_items&quot; method.</p> </dd> 
<dt><b>get_items</b></dt> 
<dd>If this form is a search result this method returns the list of items of that search. <p>An item is a array ref of fields (field structure is described in &quot;FIELD STRUCTURE&quot;). This method returns a list of items.</p> </dd> 
<dt><b>get_fields</b></dt> 
<dd>This method returns a list of fields. Each field has the structure as described in &quot;FIELD STRUCTURE&quot;.</dd> 
<dt><b>get_field ($var)</b></dt> 
<dd>Returns the field with the unique field name $var or undef if no such field is in this form.</dd> 
<dt><b>set_field_value ($var, </b><b>$value</b><b>)</b></dt> 
<dd>This method sets the value of the field with the unique name $var. If the field has supports multiple values all values will be removed and only $value will be added, if $value is undefined the field's value will be deleted.</dd> 
<dt><b>add_field_value ($var, </b><b>$value</b><b>)</b></dt> 
<dd>This method adds the $value to the field with the unique name $var. If the field doesn't support multiple values this method has the same effect as &quot;set_field_value&quot;.</dd> 
<dt><b>to_simxml</b></dt> 
<dd>This method converts the form to a data strcuture that you can pass as &quot;node&quot; argument to the &quot;simxml&quot; function which is documented in AnyEvent::XMPP::Util. <p>Example call might be:</p>  <pre>   my $node = $form-&gt;to_simxml;
   simxml ($w, defns =&gt; $node-&gt;{ns}, node =&gt; $node);
    </pre> <p><b>NOTE:</b> The returned simxml node has the &quot;dns&quot; field set so that no prefixes are generated for the namespace it is in.</p> </dd> 
<dt><b>as_debug_string</b></dt> 
<dd>This method returns a string that represents the form. Only for debugging purposes.</dd>
</dl> <h2>FIELD STRUCTURE</h2>
<pre>   {
      label    =&gt; 'field label',
      type     =&gt; 'field type',
      var      =&gt; '(unique) field name'
      required =&gt; true or false value,
      values   =&gt; [
         'value text',
         ...
      ],
      options  =&gt; [
         ['option label', 'option text'],
         ...
      ]
   }
</pre>
<p>For the semantics of all fields please consult XEP 0004.</p> <h2>SEE ALSO</h2>
<pre>   XEP 0004
</pre> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
