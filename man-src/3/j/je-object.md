---
title: "JE::Object(3)"
name: "je-object"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object/"
description: "JE::Object – Base class for all JavaScript objects"
---

<p>JE::Object – Base class for all JavaScript objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  use JE::Object;
  $j = new JE;
  $obj = new JE::Object $j;
  $obj-&gt;prop('property1', $new_value);  # sets the property
  $obj-&gt;prop('property1');              # returns $new_value;
  $obj-&gt;{property1} = $new_value;       # or use it as a hash
  $obj-&gt;{property1};                    # ref like this
  $obj-&gt;keys; # returns a list of the names of enumerable property
  keys %$obj;
  $obj-&gt;delete('property_name');
  delete $obj-&gt;{property_name};
  $obj-&gt;method('method_name', 'arg1', 'arg2');
    # calls a method with the given arguments
  $obj-&gt;value ;    # returns a value useful in Perl (a hashref)
  "$obj";  # "[object Object]" -- same as $obj-&gt;to_string-&gt;value
  0+$obj"; #  nan -- same as $obj-&gt;to_number-&gt;value
  # etc.</code></pre><h2>DESCRIPTION</h2>
<p>This module implements JavaScript objects for JE. It serves as a base class for all other JavaScript objects.</p>
<p>A JavaScript object is an associative array, the elements of which are its properties. A method is a property that happens to be an instance of the &quot;Function&quot; class (&quot;JE::Object::Function&quot;).</p>
<p>JE::Object objects can be used in Perl as a number, string or boolean. The result will be the same as in JavaScript. The &quot;%{}&quot; (hashref) operator is also overloaded and returns a hash that can be used to modify the object. See &quot;USING AN OBJECT AS A HASH&quot;.</p>
<p>See also JE::Types for descriptions of most of the methods. Only what is specific to JE::Object is explained here.</p> <h2>METHODS</h2>
<dl> 
<dt>$obj = JE::Object-&gt;new( $global_obj )</dt> 
 
<dt>$obj = JE::Object-&gt;new( $global_obj, $value )</dt> 
 
<dt>$obj = JE::Object-&gt;new( $global_obj, \%options )</dt> 
<dd>This class method constructs and returns a new JavaScript object, unless $value is already a JS object, in which case it just returns it. The behaviour is the same as the &quot;Object&quot; constructor in JavaScript. <p>The %options are as follows:</p>  <pre>  prototype  the object to be used as the prototype for this
             object (Object.prototype is the default)
  value      the value to be turned into an object
    </pre> <p>&quot;prototype&quot; only applies when &quot;value&quot; is omitted, undef, undefined or null.</p> <p>To convert a hash into an object, you can use the hash ref syntax like this:</p>  <pre>  new JE::Object $j, { value =&gt; \%hash }
    </pre> <p>Though it may be easier to write:</p>  <pre>  $j-&gt;upgrade(\%hash)
    </pre> <p>The former is what &quot;upgrade&quot; itself uses.</p> </dd> 
<dt>$obj-&gt;new_function($name, sub { ... })</dt> 
 
<dt>$obj-&gt;new_function(sub { ... })</dt> 
<dd>This creates and returns a new function object. If $name is given, it will become a property of the object. The function is enumerable, like &quot;alert&quot; <i>et al.</i> in web browsers. <p>For more ways to create functions, see JE::Object::Function.</p> </dd> 
<dt>$obj-&gt;new_method($name, sub { ... })</dt> 
 
<dt>$obj-&gt;new_method(sub { ... })</dt> 
<dd>This is the same as &quot;new_function&quot;, except that the subroutine's first argument will be the object with which the function is called, and that the property created will not be enumerable. This allows one to add methods to &quot;Object.prototype&quot;, for instance, without making every for-in loop list that method. <p>For more ways to create functions, see JE::Object::Function.</p> </dd> 
<dt>$obj-&gt;prop( $name )</dt> 
 
<dt>$obj-&gt;prop( $name =&gt; $value )</dt> 
 
