---
title: "Tangram::Type::Array::FromMany(3)"
name: "tangram-type-array-frommany"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-array-frommany/"
description: "Tangram::Type::Array::FromMany – map Perl arrays using a link table"
---

<p>Tangram::Type::Array::FromMany – map Perl arrays using a link table</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   # or
   use Tangram::Core;
   use Tangram::Type::Array::FromMany;
   $schema = Tangram::Schema-&gt;new(
      classes =&gt; { Company =&gt; { fields =&gt; {
      array =&gt;
      {
         # long form
         employee =&gt;
         {
            class =&gt; 'Person',
            table =&gt; 'Company_employees',
            coll =&gt; 'company',
            item =&gt; 'employee',
            slot =&gt; 'slot'
         },
         # short form
         assets =&gt; 'Asset',
      }</code></pre><h2>DESCRIPTION</h2>
<p>Maps references to a Perl array. The persistent fields are grouped in a hash under the &quot;array&quot; key in the field hash.</p>
<p>The array may contain only objects of persistent classes. These classes must have a common persistent base class.</p>
<p>Tangram uses a link table to save the state of the collection. The table has three columns, which contain</p>
<ul> <li>the id of the container objects</li> <li>the id of the elements</li> <li>the position of the element in the array</li>
</ul>
<p>The field names are passed in a hash that associates a field name with a field descriptor. The field descriptor may be either a hash or a string. The hash uses the following fields:</p>
<ul> <li>class</li> <li>aggreg</li> <li>table</li> <li>coll</li> <li>item</li> <li>slot</li> <li>deep_update</li>
</ul>
<p>Mandatory field &quot;class&quot; specifies the class of the elements.</p>
<p>Optional field &quot;aggreg&quot; specifies that the elements of the collection must be removed (erased) from persistent storage along with the containing object. The default is not to aggregate.</p>
<p>Optional field &quot;table&quot; sets the name of the link table. This defaults to 'C_F', where C is the class of the containing object and F is the field name.</p>
<p>Optional field &quot;coll&quot; sets the name the column containing the ids of the containing objects. This defaults to 'coll'.</p>
<p>Optional field &quot;item&quot; sets the name the column containing the ids of the elements. This defaults to 'item'.</p>
<p>Optional field &quot;slot&quot; sets the name the column containing the position of the elements. This defaults to 'slot'.</p>
<p>Optional field &quot;deep_update&quot; specificies that all elements have to be updated automatically when &quot;update&quot; is called on the collection object. Automatic update ensures consisitency between the Perl representation and the DBMS state, but degrades update performance so use it with caution. The default is not to do automatic updates.</p>
<p>If the descriptor is a string, it is interpreted as the name of the element's class. This is equivalent to specifying only the &quot;class&quot; field in the hash variant.</p>
