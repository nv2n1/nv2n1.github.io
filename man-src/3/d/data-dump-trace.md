---
title: "Data::Dump::Trace(3)"
name: "data-dump-trace"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dump-trace/"
description: "Data::Dump::Trace – Helpers to trace function and method calls"
---

<p>Data::Dump::Trace – Helpers to trace function and method calls</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Dump::Trace qw(autowrap mcall);
  autowrap("LWP::UserAgent" =&gt; "ua", "HTTP::Response" =&gt; "res");
  use LWP::UserAgent;
  $ua = mcall(LWP::UserAgent =&gt; "new");      # instead of LWP::UserAgent-&gt;new;
  $ua-&gt;get("http://www.example.com")-&gt;dump;</code></pre><h2>DESCRIPTION</h2>
<p>The following functions are provided:</p>
<dl> 
<dt>autowrap( $class )</dt> 
<dd></dd> 
<dt>autowrap( $class =&gt; $prefix )</dt> 
<dd></dd> 
<dt>autowrap( $class1 =&gt; $prefix1, $class2 =&gt; $prefix2, ... )</dt> 
<dd></dd> 
<dt>autowrap( $class1 =&gt; \%info1, $class2 =&gt; \%info2, ... )</dt> 
<dd>Register classes whose objects are automatically wrapped when returned by one of the call functions below. If $prefix is provided it will be used as to name the objects. <p>Alternative is to pass an %info hash for each class. The recognized keys are:</p> </dd>
</dl> <dl> 
<dt>prefix =&gt; $string</dt> 
<dd>The prefix string used to name objects of this type.</dd> 
<dt>proto =&gt; \%hash</dt> 
<dd>A hash of prototypes to use for the methods when an object is wrapped.</dd>
</dl> 
<dl> 
<dt>wrap( name =&gt; $str, func =&gt; \&amp;func, proto =&gt; $proto )</dt> 
<dd></dd> 
<dt>wrap( name =&gt; $str, obj =&gt; $obj, proto =&gt; \%hash )</dt> 
<dd>Returns a wrapped function or object. When a wrapped function is invoked then a trace is printed after the underlying function has returned. When a method on a wrapped object is invoked then a trace is printed after the methods on the underlying objects has returned. <p>See &quot;Prototypes&quot; for description of the &quot;proto&quot; argument.</p> </dd> 
<dt>call( $name, \&amp;func, $proto, @ARGS )</dt> 
<dd>Calls the given function with the given arguments. The trace will use $name as the name of the function. <p>See &quot;Prototypes&quot; for description of the $proto argument.</p> </dd> 
<dt>mcall( $class, $method, $proto, @ARGS )</dt> 
<dd></dd> 
<dt>mcall( $object, $method, $proto, @ARGS )</dt> 
<dd>Calls the given method with the given arguments. <p>See &quot;Prototypes&quot; for description of the $proto argument.</p> </dd> 
<dt>trace( $symbol, $prototype )</dt> 
<dd>Replaces the function given by $symbol with a wrapped function.</dd>
</dl> <h3>Prototypes</h3>
<p><b>Note: The prototype string syntax described here is experimental and</b> <b>likely to change in revisions of this interface</b>.</p>
<p>The $proto argument to <b>call()</b> and <b>mcall()</b> can optionally provide a prototype for the function call. This give the tracer hints about how to best format the argument lists and if there are <i>in/out</i> or <i>out</i> arguments. The general form for the prototype string is:</p>

<pre>   &lt;arguments&gt; = &lt;return_value&gt;
</pre>
<p>The default prototype is &quot;@ = @&quot;; list of values as input and list of values as output.</p>
<p>The value '%' can be used for both arguments and return value to say that key/value pair style lists are used.</p>
<p>Alternatively, individual positional arguments can be listed each represented by a letter:</p>
<dl> 
<dt>&quot;i&quot;</dt> 
<dd>input argument</dd> 
<dt>&quot;o&quot;</dt> 
<dd>output argument</dd> 
<dt>&quot;O&quot;</dt> 
<dd>both input and output argument</dd>
</dl>
<p>If the return value prototype has &quot;!&quot; appended, then it signals that this function sets errno ($!) when it returns a false value. The trace will display the current value of errno in that case.</p>
<p>If the return value prototype looks like a variable name (with &quot;$&quot; prefix), and the function returns a blessed object, then the variable name will be used as prefix and the returned object automatically traced.</p> <h2>SEE ALSO</h2>
<p>Data::Dump</p>
