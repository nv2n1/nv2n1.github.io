---
title: "JE::Types(3)"
name: "je-types"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-types/"
description: "JE::Types – JavaScript types and objects"
---

<p>JE::Types – JavaScript types and objects</p>
<p>This is just documentation, not a module.</p> <h2>DESCRIPTION</h2>
<p>The various JavaScript types and objects are represented by Perl classes in JE (which are listed below). This document describes the basic interface implemented by these classes. Information specific to each class can be found on its own manual page.</p> <h2>UPGRADING VALUES</h2>
<p>When a value is passed from Perl to JavaScript, it will be &quot;upgraded&quot; to a Perl object representing a JavaScript value. This is done by the &quot;upgrade&quot; method of the global object.</p>
<p>If the value to be upgraded is a blessed reference, and the class into which it is blessed has been bound using JE's &quot;bind_class&quot; method, it is wrapped up in a proxy object that provides the methods JS needs. A blessed reference whose class has not been bound will be left alone (we assume you know what you are doing). Otherwise the conversion is as follows:</p>

<pre>  From            To
  -------------------------
  undef           undefined
  array ref       Array
  hash ref        Object
  code ref        Function
  '0'             number
  other scalar    string
</pre>
<p><b>WARNING:</b> The 'upgrading' of simple scalars (strings/numbers) and regexps is still subject to change.</p>
<p><b>To do:</b> Make &amp;JE::upgrade detect whether a simple scalar is a string or number.</p>
<p><b>To do:</b> Convert Regexp objects to JE::Object::RegExp objects.</p> <h2>WHICH CLASSES ARE WHICH</h2>
<p>Each built-in JavaScript class or primitive type is a Perl class underneath. Here is the complete list of object classes:</p>

<pre>  JavaScript   Perl
  -----------------
  Object          JE::Object
  Function        JE::Object::Function
  Array           JE::Object::Array
  String          JE::Object::String
  Boolean         JE::Object::Boolean
  Number          JE::Object::Number
  Date            JE::Object::Date
  RegExp          JE::Object::RegExp
  Error           JE::Object::Error
  RangeError      JE::Object::Error::RangeError
  ReferenceError  JE::Object::Error::ReferenceError
  SyntaxError     JE::Object::Error::SyntaxError
  TypeError       JE::Object::Error::TypeError
  URIError        JE::Object::Error::URIError
</pre>
<p>And here are the primitive types:</p>

<pre>  string          JE::String
  number          JE::Number
  boolean         JE::Boolean
  null            JE::Null
  undefined       JE::Undefined
</pre>
<p>And I might also mention a few special cases:</p>

<pre>  Global              JE
  Math                JE::Object::Math
  Arguments           JE::Object::Function::Arguments
  Function scope      JE::Object::Function::Call
  RegExp constructor  JE::Object::Function::RegExpConstructor
</pre>
<p>The last three are for internal use.</p> <h2>PUBLIC API</h2> <h3>Using JS Values as Scalars</h3>
<p>Every JS data type can be used as a string, boolean or number. It works exactly as it does in JavaScript. For example:</p>

<pre>  $num = $je-&gt;eval('42');
  $num2 = $je-&gt;eval('NaN');
  print $num2; # prints NaN
  print 0+$num2; # prints nan or NaN, depending or your system
                 # (or something really weird on Windows).
  $zero_str = $je-&gt;eval(&quot;'0'&quot;);
  print &quot;true&quot; if $zero_str; # prints 'true'
  print &quot;false&quot; unless 0+$zero_str; # prints 'false'
  $false = $je-&gt;eval('false');
  print $false; # prints 'false'
  print &quot;false&quot; unless $false; # also prints 'false'
</pre> <h3>Property Access</h3>
<p>To access the property of a JS object, or of the JS environment itself (i.e., a global variable), just use it as a hash ref:</p>

<pre>  $je-&gt;{String};    # gives you the String constructor function
  $je-&gt;{undefined}; # the undefined value
  my $obj = $je-&gt;eval('var obj = new Object; return obj');
  $obj-&gt;{foo} = 'bar';
</pre>
<p>&quot;keys&quot; will return a list of the object's enumerable properties, including those inherited from its prototype. The following example prints 'baz foo ':</p>

