---
title: "Devel::OverloadInfo(3)"
name: "devel-overloadinfo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-overloadinfo/"
description: "Devel::OverloadInfo – introspect overloaded operators"
---

<p>Devel::OverloadInfo – introspect overloaded operators</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>DESCRIPTION</h2>
<p>Devel::OverloadInfo returns information about overloaded operators for a given class (or object), including where in the inheritance hierarchy the overloads are declared and where the code implementing them is.</p> <h2>FUNCTIONS</h2> <h3>is_overloaded</h3>
<pre>   if (is_overloaded($class_or_object)) { ... }
</pre>
<p>Returns a boolean indicating whether the given class or object has any overloading declared. Note that a bare &quot;use overload;&quot; with no actual operators counts as being overloaded.</p>
<p>Equivalent to <b>overload::Overloaded()</b>, but doesn't trigger various bugs associated with it in versions of perl before 5.16.</p> <h3>overload_op_info</h3>
<pre>    my $info = overload_op_info($class_or_object, $op);
</pre>
<p>Returns a hash reference with information about the specified overloaded operator of the named class or blessed object.</p>
<p>Returns &quot;undef&quot; if the operator is not overloaded.</p>
<p>See &quot;Overloadable Operations&quot; in overload for the available operators.</p>
<p>The keys in the returned hash are as follows:</p>
<dl> 
<dt>class</dt> 
<dd>The name of the class in which the operator overloading was declared.</dd> 
<dt>code</dt> 
<dd>A reference to the function implementing the overloaded operator.</dd> 
<dt>code_name</dt> 
<dd>The fully qualified name of the function implementing the overloaded operator.</dd> 
<dt>method_name (optional)</dt> 
<dd>The name of the method implementing the overloaded operator, if the overloading was specified as a named method, e.g. &quot;use overload $op =&gt; 'method';&quot;.</dd> 
<dt>code_class (optional)</dt> 
<dd>The name of the class in which the method specified by &quot;method_name&quot; was found.</dd> 
<dt>value (optional)</dt> 
<dd>For the special &quot;fallback&quot; key, the value it was given in &quot;class&quot;.</dd>
</dl> <h3>overload_info</h3>
<pre>    my $info = overload_info($class_or_object);
</pre>
<p>Returns a hash reference with information about all the overloaded operators of specified class name or blessed object. The keys are the overloaded operators, as specified in %overload::ops (see &quot;Overloadable Operations&quot; in overload), and the values are the hashes returned by &quot;overload_op_info&quot;.</p> <h2>CAVEATS</h2>
<p>Whether the &quot;fallback&quot; key exists when it has its default value of &quot;undef&quot; varies between perl versions: Before 5.18 it's there, in later versions it's not.</p> <h2>AUTHOR</h2>
<p>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Dagfinn Ilmari Mannsåker.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
