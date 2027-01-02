---
title: "Tangram::Type::Set::FromOne(3)"
name: "tangram-type-set-fromone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-set-fromone/"
description: "Tangram::Type::Set::FromOne – map Set::Object using a foreign key"
---

<p>Tangram::Type::Set::FromOne – map Set::Object using a foreign key</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   # or
   use Tangram::Core;
   use Tangram::Type::Set::FromOne;
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { Basket =&gt; { fields =&gt; {
      iset =&gt;
      {
         # long form
         fruits =&gt;
         {
            class =&gt; 'Fruit',
            coll =&gt; 'basket',
         },
         # or (short form)
         fruits =&gt; 'Fruit',
      }</code></pre><h2>DESCRIPTION</h2>
<p>This class maps references to Set::Object collections in an intrusive fashion. The persistent fields are grouped in a hash under the &quot;iset&quot; key in the field hash.</p>
<p>The set may contain only objects of persistent classes. These classes must have a common persistent base class.</p>
<p>Tangram uses a column on the element's table to store the id of the object containing the collection.</p>
<p>CAUTION: the same object may not be an element of the same collection, in two different objects. This mapping may be used only for one-to-many relationships.</p>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>class <p>Mandatory field &quot;class&quot; specifies the class of the elements.</p> </li> <li>aggreg <p>Optional field &quot;aggreg&quot; specifies that the elements of the collection must be removed (erased) from persistent storage along with the containing object. The default is not to aggregate.</p> </li> <li>back <p>Optional field &quot;back&quot; sets the name of a field that is inserted in the elements. That field acts as a demand-loaded, read-only reference to the object containing the collection.</p> </li> <li>coll <p>Optional field &quot;coll&quot; sets the name the column containing the id of the containing object. This defaults to 'C_m', where 'C' is the class of the containing object (after passing through the normalisation function), and 'm' is the field name.</p> </li> <li>deep_update <p>Optional field &quot;deep_update&quot; specificies that all elements have to be updated automatically when &quot;update&quot; is called on the collection object. Automatic update ensures consisitency between the Perl representation and the DBMS state, but degrades update performance so use it with caution. The default is not to do automatic updates.</p> </li>
</ul>
<p>If the descriptor is a string, it is interpreted as the name of the element's class. This is equivalent to specifying only the &quot;class&quot; field in the hash variant.</p>