<pre>  $obj = $je-&gt;eval('Object.prototype.foo=&quot;bar&quot;; ({baz:43}) ');
  print &quot;$_ &quot; for keys %$obj;
</pre>
<p>&quot;exists&quot; and &quot;delete&quot; act upon properties of the object itself, ignoring those of its prototype, so &quot;exists $obj-&gt;{foo}&quot; will return false.</p> <h3>Calling Methods</h3>
<p>To call a method on an object or primitive data type, use the &quot;method&quot; method:</p>

<pre>  my $number = $je-&gt;eval('42');
  $number-&gt;method('toString', 16); # returns the number in hexadecimal
</pre> <h3>Calling Functions</h3>
<p>Just use a function as though it were a coderef:</p>

<pre>  $je-&gt;{Array}-&gt;();
</pre>
<p>If you need to specify the invocant ('this' value), use the &quot;call_with&quot; method:</p>

<pre>  $je-&gt;{Number}{prototype}{toString}-&gt;call_with($je-&gt;eval('42'), 16);
</pre> <h3>Just Getting a Simple Perl Scalar</h3>
<p>To convert one of the fancy objects returned by JE into a simple Perl value, use the &quot;value&quot; method.</p>

<pre>  $number-&gt;value; # simple Perl scalar
  $str-&gt;value;    # likewise
  $obj-&gt;value;    # hash ref
  $array-&gt;value;  # array ref
</pre>
<p>Currently the &quot;value&quot; method of objects and arrays is not recursive, but I plan to make it so later on. The only way to get consistent behaviour between this and future versions is to pass &quot;recursive =&gt; 0&quot; as arguments.</p> <h2>DATA TYPE API (in more detail)</h2>
<p>If you are going to write your own custom data types, proxy objects, or subclasses of JE's classes, you'll need to read this. If not, you shouldn't need to, but you might like to anyway. :-)</p>
<p>Be warned that some of the methods described here can be hard to use, and can easily result in code that's hard to debug, if misused. This applies to those that expect their arguments already to be objects compatible with the JE::Types interface. If you are not sure that a value you have is such, run it through the global object's &quot;upgrade&quot; method (or just use the &quot;PUBLIC API&quot;, above).</p>
<p>These are the methods that the JavaScript engine itself uses (as opposed to those provided for convenient access from the Perl side). Each class provides whichever of the following methods are applicable. If an object does not support a particular method, a TypeError will be thrown when JavaScript code (indirectly) tries to call that method. (For instance, &quot;'some_string'()&quot; will attempt to call the &quot;call&quot; method of JE::String, thus resulting in a TypeError).</p>
<dl> 
<dt>prop($name)</dt> 
 
