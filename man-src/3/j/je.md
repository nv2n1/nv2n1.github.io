---
title: "JE(3)"
name: "je"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je/"
description: "JE – Pure-Perl ECMAScript (JavaScript) Engine"
---

<p>JE – Pure-Perl ECMAScript (JavaScript) Engine</p> <h2>VERSION</h2>
<p>Version 0.066 (alpha release)</p>
<p>The API is still subject to change. If you have the time and the interest, please experiment with this module (or even lend a hand :-). If you have any ideas for the API, or would like to help with development, please e-mail the author.</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  $j = new JE; # create a new global object
  $j-&gt;eval('({"this": "that", "the": "other"}["this"])');
  # returns "that"
  $parsed = $j-&gt;parse('new Array(1,2,3)');
 
  $rv = $parsed-&gt;execute; # returns a JE::Object::Array
  $rv-&gt;value;             # returns a Perl array ref
  $obj = $j-&gt;eval('new Object');
  # create a new object
  $foo = $j-&gt;{document}; # get property
  $j-&gt;{document} = $obj; # set property
  $j-&gt;{document} = {};   # gets converted to a JE::Object
  $j-&gt;{document}{location}{href}; # autovivification
  $j-&gt;method(alert =&gt; "text"); # invoke a method
  # create global function from a Perl subroutine:
  $j-&gt;new_function(print =&gt; sub { print @_, "\n" } );
  $j-&gt;eval(&lt;&lt;'--end--');
          function correct(s) {
                  s = s.replace(/[EA]/g, function(s){
                          return ['E','A'][+(s=='E')]
                  })
                  return s.charAt(0) +
                         s.substring(1,4).toLowerCase() +
                         s.substring(4)
          }
          print(correct("ECMAScript")) // :-)
  --end--</code></pre><h2>DESCRIPTION</h2>
