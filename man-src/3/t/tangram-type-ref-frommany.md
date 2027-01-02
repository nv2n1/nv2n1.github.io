---
title: "Tangram::Type::Ref::FromMany(3)"
name: "tangram-type-ref-frommany"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-type-ref-frommany/"
description: "Tangram::Type::Ref::FromMany – map references to persistent objects"
---

<p>Tangram::Type::Ref::FromMany – map references to persistent objects</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   # or
   use Tangram::Core;
   use Tangram::Type::Ref::FromMany;
   $schema = Tangram::Schema-&gt;new(
       classes =&gt; { Company =&gt; { fields =&gt; {
         ref =&gt; [ qw( ceo vice_ceo ) ]
   # or
   $schema = Tangram::Schema-&gt;new(
       classes =&gt; { Company =&gt; { fields =&gt; {
         ref =&gt;
         {
            ceo =&gt;
            {
               col =&gt; 'ceo',
               null =&gt; 0
            },
            vice_ceo =&gt;
            {
               ...
            }</code></pre><h2>DESCRIPTION</h2>
<p>This class is responsible for mapping fields that contain a reference to a Perl object. The persistent fields are grouped in a hash under the &quot;ref&quot; key in the field hash.</p>
<p>The target object must belong to a persistent class.</p>
<p>Tangram uses a column on the source object to store the id of the target object.</p>
<p>The persistent fields may be specified either as a hash or as an array of field names.</p>
<p>In the hash form, each entry consists in a field name and an associated option hash. The option hash may contain the following fields:</p>
<ul> <li>aggreg</li> <li>col</li> <li>type_col</li> <li>class</li> <li>null</li> <li>deep_update</li>
</ul>
<p>Optional field &quot;aggreg&quot; specifies that the referenced element (if any) must be removed (erased) from persistent storage along with the source object. The default is not to aggregate.</p>
<p>&quot;col&quot; sets the name of the column that contains the target object's id. This field is optional, it default to the persistent field name. You need to specify a column name if the field name is not an allowed SQL column identifier.</p>
<p>&quot;type_col&quot; sets the name of the second column, that contains the target object's type id. This field is optional, it default to the value of &quot;col&quot; with &quot;&quot;_type&quot;&quot; appended. Set to the empty string (&quot;&quot;) to disable this column, which requires that you also specify a class.</p>
<p>&quot;class&quot; specifies the base class of the reference, which automatically disables &quot;type_col&quot; (currently unimplemented).</p>
<p>&quot;null&quot;, if present and set to true, directs <b>deploy()</b> to generate SQL code that allows NULL values for that column.</p>
<p>Optional field &quot;deep_update&quot; specificies that the target object has to be updated automatically when &quot;update&quot; is called on the source object. Automatic update ensures consisitency between the Perl representation and the DBMS state, but degrades update performance so use it with caution. The default is not to do automatic updates.</p>
<p><b>warning</b>: there is currently something of a bug with all deep_update collections. If you (for instance) insert an object, and a property of that object that is deep_update, then sometimes things end up getting inserted twice - especially in mapping tables. This is currently under investigation.</p>
<p>You may also pass the names of the persistent fields in an array, in which case Tangram uses the field names as column names and allows NULL values.</p> <h2>IMPLEMENTATION NOTES</h2> <h3>INHERITANCE</h3>
<p>Ref directly inherits from Tangram::Type::Scalar, and indirectly from Type.</p> <h3>STORING REFERENCES</h3>
<p>When Tangram stores a reference to another object, it stores the target object's OID in the source object's table, just like what happens with other scalar types like String and Number.</p>
<p>At least that's what <i>basically</i> happens, but there can be complications.</p>
<p>Complication #1: the target object is not persistent yet. Thus it doesn't have an OID yet. Tangram will attempt to store the target object; if this succeeds, the target object gets an OID too and Tangram can proceed.</p>
<p>Complication #2: Tangram may detect that the target object is already being saved; this happens in presence of cycles. Let's take an example:</p>

<pre>        $homer = Person-&gt;new();
        $marge = Person-&gt;new();
        $homer-&gt;{partner} = $marge;
        $marge-&gt;{partner} = $homer;
        $storage-&gt;insert( $homer );
</pre>
<p>What happens here? Tangram detects that $homer refers to $marge, and that $marge is not yet persistent. So it ignores $homer for a while, and proceeds to storing $marge.</p>
<p>In the process, Tangram sees that $marge refers to $homer - which is not persistent yet! its <b>insert()</b> is suspended. Fortunately Tangram realizes that, and doesn't attempt to store $homer again. Instead it stores a NULL in the 'partner' column of Marge's row.</p>
<p>Tangram also schedules an UPDATE statement that will be executed just before returning from the call to <b>insert()</b>. That statement will patch Marge's 'partner' column with the proper OID.</p> <h3>LOADING REFERENCES</h3>
<p>Tangram never loads the target object in the process of retrieving the source object. Doing so could have disastrous consequences. For example, consider a family tree, where each Person has a reference to Mom and Dad. Pulling any single Person would eventually retrieve everybody up to Adam and Eve! If Tangram did work that way, that is...</p>
<p>Instead, Tangram ties all the fields that are declared as outgoing references to a package (Tangram::Lazy::Ref). The underlying object keeps track of the source object's OID, the Storage object, and the name of the persistent field.</p>
<p>When - if - a reference field is accessed, the target object is pulled from the database (if it's not already present in memory), and the field is untied and its value is replaced with a reference to the target object. As a result, the target object is loaded on demand, but in an almost transparent fashion (why almost? because you can always use <b>tied()</b> on the field and detect that strange things are taking place).</p>
