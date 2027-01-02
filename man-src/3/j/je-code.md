---
title: "JE::Code(3)"
name: "je-code"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-code/"
description: "JE::Code – ECMAScript parser and code executor for JE"
---

<p>JE::Code – ECMAScript parser and code executor for JE</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  $j = new JE;
  $code = $j-&gt;compile('1+1'); # returns a JE::Code object
  $code-&gt;execute;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$code-&gt;execute($this, $scope, $code_type);</dt> 
<dd>The &quot;execute&quot; method of a parse tree executes it. All the arguments are optional. <p>The first argument will be the 'this' value of the execution context. The global object will be used if it is omitted or undef.</p> <p>The second argument is the scope chain. A scope chain containing just the global object will be used if it is omitted or undef.</p> <p>The third arg indicates the type of code. <b>0</b> or <b>undef</b> indicates global code. <b>1</b> means eval code (code called by <i>JavaScript's</i> &quot;eval&quot; function, which has nothing to do with JE's &quot;eval&quot; method, which runs global code). Variables created with &quot;var&quot; and function declarations inside eval code can be deleted, whereas such variables in global or function code cannot. A value of <b>2</b> means function code, which requires an explicit &quot;return&quot; statement for a value to be returned.</p> <p>If an error occurs, &quot;undef&quot; will be returned and $@ will contain the error message. If no error occurs, $@ will be a null string.</p> </dd> 
<dt>$code-&gt;set_global( $thing )</dt> 
<dd>You can transfer a JE::Code object to another JavaScript environment by setting the global object this way. You can also set it to &quot;undef&quot;, if, for instance, you want to serialise the compiled code without serialising the entire JS environment. If you do that, you'll need to set the global object again before you can use the code object.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>JE::Code::add_line_number($message, $code_object, $position)</dt> 
<dd><b>WARNING:</b> The parameter list is still subject to change. <p>This routine append a string such as 'at file, line 76.' to the error message passed to it, unless it ends with a line break already.</p> <p>$code_object is a code object as returned by JE's or JE::Parser's &quot;parse&quot; method. If it is omitted, the current value of $JE::Code::code will be used (this is set while JS code is running). If $JE::Code::code turns out to be undefined, then $message will be returned unchanged (<b>this is subject to change</b>; later I might make it use Carp to add a Perl file and line number).</p> <p>$position is the position within the source code, which will be used to determine the line number. If this is omitted, $JE::Code::pos will be used.</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>&quot;add_line_number&quot; can optionally be exported.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 

</dl>