<p>JE, short for JavaScript::Engine (imaginative, isn't it?), is a pure-Perl JavaScript engine. Here are some of its strengths:</p>
<ul> <li>Easy to install (no C compiler necessary*)</li> <li>The parser can be extended/customised to support extra (or fewer) language features (not yet complete)</li> <li>All JavaScript datatypes can be manipulated directly from Perl (they all have overloaded operators)</li> <li>The JavaScript datatypes provide &quot;TO_JSON&quot; methods for compatibility with JSON.pm.</li>
</ul>
<p>JE's greatest weakness is that it's slow (well, what did you expect?). It also uses and leaks lots of memory. (There is an experimental JE::Destroyer (q.v.) module that solves this if you load it first and then call &quot;JE::Destroyer::destroy($j)&quot; on the JE object when you have finished with it.)</p>
<p>* If you are using perl 5.9.3 or lower, then Tie::RefHash::Weak is required. Recent versions of it require Variable::Magic, an XS module (which requires a compiler of course), but version 0.02 of the former is just pure Perl with no XS dependencies.</p>
<p>There is currently an experimental version of the run-time engine, which is supposed to be faster, although it currently makes compilation slower. (If you serialise the compiled code and use that, you should notice a speed-up.) It will eventually replace the current one when it is complete. (It does not yet respect tainting or max_ops, or report line numbers correctly.) You can activate it by setting to 1 the ridiculously named YES_I_WANT_JE_TO_OPTIMISE environment variable, which is just a temporary hack that will later be removed.</p> <h2>USAGE</h2> <h3>Simple Use</h3>
<p>If you simply need to run a few JS functions from Perl, create a new JS environment like this:</p>

<pre>  my $je = new JE;
</pre>
<p>If necessary, make Perl subroutines available to JavaScript:</p>

<pre>  $je-&gt;new_function(warn =&gt; sub { warn @_ });
  $je-&gt;new_function(ok =&gt; \&amp;Test::More::ok);
</pre>
<p>Then pass the JavaScript functions to &quot;eval&quot;:</p>

<pre>  $je-&gt;eval(&lt;&lt;'___');
  function foo() {
      return 42
  }
  // etc.
  ___
  # or perhaps:
  use File::Slurp;
  $je-&gt;eval(scalar read_file 'functions.js');
</pre>
<p>Then you can access those function from Perl like this:</p>

<pre>  $return_val = $je-&gt;{foo}-&gt;();
  $return_val = $je-&gt;eval('foo()');
</pre>
<p>The return value will be a special object that, when converted to a string, boolean or number, will behave exactly as in JavaScript. You can also use it as a hash, to access or modify its properties. (Array objects can be used as arrays, too.) To call one of its JS methods, you should use the &quot;method&quot; method: &quot;$return_val-&gt;method('foo')&quot;. See JE::Types for more information.</p> <h3>Custom Global Objects</h3>
<p>To create a custom global object, you have to subclass JE. For instance, if all you need to do is add a &quot;self&quot; property that refers to the global object, then override the &quot;new&quot; method like this:</p>

<pre>  package JEx::WithSelf;
  @ISA = 'JE';
  sub new {
      my $self = shift-&gt;SUPER::new(@_);
      $self-&gt;{self} = $self;
      return $self;
  }
</pre> <h3>Using Perl Objects from JS</h3>
<p>See &quot;bind_class&quot;, below.</p> <h3>Writing Custom Data Types</h3>
<p>See JE::Types.</p> <h2>METHODS</h2>
<p>See also &quot;JE::Object&quot;, which this class inherits from, and &quot;JE::Types&quot;.</p>
<dl> 
<dt>$j = JE-&gt;new( %opts )</dt> 
<dd>This class method constructs and returns a new JavaScript environment, the JE object itself being the global object. <p>The (optional) options it can take are &quot;max_ops&quot; and &quot;html_mode&quot;, which correspond to the methods listed below.</p> </dd> 
<dt>$j-&gt;parse( $code, $filename, $first_line_no )</dt> 
<dd>&quot;parse&quot; parses the code contained in $code and returns a parse tree (a JE::Code object). <p>If the syntax is not valid, &quot;undef&quot; will be returned and $@ will contain an error message. Otherwise $@ will be a null string.</p> <p>The JE::Code class provides the method &quot;execute&quot; for executing the pre-compiled syntax tree.</p> <p>$filename and $first_line_no, which are both optional, will be stored inside the JE::Code object and used for JS error messages. (See also add_line_number in the JE::Code man page.)</p> </dd> 
<dt>$j-&gt;compile( STRING )</dt> 
<dd>Just an alias for &quot;parse&quot;.</dd> 
<dt>$j-&gt;eval( $code, $filename, $lineno )</dt> 
<dd>&quot;eval&quot; evaluates the JavaScript code contained in $code. E.g.:  <pre>  $j-&gt;eval('[1,2,3]') # returns a JE::Object::Array which can be used as
                      # an array ref
    </pre> <p>If $filename and $lineno are specified, they will be used in error messages. $lineno is the number of the first line; it defaults to 1.</p> <p>If an error occurs, &quot;undef&quot; will be returned and $@ will contain the error message. If no error occurs, $@ will be a null string.</p> <p>This is actually just a wrapper around &quot;parse&quot; and the &quot;execute&quot; method of the JE::Code class.</p> <p>If the JavaScript code evaluates to an lvalue, a JE::LValue object will be returned. You can use this like any other return value (e.g., as an array ref if it points to a JS array). In addition, you can use the &quot;set&quot; and &quot;get&quot; methods to set/get the value of the property to which the lvalue refers. (See also JE::LValue.) E.g., this will create a new object named &quot;document&quot;:</p>  <pre>  $j-&gt;eval('this.document')-&gt;set({});
    </pre> <p>Note that I used &quot;this.document&quot; rather than just &quot;document&quot;, since the latter would throw an error if the variable did not exist.</p> </dd> 
<dt>$j-&gt;new_function($name, sub { ... })</dt> 
 
<dt>$j-&gt;new_function(sub { ... })</dt> 
<dd>This creates and returns a new function object. If $name is given, it will become a property of the global object. <p>Use this to make a Perl subroutine accessible from JavaScript.</p> <p>For more ways to create functions, see JE::Object::Function.</p> <p>This is actually a method of JE::Object, so you can use it on any object:</p>  <pre>  $j-&gt;{Math}-&gt;new_function(double =&gt; sub { 2 * shift });
    </pre> </dd> 
<dt>$j-&gt;new_method($name, sub { ... })</dt> 
<dd>This is just like &quot;new_function&quot;, except that, when the function is called, the subroutine's first argument (number 0) will be the object with which the function is called. E.g.:  <pre>  $j-&gt;eval('String.prototype')-&gt;new_method(
          reverse =&gt; sub { scalar reverse shift }
  );
  # ... then later ...
  $j-&gt;eval(q[ 'a string'.reverse() ]); # returns 'gnirts a'
    </pre> </dd> 
