---
title: "Tangram::Type::Array::FromOne(3)"
name: "tangram-type-array-fromone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-array-fromone/"
description: "Tangram::Type::Array::FromOne – map Perl arrays using a foreign key"
---

<p>Tangram::Type::Array::FromOne – map Perl arrays using a foreign key</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   # or
   use Tangram::Core;
   use Tangram::Type::Array::FromOne;
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { Agenda =&gt; { fields =&gt; {
      iarray =&gt;
      {
         # long form
         entries =&gt;
         {
            class =&gt; 'Entry',
            coll =&gt; 'agenda',
         },
         # or (short form)
         entries =&gt; 'Entry',
      }</code></pre><h2>DESCRIPTION</h2>
<p>This class maps references to a Perl array in an intrusive fashion. The persistent fields are grouped in a hash under the &quot;iarray&quot; key in the field hash.</p>
<p>The array may contain only objects of persistent classes. These classes must have a common persistent base class.</p>
<p>Tangram uses two columns on the element's table to store:</p>
<ul> <li>the id of the object containing the collection</li> <li>the position of the element in the collection</li>
</ul>
<p>CAUTION: the same object may not be an element of the same collection, in two different objects. This mapping may be used only for one-to-many relationships.</p>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>class</li> <li>aggreg</li> <li>back</li> <li>coll</li> <li>slot</li> <li>deep_update</li>
</ul>
<p>Mandatory field &quot;class&quot; specifies the class of the elements.</p>
<p>Optional field &quot;aggreg&quot; specifies that the elements of the collection must be removed (erased) from persistent storage along with the containing object. The default is not to aggregate.</p>
<p>Optional field &quot;back&quot; sets the name of a field that is inserted in the elements. That field acts as a demand-loaded, read-only reference to the object containing the collection.</p>
<p>Optional field &quot;coll&quot; sets the name the column containing the id of the containing object. This defaults to 'C_m', where 'C' is the class of the containing object, and 'm' is the field name.</p>
<p>Optional field &quot;slot&quot; sets the name the column containing the id of the containing object. This defaults to 'C_m_slot', where 'C' is the class of the containing object, and 'm' is the field name.</p>
<p>The &quot;C&quot; in C_m and C_m_slot are passed through the schema normalisation function before being combined into a column name.</p>
<p>Optional field &quot;deep_update&quot; specificies that all elements have to be updated automatically when &quot;update&quot; is called on the collection object. Automatic update ensures consisitency between the Perl representation and the DBMS state, but degrades update performance so use it with caution. The default is not to do automatic updates.</p>
<p>If the descriptor is a string, it is interpreted as the name of the element's class. This is equivalent to specifying only the &quot;class&quot; field in the hash variant.</p>