<dt>$obj-&gt;prop({ ... })</dt> 
<dd>See &quot;JE::Types&quot; for the first two uses. <p>When the &quot;prop&quot; method is called with a hash ref as its argument, the prototype chain is <i>not</i> searched. The elements of the hash are as follows:</p>  <pre>  name      property name
  value     new value
  dontenum  whether this property is unenumerable
  dontdel   whether this property is undeletable
  readonly  whether this property is read-only
  fetch     subroutine called when the property is fetched
  store     subroutine called when the property is set
  autoload  see below
    </pre> <p>If &quot;dontenum&quot;, &quot;dontdel&quot; or &quot;readonly&quot; is given, the attribute in question will be set. If &quot;value&quot; is given, the value of the property will be set, regardless of the attributes.</p> <p>&quot;fetch&quot; and &quot;store&quot;, if specified, must be subroutines for fetching/setting the value of the property. The 'fetch' subroutine will be called with ($object, $storage_space) as the arguments, where $storage_space is a hash key inside the object that the two subroutines can use for storing the value (they can ignore it if they like). The 'store' subroutine will be call with ($object, $new_value, $storage_space) as the arguments. Values assigned to the storage space from within these routines are <i>not</i> upgraded, neither is the return value of &quot;fetch&quot;. &quot;fetch&quot; and &quot;store&quot; do not necessarily have to go together. If you only specify &quot;fetch&quot;, then the value will be set as usual, but &quot;fetch&quot; will be able to mangle the value when it is retrieved. Likewise, if you only specify &quot;store&quot;, the value will be retrieved the usual way, so you can use this for validating or normalising the assigned value, for instance. <b>Note:</b> Currently, a simple scalar or unblessed coderef in the storage space will cause autoloading, but that is subject to change.</p> <p>&quot;autoload&quot; can be a string or a coderef. It will be called/evalled the first time the property is accessed (accessing it with a hash ref as described here does not count). If it is a string, it will be evaluated in the calling package (see warning below), in a scope that has a variable named $global that refers to the global object. The result will become the property's value. The value returned is not currently upgraded. The behaviour when a simple scalar or unblessed reference is returned is undefined. &quot;autoload&quot; will be ignored completely if &quot;value&quot; or &quot;fetch&quot; is also given. <b>Warning:</b> The 'calling package' may not be what you think it is if a subclass overrides &quot;prop&quot;. It may be the subclass in such cases. To be on the safe side, always begin the string of code with an explicit &quot;package&quot; statement. (If anyone knows of a clean solution to this, please let the author know.)</p> <p>This hash ref calling convention does not work on Array objects when the property name is &quot;length&quot; or an array index (a non-negative integer below 4294967295). It does not work on String objects if the property name is &quot;length&quot;.</p> </dd> 
<dt>$obj-&gt;delete($property_name, $even_if_it's_undeletable)</dt> 
<dd>Deletes the property named $name, if it is deletable. If the property did not exist or it was deletable, then true is returned. If the property exists and could not be deleted, false is returned. <p>If the second argument is given and is true, the property will be deleted even if it is marked is undeletable. A subclass may override this, however. For instance, Array and String objects always have a 'length' property which cannot be deleted.</p> </dd> 
<dt>$obj-&gt;typeof</dt> 
<dd>This returns the string 'object'.</dd> 
<dt>$obj-&gt;class</dt> 
<dd>Returns the string 'Object'.</dd> 
<dt>$obj-&gt;value</dt> 
<dd>This returns a hash ref of the object's enumerable properties. This is a copy of the object's properties. Modifying it does not modify the object itself.</dd>
</dl> <h2>USING AN OBJECT AS A HASH</h2>
<p>Note first of all that &quot;\%$obj&quot; is <i>not</i> the same as &quot;$obj-&gt;value&quot;. The &quot;value&quot; method creates a new hash containing just the enumerable properties of the object and its prototypes. It's just a plain hash--no ties, no magic. %$obj, on the other hand, is another creature...</p>
<p>%$obj returns a magic hash which only lists enumerable properties when you write &quot;keys %$obj&quot;, but still provides access to the rest.</p>
<p>Using &quot;exists&quot; on this hash will check to see whether it is the object's <i>own</i> property, and not a prototype's.</p>
<p>Assignment to the hash itself currently throws an error:</p>

<pre>  %$obj = (); # no good!
</pre>
<p>This is simply because I have not yet figured out what it should do. If anyone has any ideas, please let me know.</p>
<p>Autovivification works, so you can write</p>

<pre>  $obj-&gt;{a}{b} = 3;
</pre>
<p>and the 'a' element will be created if did not already exist. Note that, if the property &quot;did&quot; exist but was undefined (from JS's point of view), this throws an error.</p> <h2>INNARDS</h2>
<p>Each &quot;JE::Object&quot; instance is a blessed reference to a hash ref. The contents of the hash are as follows:</p>

<pre>  $$self-&gt;{global}         a reference to the global object
  $$self-&gt;{props}          a hash ref of properties, the values being
                           JavaScript objects
  $$self-&gt;{prop_readonly}  a hash ref with property names for the keys
                           and booleans  (that indicate  whether  prop-
                           erties are read-only) for the values
  $$self-&gt;{prop_dontdel}   a hash ref in the same format as
                           prop_readonly that indicates whether proper-
                           ties are undeletable
  $$self-&gt;{keys}           an array of the names of enumerable
                           properties
  $$self-&gt;{prototype}      a reference to this object's prototype
</pre>
<p>In derived classes, if you need to store extra information, begin the hash keys with an underscore or use at least one capital letter in each key. Such keys will never be used by the classes that come with the JE distribution.</p> <h2>SEE ALSO</h2>
<p>JE</p>
<p>JE::Types</p>