<dt>$j-&gt;max_ops</dt> 
 
<dt>$j-&gt;max_ops( $new_value )</dt> 
<dd>Use this to set the maximum number of operations that &quot;eval&quot; (or JE::Code's &quot;execute&quot;) will run before terminating. (You can use this for runaway scripts.) The exact method of counting operations is consistent from one run to another, but is not guaranteed to be consistent between versions of JE. In the current implementation, an operation means an expression or sub-expression, so a simple &quot;return&quot; statement with no arguments is not counted. <p>With no arguments, this method returns the current value.</p> <p>As shorthand, you can pass &quot;max_ops =&gt; $foo&quot; to the constructor.</p> <p>If the number of operations is exceeded, then &quot;eval&quot; will return undef and set $@ to a 'max_ops (xxx) exceeded.</p> </dd> 
<dt>$j-&gt;html_mode</dt> 
 
<dt>$j-&gt;html_mode( $new_value )</dt> 
<dd>Use this to turn on 'HTML mode', in which HTML comment delimiters are treated much like &quot;//&quot;. &quot;new_value&quot; is a boolean. Since this violates ECMAScript, it is off by default. <p>With no arguments, this method returns the current value.</p> <p>As shorthand, you can pass &quot;html_mode =&gt; 1&quot; to the constructor.</p> </dd> 
<dt>$j-&gt;upgrade( @values )</dt> 
<dd>This method upgrades the value or values given to it. See &quot;UPGRADING VALUES&quot; in JE::Types for more detail. <p>If you pass it more than one argument in scalar context, it returns the number of arguments--but that is subject to change, so don't do that.</p> </dd> 
<dt>$j-&gt;undefined</dt> 
<dd>Returns the JavaScript undefined value.</dd> 
<dt>$j-&gt;null</dt> 
<dd>Returns the JavaScript null value.</dd> 
<dt>$j-&gt;true</dt> 
<dd>Returns the JavaScript true value.</dd> 
<dt>$j-&gt;false</dt> 
<dd>Returns the JavaScript false value.</dd> 
<dt>$j-&gt;bind_class( LIST )</dt> 
<dd>(This method can create a potential security hole. Please see &quot;BUGS&quot;, below.)</dd>
</dl> <h3>Synopsis</h3>
<pre> $j-&gt;bind_class(
     package =&gt; 'Net::FTP',
     name    =&gt; 'FTP', # if different from package
     constructor =&gt; 'new', # or sub { Net::FTP-&gt;new(@_) }
     methods =&gt; [ 'login','get','put' ],
     # OR:
     methods =&gt; {
         log_me_in =&gt; 'login', # or sub { shift-&gt;login(@_) }
         chicken_out =&gt; 'quit',
     }
     static_methods =&gt; {
         # etc. etc. etc.
     }
     to_primitive =&gt; \&amp;to_primitive # or a method name
     to_number    =&gt; \&amp;to_number
     to_string    =&gt; \&amp;to_string
     props =&gt; [ 'status' ],
     # OR:
     props =&gt; {
         status =&gt; {
             fetch =&gt; sub { 'this var never changes' }
             store =&gt; sub { system 'say -vHysterical hah hah' }
         },
         # OR:
         status =&gt; \&amp;fetch_store # or method name
     },
     static_props =&gt; { ... }
     hash  =&gt; 1, # Perl obj can be used as a hash
     array =&gt; 1, # or as an array
     # OR (not yet implemented):
     hash  =&gt; 'namedItem', # method name or code ref
     array =&gt; 'item',       # likewise
     # OR (not yet implemented):
     hash =&gt; {
         fetch =&gt; 'namedItem',
         store =&gt; sub { shift-&gt;{+shift} = shift },
     },
     array =&gt; {
         fetch =&gt; 'item',
         store =&gt; sub { shift-&gt;[shift] = shift },
     },
     isa =&gt; 'Object',
     # OR:
     isa =&gt; $j-&gt;{Object}{prototype},
 );
 
 # OR:
 
 $j-&gt;bind_class(
     package =&gt; 'Net::FTP',
     wrapper =&gt; sub { new JE_Proxy_for_Net_FTP @_ }
 );
</pre> <h3>Description</h3>
<p>(Some of this is random order, and probably needs to be rearranged.)</p>
<p>This method binds a Perl class to JavaScript. LIST is a hash-style list of key/value pairs. The keys, listed below, are all optional except for &quot;package&quot; or &quot;name&quot;--you must specify at least one of the two.</p>
<p>Whenever it says you can pass a method name to a particular option, and that method is expected to return a value (i.e., this does not apply to &quot;props =&gt; { property_name =&gt; { store =&gt; 'method' } }&quot;), you may append a colon and a data type (such as ':String') to the method name, to indicate to what JavaScript type to convert the return value. Actually, this is the name of a JS function to which the return value will be passed, so 'String' has to be capitalised. This also means than you can use 'method:eval' to evaluate the return value of 'method' as JavaScript code. One exception to this is that the special string ':null' indicates that Perl's &quot;undef&quot; should become JS's &quot;null&quot;, but other values will be converted the default way. This is useful, for instance, if a method should return an object or &quot;null&quot;, from JavaScript's point of view. This ':' feature does not stop you from using double colons in method names, so you can write 'Package::method:null' if you like, and rest assured that it will split on the last colon. Furthermore, just 'Package::method' will also work. It won't split it at all.</p>
<dl> 
<dt>package</dt> 
<dd>The name of the Perl class. If this is omitted, &quot;name&quot; will be used instead.</dd> 
<dt>name</dt> 
<dd>The name the class will have in JavaScript. This is used by &quot;Object.prototype.toString&quot; and as the name of the constructor. If omitted, &quot;package&quot; will be used.</dd> 
<dt>constructor =&gt; 'method_name'</dt> 
 
<dt>constructor =&gt; sub { ... }</dt> 
<dd>If &quot;constructor&quot; is given a string, the constructor will treat it as the name of a class method of &quot;package&quot;. <p>If it is a coderef, it will be used as the constructor.</p> <p>If this is omitted, the constructor will raise an error when called. If there is already a constructor with the same name, however, it will be left as it is (though methods will still be added to its prototype object). This allows two Perl classes to be bound to a single JavaScript class:</p>  <pre> $j-&gt;bind_class( name =&gt; 'Foo', package =&gt; 'Class::One', methods =&gt; ... );
 $j-&gt;bind_class( name =&gt; 'Foo', package =&gt; 'Class::Two' );
    </pre> </dd> 
<dt>methods =&gt; [ ... ]</dt> 
 
<dt>methods =&gt; { ... }</dt> 
<dd>If an array ref is supplied, the named methods will be bound to JavaScript functions of the same names. <p>If a hash ref is used, the keys will be the names of the methods from JavaScript's point of view. The values can be either the names of the Perl methods, or code references.</p> </dd> 
<dt>static_methods</dt> 
<dd>Like &quot;methods&quot; but they will become methods of the constructor itself, not of its &quot;prototype&quot; property.</dd> 
<dt>to_primitive =&gt; sub { ... }</dt> 
 
<dt>to_primitive =&gt; 'method_name'</dt> 
<dd>When the object is converted to a primitive value in JavaScript, this coderef or method will be called. The first argument passed will, of course, be the object. The second argument will be the hint ('number' or 'string') or will be omitted. <p>If to_primitive is omitted, the usual valueOf and toString methods will be tried as with built-in JS objects, if the object does not have overloaded string/boolean/number conversions. If the object has even one of those three, then conversion to a primitive will be the same as in Perl.</p> <p>If &quot;to_primitive =&gt; undef&quot; is specified, primitivisation without a hint (which happens with &quot;&lt;&quot; and &quot;==&quot;) will throw a TypeError.</p> </dd> 
<dt>to_number</dt> 
<dd>If this is omitted, &quot;to_primitive($obj, 'number')&quot; will be used. If set to undef, a TypeError will be thrown whenever the object is numified.</dd> 
<dt>to_string</dt> 
<dd>If this is omitted, &quot;to_primitive($obj, 'string')&quot; will be used. If set to undef, a TypeError will be thrown whenever the object is strung.</dd> 
<dt>props =&gt; [ ... ]</dt> 
 
<dt>props =&gt; { ... }</dt> 
<dd>Use this to add properties that will trigger the provided methods or subroutines when accessed. These property definitions can also be inherited by subclasses, as long as, when the subclass is registered with &quot;bind_class&quot;, the superclass is specified as a string (via &quot;isa&quot;, below). <p>If this is an array ref, its elements will be the names of the properties. When a property is retrieved, a method of the same name is called. When a property is set, the same method is called, with the new value as the argument.</p> <p>If a hash ref is given, for each element, if the value is a simple scalar, the property named by the key will trigger the method named by the value. If the value is a coderef, it will be called with the object as its argument when the variable is read, and with the object and the new value as its two arguments when the variable is set. If the value is a hash ref, the &quot;fetch&quot; and &quot;store&quot; keys will be expected to be either coderefs or method names. If only &quot;fetch&quot; is given, the property will be read-only. If only &quot;store&quot; is given, the property will be write-only and will appear undefined when accessed. (If neither is given, it will be a read-only undefined property--really useful.)</p> </dd> 
<dt>static_props</dt> 
<dd>Like &quot;props&quot; but they will become properties of the constructor itself, not of its &quot;prototype&quot; property.</dd> 
<dt>hash</dt> 
<dd>If this option is present, then this indicates that the Perl object can be used as a hash. An attempt to access a property not defined by &quot;props&quot; or &quot;methods&quot; will result in the retrieval of a hash element instead (unless the property name is a number and &quot;array&quot; is specified as well). <p>The value you give this option should be one of the strings '1-way' and '2-way' (also 1 and 2 for short).</p> <p>If you specify '1-way', only properties corresponding to existing hash elements will be linked to those elements; properties added to the object from JavaScript will be JavaScript's own, and will not affect the wrapped object. (Consider how node lists and collections work in web browsers.)</p> <p>If you specify '2-way', an attempt to create a property in JavaScript will be reflected in the underlying object.</p> <p><b>To do:</b> Make this accept '1-way:String', etc.</p> </dd> 
<dt>array</dt> 
<dd>This is just like &quot;hash&quot;, but for arrays. This will also create a property named 'length'. <p><b>To do:</b> Make this accept '1-way:String', etc.</p> </dd> 
<dt>unwrap =&gt; 1</dt> 
<dd>If you specify this and it's true, objects passed as arguments to the methods or code refs specified above are 'unwrapped' if they are proxies for Perl objects (see below). And null and undefined are converted to &quot;undef&quot;. <p>This is experimental right now. I might actually make this the default. Maybe this should provide more options for fine-tuning, or maybe what is currently the default behaviour should be removed. If anyone has any opinions on this, please e-mail the author.</p> </dd> 
<dt>isa =&gt; 'ClassName'</dt> 
 
<dt>isa =&gt; $prototype_object</dt> 
<dd>(Maybe this should be renamed 'super'.) <p>The name of the superclass. 'Object' is the default. To make this new class's prototype object have no prototype, specify &quot;undef&quot;. Instead of specifying the name of the superclass, you can provide the superclass's prototype object.</p> <p>If you specify a name, a constructor function by that name must already exist, or an exception will be thrown. (I supposed I could make JE smart enough to defer retrieving the prototype object until the superclass is registered. Well, maybe later.)</p> </dd> 
<dt>wrapper =&gt; sub { ... }</dt> 
<dd>If &quot;wrapper&quot; is specified, all other arguments will be ignored except for &quot;package&quot; (or &quot;name&quot; if &quot;package&quot; is not present). <p>When an object of the Perl class in question is 'upgraded,' this subroutine will be called with the global object as its first argument and the object to be 'wrapped' as the second. The subroutine is expected to return an object compatible with the interface described in JE::Types.</p> <p>If &quot;wrapper&quot; is supplied, no constructor will be created.</p> </dd>
</dl>
<p>After a class has been bound, objects of the Perl class will, when passed to JavaScript (or the &quot;upgrade&quot; method), appear as instances of the corresponding JS class. Actually, they are 'wrapped up' in a proxy object (a JE::Object::Proxy object), that provides the interface that JS operators require (see JE::Types). If the object is passed back to Perl, it is the <i>proxy,</i> not the original object that is returned. The proxy's &quot;value&quot; method will return the original object. <i>But,</i> if the &quot;unwrap&quot; option above is used when a class is bound, the original Perl object will be passed to any methods or properties belonging to that class. <b>This behaviour is still</b> <b>subject to change.</b> See &quot;unwrap&quot;, above.</p>
<p>Note that, if you pass a Perl object to JavaScript before binding its class, JavaScript's reference to it (if any) will remain as it is, and will not be wrapped up inside a proxy object.</p>
<p>To use Perl's overloading within JavaScript, well...er, you don't have to do anything. If the object has &quot;&quot;, &quot;0+&quot; or &quot;bool&quot; overloading, that will automatically be detected and used.</p>
<dl> 
<dt>$j-&gt;new_parser</dt> 
<dd>This returns a parser object (see JE::Parser) which allows you to customise the way statements are parsed and executed (only partially implemented).</dd> 
<dt>$j-&gt;prototype_for( $class_name )</dt> 
 
<dt>$j-&gt;prototype_for( $class_name, $new_val )</dt> 
<dd>Mostly for internal use, this method is used to store/retrieve the prototype objects used by JS's built-in data types. The class name should be 'String', 'Number', etc., but you can actually store anything you like in here. :-)</dd>
</dl> <h2>TAINTING</h2>
<p>If a piece of JS code is tainted, you can still run it, but any strings or numbers returned, assigned or passed as arguments by the tainted code will be tainted (even if it did not originated from within the code). E.g.,</p>

<pre>  use Taint::Util;
  taint($code = &quot;String.length&quot;);
  $foo = 0 + new JE  -&gt;eval($code);  # $foo is now tainted
</pre>
<p>This does not apply to string or number <i>objects</i>, but, if the code created the object, then its internal value <i>will</i> be tainted, because it created the object by passing a simple string or number argument to a constructor.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Apart from items listed under &quot;BUGS&quot;, below, JE follows the ECMAScript v3 specification. There are cases in which ECMAScript leaves the precise semantics to the discretion of the implementation. Here is the behaviour in such cases:</p>
<ul> <li>The global &quot;parseInt&quot; can interpret its first argument either as decimal or octal if it begins with a 0 not followed by 'x', and the second argument is omitted. JE uses decimal.</li> <li>Array.prototype.toLocaleString uses ',' as the separator.</li>
</ul>
<p>The spec. states that, whenever it (the spec.), say to throw a SyntaxError, an implementation may provide other behaviour instead. Here are some instances of this:</p>
<ul> <li>&quot;return&quot; may be used outside a function. It's like an 'exit' statement, but it can return a value:  <pre>  var thing = eval('return &quot;foo&quot;; this = statement(is,not) + executed')
    </pre> </li> <li>&quot;break&quot; and &quot;continue&quot; may be used outside of loops. In which case they act like &quot;return&quot; without arguments.</li> <li>Reserved words (except &quot;case&quot; and &quot;break&quot;) can be used as identifiers when there is no ambiguity.</li> <li>Regular expression syntax that is not valid ECMAScript in general follows Perl's behaviour. (See JE::Object::RegExp for the exceptions.)</li>
</ul>
<p>JE also supports the &quot;escape&quot; and &quot;unescape&quot; global functions (not part of ECMAScript proper, but in the appendix).</p> <h2>BUGS</h2>
<p>To report bugs, please e-mail the author.</p> <h3>Bona Fide Bugs</h3>
<ul> <li>&quot;bind_class&quot; has a security hole: An object method’s corresponding Function object can be applied to any Perl object or class from within JS. (E.g., if you have allowed a Foo object's &quot;wibbleton&quot; method to be called from JS, then a Bar object's method of the same name can be, too.) <p>Fixing this is a bit complicated. If anyone would like to help, please let me know. (The problem is that the same code would be repeated a dozen times in &quot;bind_class&quot;'s closures--a maintenance nightmare likely to result in more security bugs. Is there any way to eliminate all those closures?)</p> </li> <li>The JE::Scope class, which has an &quot;AUTOLOAD&quot; sub that delegates methods to the global object, does not yet implement the &quot;can&quot; method, so if you call $scope-&gt;can('to_string') you will get a false return value, even though scope objects <i>can</i> &quot;to_string&quot;.</li> <li>&quot;hasOwnProperty&quot; does not work properly with arrays and arguments objects.</li> <li>Sometimes line numbers reported in error messages are off. E.g., in the following code--  <pre>  foo(
      (4))
    </pre> <p>--, if &quot;foo&quot; is not a function, line 2 will be reported instead of line 1.</p> </li> <li>Currently, [:blahblahblah:]-style character classes don’t work if followed by a character class escape (\s, \d, etc.) within the class. &quot;/[[:alpha:]\d]/&quot; is interpreted as &quot;/[\[:alph]\d\]/&quot;.</li> <li>If, in perl 5.8.x, you call the &quot;value&quot; method of a JE::Object that has a custom fetch subroutine for one of its enumerable properties that throws an exception, you'll get an 'Attempt to free unreferenced scalar' warning.</li> <li>On Solaris in perl 5.10.0, the Date class can cause an 'Out of memory' error which I find totally inexplicable. Patches welcome. (I don't have Solaris, so I can't experiment with it.)</li> <li>Case-tolerant regular expressions allow a single character to match multiple characters, and vice versa, in those cases where a character's uppercase equivalent is more than one character; e.g., &quot;/ss/&quot; can match the double S ligature. This is contrary to the ECMAScript spec. See the source code of JE::Object::RegExp for more details.</li> <li>Currently any assignment that causes an error will result in the 'Cannot assign to a non-lvalue' error message, even if it was for a different cause. For instance, a custom &quot;fetch&quot; routine might die.</li> <li>The parser doesn’t currently support Unicode escape sequences in a regular expression literal’s flags. It currently passes them through verbatim to the RegExp constructor, which then croaks.</li> <li>Under perl 5.8.8, the following produces a double free; something I need to look into:  <pre>  &quot;&quot;.new JE  -&gt;eval(q| Function('foo','return[a]')() | )
    </pre> </li> <li>The &quot;var&quot; statement currently evaluates the rhs before the lhs, which is wrong. This affects the following, which should return 5, but returns undefined:  <pre>  with(o={x:1})var x = (delete x,5); return o.x
    </pre> </li> <li>Currently if a try-(catch)-finally statement’s &quot;try&quot; and &quot;catch&quot; blocks don't return anything, the return value is taken from the &quot;finally&quot; block. This is incorrect. There should be no return value. In other words, this should return 3:  <pre>  eval(' 3; try{}finally{5} ')
    </pre> </li> <li>Compound assignment operators (+=, etc.) currently get the value of the rhs first, which is wrong. The following should produce &quot;1b&quot;, but gives &quot;2b&quot;:  <pre>  a = 1;  a += (a=2,&quot;b&quot;)
    </pre> </li> <li>Serialisation of RegExp objects with Data::Dump::Streamer is currently broken (and has been since 0.022).</li>
</ul> <h3>Limitations</h3>
<ul> <li>JE is not necessarily IEEE 754-compliant. It depends on the OS. For this reason the Number.MIN_VALUE and Number.MAX_VALUE properties may not have the same values as ECMAScript, and sometimes rounding (via &quot;toPrecision&quot;, etc.) goes the wrong way.</li> <li>A Perl subroutine called from JavaScript can sneak past a &quot;finally&quot; block and avoid triggering it:  <pre>  $j = new JE;
  $j-&gt;new_function(outta_here =&gt; sub { last outta });
  outta: {
      $j-&gt;eval('
          try { x = 1; outta_here() }
          finally { x = 2 }
      ');
  }
  print $j-&gt;{x}, &quot;\n&quot;;
    </pre> </li> <li>NaN and Infinity do not work properly on some Windows compilers. 32-bit ActivePerl seems not to work, but I have been told 64-bit is OK. Strawberry Perl works fine, which is what most people are using.</li>
</ul> <h3>Incompatibilities with ECMAScript...</h3>
<p>...that are probably due to typos in the spec.</p>
<ul> <li>In a try-catch-finally statement, if the 'try' block throws an error and the 'catch' and 'finally' blocks exit normally--i.e., not as a result of throw/return/continue/break--, the error originally thrown within the 'try' block is supposed to be propagated, according to the spec. JE does not re-throw the error. (This is consistent with other ECMAScript implementations.) <p>I believe there is a typo in the spec. in clause 12.14, in the '<i>TryStatement</i> : <b>try</b> <i>Block Catch Finally</i>' algorithm. Step 5 should probably read 'Let <i>C</i> = <b>Result</b>(4),' rather than 'If <b>Result</b>(4).type is not <b>normal</b>, Let <i>C</i> = <b>Result</b>(4).'</p> </li> <li>If the expression between the two colons in a &quot;for(;;)&quot; loop header is omitted, the expression before the first colon is not supposed to be evaluated. JE does evaluate it, regardless of whether the expression between the two colons is present. <p>I think this is also a typo in the spec. In the first algorithm in clause 12.6.3, step 1 should probably read 'If <i>ExpressionNoIn</i> is not present, go to step 4,' rather than 'If the first <i>Expression</i> is not present, go to step 4.'</p> </li> <li>The &quot;setTime&quot; method of a Date object does what one would expect (it sets the number of milliseconds stored in the Date object and returns that number). According to the obfuscated definition in the ECMAScript specification, it should always set it to NaN and return NaN. <p>I think I've found <i>yet another</i> typo in the spec. In clause 15.9.5.27, '<b>Result</b>(1)' and and '<b>Result</b>(2)' are probably supposed to be '<b>Result</b>(2)' and '<b><a href="/docs/linux/man/3-result/">Result</a></b>(3)', respectively.</p> </li>
</ul> <h2>PREREQUISITES</h2>
<p>perl 5.8.4 or higher</p>
<p>Scalar::Util 1.14 or higher</p>
<p>Exporter 5.57 or higher</p>
<p>Tie::RefHash::Weak, for perl versions earlier than 5.9.4</p>
<p>The TimeDate distribution (more precisely, Time::Zone and Date::Parse)</p>
<p>Encode 2.08 or higher</p>
<p><b>Note:</b> JE will probably end up with Unicode::Collate in the list of dependencies.</p> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2007-14 Father Chrysostomos &lt;sprout [at] cpan [dot] org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as perl.</p>
<p>Some of the code was derived from Data::Float, which is copyrighted (C) 2006, 2007, 2008 by Andrew Main (Zefram).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some of the</p>
<p>Thanks to Max Maischein, Kevin Cameron, Chia-liang Kao and Damyan Ivanov for their contributions,</p>
<p>to Andy Armstrong, Yair Lenga, Alex Robinson, Christian Forster, Imre Rad, Craig Mackenna and Toby Inkster for their suggestions,</p>
<p>and to the CPAN Testers for their helpful reports.</p> <h2>SEE ALSO</h2>
<p>The other JE man pages, especially the following (the rest are listed on the JE::Types page):</p>
<dl> 
<dt>JE::Destroyer</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Object::Function</dt> 
 
<dt>JE::LValue</dt> 
 
<dt>JE::Scope</dt> 
 
<dt>JE::Code</dt> 
 
<dt>JE::Parser</dt> 

</dl>
<p><i>ECMAScript Language Specification</i> (ECMA-262)</p>

<p>&lt;http://www.ecma-international.org/publications/files/ecma-st/ECMA-262.pdf&gt;</p>
<p>JavaScript.pm, JavaScript::SpiderMonkey and JavaScript::Lite--all interfaces to Mozilla's open-source SpiderMonkey JavaScript engine.</p>
<p>JavaScript::V8</p>
<p>WWW::Mechanize::Plugin::JavaScript</p>