<dt>prop($name, $new_value)</dt> 
<dd>Gets or sets a property. Setting a property returns the new value. The return value will be a Perl undef if the property does not exist. See also JE::Object, for the &quot;prop({ ... })&quot; usage. <p>The new value is expected already to be an object compatible with the JE::Types interface.</p> </dd> 
<dt>keys</dt> 
<dd>Returns a list of the names of enumerable properties. This is a list of Perl strings, not JE::Strings.</dd> 
<dt>delete($name)</dt> 
<dd>Deletes the property named $name, if it is deletable. If the property did not exist or it was deletable, then true is returned. If the property exists and could not be deleted, false is returned. <p>JE::Object will also take a second argument, that allows one to indicate whether an undeletable property should be deleted. This is required by custom classes if the object in question is the global object.</p> <p>The return value is a Perl scalar, not a JE::Boolean.</p> </dd> 
<dt>value</dt> 
<dd>This returns a value that is supposed to be useful in Perl. The &quot;value&quot; method of a JE::Object::Array, for instance, produces an array ref.</dd> 
<dt>call(@args)</dt> 
<dd>Runs the code associated with the object if it is a function. The arguments are passed as-is, and are not upgraded.</dd> 
<dt>apply($obj, @args)</dt> 
<dd>Runs the code associated with the object if it is a function. $obj will be passed to the function as its invocant (its 'this' value). The arguments are passed, as-is, and are not upgraded.</dd> 
<dt>construct(@args)</dt> 
<dd>This is just like calling a function in JS with the &quot;new&quot; keyword (which itself calls this method). It calls the constructor, if this function has one (functions written in JS don't have this). Otherwise, an empty object will be created and passed to the function as its invocant. The return value of the function will be returned if it is an object. Otherwise it will be discarded, and the object originally passed to the function will be returned instead (possibly modified).</dd> 
<dt>exists($property_name)</dt> 
<dd>Returns a boolean indicating whether the property exists and is not inherited from a prototype. Used by &quot;Object.prototype.hasOwnProperty&quot;. (The &quot;in&quot; operator checks to see whether the return value of &quot;prop&quot; is defined.) <p><b>To do:</b> Implement this method in subclasses of JE::Object.</p> </dd> 
<dt>is_readonly($property_name)</dt> 
<dd>Not supported by the primitive JE classes. This returns a boolean indicating whether a given property is readonly. If it doesn't exist, then the &quot;is_readonly&quot; method of the object's prototype is called with the same arguments. If there is no prototype, false is returned. This is used internally by JE::Object's &quot;prop&quot; method.</dd> 
<dt>is_enum($property_name)</dt> 
<dd>Not supported (yet) by the primitive JE classes. This returns a boolean indicating whether a given property is enumerable. This is used by &quot;Object.prototype.propertyIsEnumerable&quot;.</dd> 
<dt>typeof</dt> 
<dd>Returns a Perl string containing the type of the object. Used by the JS &quot;typeof&quot; operator.</dd> 
<dt>class</dt> 
<dd>This applies to object classes only (though it is going to change, so that primitives can pretend to be objects). It returns a Perl string containing the type of object. This is only used by the default JavaScript &quot;toString&quot; method. If you create your own object class without subclassing JE::Object, you should <i>still</i> provide the &quot;class&quot; method, so that this JS code will still work:  <pre>  YourClass.prototype.toString = Object.prototype.toString;
  (new YourClass).toString();
    </pre> </dd> 
<dt>id</dt> 
<dd>This returns a unique id for the object or primitive, used by the JavaScript &quot;===&quot; operator. This id is unique as a <i>string,</i> not as a number. <p>The JE primitive classes provide a unique string beginning with the data type. The JE::Object and its subclasses return the memory address of the object itself. If you subclass JE::Object, you should not have to implement this method, unless you have multiple objects that you would like JS to consider the same object.</p> <p>Note that the id 'num:nan' is treated specially. It is never considered equal to itself.</p> </dd> 
<dt>primitive</dt> 
<dd>Returns true or false.</dd> 
<dt>prototype</dt> 
 
<dt>prototype ( $obj )</dt> 
<dd>This applies to objects only, not to primitives. This method returns the prototype of the object, or undef if there is no prototype. If $obj is specified, the prototype is set to that object first. The &quot;prop&quot; method uses this method, as does &quot;JE::Object-&gt;new&quot;.</dd> 
<dt>to_primitive($preferred_type)</dt> 
 
<dt>to_boolean</dt> 
 
<dt>to_string</dt> 
 
<dt>to_number</dt> 
 
<dt>to_object</dt> 
<dd>These each perform the appropriate type conversion. $preferred_type, which is optional, must be either 'string' or 'number'. <p>Calling &quot;to_string&quot; or &quot;to_number&quot; on a object is not exactly the same as calling &quot;to_primitive('string')&quot; or &quot;to_primitive('number')&quot;, because the argument to &quot;to_primitive&quot; is merely a <i>suggestion.</i></p> <p>The last four methods in this list should not be overridden by subclasses of JE::Object.</p> </dd> 
<dt>global</dt> 
<dd>Returns a reference to the global object.</dd> 
<dt>taint($taint_brush)</dt> 
<dd>This will only be called if it is implemented. Of JE's types, only primitive strings and numbers implement this. <p>$taint_brush will always be a tainted empty string. If the object's internal value is not tainted, this method should return a tainted clone of the object. Otherwise, it should return the object itself.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>JE and all the modules listed above under &quot;WHICH CLASSES ARE WHICH&quot;.</p>
