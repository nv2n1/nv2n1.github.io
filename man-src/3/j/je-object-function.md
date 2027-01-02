---
title: "JE::Object::Function(3)"
name: "je-object-function"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-object-function/"
description: "JE::Object::Function – JavaScript function class"
---

<p>JE::Object::Function – JavaScript function class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::Object::Function;
  # simple constructors:
  $f = new JE::Object::Function $scope, @argnames, $function;
  $f = new JE::Object::Function $scope, $function;
  # constructor that lets you do anything:
  $f = new JE::Object::Function {
          name             =&gt; $name,
          scope            =&gt; $scope,
          length           =&gt; $number_of_args,
          argnames         =&gt; [ @argnames ],
          function         =&gt; $function,
          function_args    =&gt; [ $arglist ],
          constructor      =&gt; sub { ... },
          constructor_args =&gt; [ $arglist ],
          downgrade        =&gt; 0,
  };
  $f-&gt;(@args);
  $f-&gt;call_with($obj, @args);</code></pre><h2>DESCRIPTION</h2>
<p>All JavaScript functions are instances of this class. If you want to call a JavaScript function from Perl, just treat is as a coderef (&quot;$f-&gt;()&quot;) or use the &quot;call_with&quot; method (&quot;$f-&gt;call_with($obj, @args)&quot;) if you want to specify the invocant (the 'this' value).</p> <h2>OBJECT CREATION</h2>
<dl> 
<dt>new</dt> 
<dd>Creates and returns a new function (see the next few items for its usage). The new function will have a &quot;prototype&quot; property that is an object with a &quot;constructor&quot; property that refers to the function itself. <p>The return value of the function will be upgraded if necessary (see UPGRADING VALUES in the JE::Types man page), which is why &quot;new&quot; <i>has</i> to be given a reference to the global object or the scope chain. (But see also &quot;new_function&quot; in JE and &quot;new_method&quot; in JE.)</p> <p>A function written in Perl can return an lvalue if it wants to. Use &quot;new JE::LValue($object, 'property name')&quot; to create it. To create an lvalue that refers to a variable visible within the function's scope, use &quot;$scope-&gt;var('varname')&quot; (this assumes that you have shifted the scope object off @_ and called it $scope; you also need to call &quot;new&quot; with hashref syntax and specify the &quot;function_args&quot; [see below]).</p> </dd> 
<dt>new JE::Object::Function $scope_or_global, @argnames, $function;</dt> 
 
<dt>new JE::Object::Function $scope_or_global, $function;</dt> 
<dd>$scope_or_global is one of the following:  <pre>  - a global (JE) object
  - a scope chain (JE::Scope) object
    </pre> <p>@argnames is a list of argument names, that JavaScript functions use to access the arguments.</p> <p>$function is one of</p>  <pre>  - a string containing the body of the function (JavaScript code)
  - a JE::Code object
  - a coderef
    </pre> </dd> 
<dt>new JE::Object::Function { ... };</dt> 
<dd>This is the big fancy way of creating a function that lets you do anything. The elements of the hash ref passed to &quot;new&quot; are as follows (they are all optional, except for &quot;scope&quot;):</dd>
</dl> <dl> 
<dt>name</dt> 
<dd>The name of the function. This is used only by &quot;toString&quot;.</dd> 
<dt>scope</dt> 
<dd>A global object or scope chain object.</dd> 
<dt>length</dt> 
<dd>The number of arguments expected. If this is omitted, the number of elements of &quot;argnames&quot; will be used. If that is omitted, 0 will be used. Note that this does not cause the argument list to be checked. It only provides the &quot;length&quot; property (and possibly, later, an &quot;arity&quot; property) for inquisitive scripts to look at.</dd> 
<dt>argnames</dt> 
<dd>An array ref containing the variable names that a JS function uses to access the arguments.</dd> 
<dt>function</dt> 
<dd>A coderef, string of JS code or JE::Code object (the body of the function). <p>This will be run when the function is called from JavaScript without the &quot;new&quot; keyword, or from Perl via the &quot;call&quot; method.</p> </dd> 
<dt>function_args</dt> 
<dd>This only applies when &quot;function&quot; is a code ref. &quot;function_args&quot; is an array ref, the elements being strings that indicated what arguments should be passed to the Perl subroutine. The strings, and what they mean, are as follows:  <pre>  self    the function object itself
  scope   the scope chain
  global  the global object
  this    the invocant
  args    the arguments passed to the function (as individual
          arguments)
  [args]  the arguments passed to the function (as an array ref)
    </pre> <p>If &quot;function_args&quot; is omitted, 'args' will be assumed.</p> </dd> 
<dt>constructor</dt> 
<dd>A code ref that creates and initialises a new object. This is called when the &quot;new&quot; keyword is used in JavaScript, or when the &quot;construct&quot; method is used in Perl. <p>If this is omitted, when &quot;new&quot; or &quot;construct&quot; is used, a new empty object will be created and passed to the sub specified under &quot;function&quot; as its 'this' value. The return value of the sub will be returned <i>if</i> it is an object; the (possibly modified) object originally passed to the function will be returned otherwise.</p> </dd> 
<dt>constructor_args</dt> 
<dd>Like &quot;function_args&quot;, but the 'this' string does not apply. If &quot;constructor_args&quot; is omitted, the arg list will be set to &quot;[ qw( scope args ) ]&quot; (<b>this might change</b>). <p>This is completely ignored if &quot;constructor&quot; is omitted.</p> </dd> 
<dt>downgrade (not yet implemented)</dt> 
<dd>This applies only when &quot;function&quot; or &quot;constructor&quot; is a code ref. This is a boolean indicating whether the arguments to the function should have their &quot;value&quot; methods called automatically.; i.e., as though &quot;map $_-&gt;value, @args&quot; were used instead of @args.</dd> 
<dt>no_proto</dt> 
<dd>If this is set to true, the returned function will have no &quot;prototype&quot; property.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>new JE::Object::Function</dt> 
<dd>See &quot;OBJECT CREATION&quot;.</dd> 
<dt>call_with ( $obj, @args )</dt> 
<dd>Calls a function with the given arguments. The $obj becomes the function's invocant. This method is intended for general use from the Perl side. The arguments (including $obj) are automatically upgraded.</dd> 
<dt>call ( @args )</dt> 
<dd>This method, intended mainly for internal use, calls a function with the given arguments, without upgrading them. The invocant (the 'this' value) will be the global object. This is just a wrapper around &quot;apply&quot;. <p>This method is very badly named and will probably be renamed in a future version. Does anyone have any suggestions?</p> </dd> 
<dt>construct</dt> 
<dd>This method, likewise intended mainly for internal use, calls the constructor, if this function has one (functions written in JS don't have this). Otherwise, an object will be created and passed to the function as its invocant. The return value of the function will be discarded, and the object (possibly modified) will be returned instead.</dd> 
<dt>apply ( $obj, @args )</dt> 
<dd>This method, intended mainly for internal use just like the two above, calls the function with $obj as the invocant and @args as the args. No upgrading occurs. <p>This method is very badly named and will probably be renamed in a future version. Does anyone have any suggestions?</p> </dd> 
<dt>typeof</dt> 
<dd>This returns the string 'function'.</dd> 
<dt>class</dt> 
<dd>This returns the string 'Function'.</dd> 
<dt>value</dt> 
<dd>Not yet implemented.</dd>
</dl> <h2>OVERLOADING</h2>
<p>You can use a JE::Object::Function as a coderef. The sub returned simply invokes the &quot;call&quot; method, so the following are equivalent:</p>

<pre>  $function-&gt;call( $function-&gt;global-&gt;upgrade(@args) )
  $function-&gt;(@args)
</pre>
<p>The stringification, numification, boolification, and hash dereference ops are also overloaded. See JE::Object, which this class inherits from.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Object</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Scope</dt> 
 
<dt>JE::LValue</dt> 

</dl>
