---
title: "Class::MethodMaker::scalar(3)"
name: "class-methodmaker-scalar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-methodmaker-scalar/"
description: "Class::Method::scalar – Create methods for handling a scalar value."
---

<p>Class::Method::scalar – Create methods for handling a scalar value.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MethodMaker
    [ scalar =&gt; [qw/ a -static s /]];
  sub new {
    my $class = shift;
    bless {}, $class;
  }
  package main;
  my $m = MyClass-&gt;new;
  my $a, $x;
  $a = $m-&gt;a;       # *undef*
  $x = $m-&gt;a_isset; # false
  $a = $m-&gt;a(1);    # 1
  $m-&gt;a(3);
  $x = $m-&gt;a_isset; # true
  $a = $m-&gt;a;       # 3
  $a = $m-&gt;a(5);     # 5;
  $m-&gt;a_reset;
  $x = $m-&gt;a_isset; # false</code></pre><h2>DESCRIPTION</h2>
<p>Creates methods to handle array values in an object. For a component named &quot;x&quot;, by default creates methods &quot;x&quot;, &quot;x_reset&quot;, &quot;x_isset&quot;, &quot;x_clear&quot;.</p>
<p>Methods available are:</p>
<p><i>&quot;*&quot;</i><i></i></p>

<pre>  $m-&gt;a(3);
  $a = $m-&gt;a;       # 3
  $a = $m-&gt;a(5);     # 5;
</pre>
<p><i>Created by default</i>. If an argument is provided, the component is set to that value. The method returns the value of the component (after assignment to a provided value, if appropriate).</p>
<p><i>*_reset</i><i></i></p>

<pre>  $m-&gt;a_reset;
</pre>
<p><i>Created by default</i>. Resets the component back to its default. Normally, this means that *_isset will return false, and &quot;*&quot; will return undef. If &quot;-default&quot; is in effect, then the component will be set to the default value, and *_isset will return true. If &quot;-default_ctor&quot; is in effect, then the default subr will be invoked, and its return value used to set the value of the component, and *_isset will return true.</p>
<p><b>Advanced Note</b>: actually, defaults are assigned as needed: typically, the next time a the value of a component is read.</p>
<p><i>*_isset</i><i></i></p>

<pre>  print $m-&gt;a_isset ? &quot;true&quot; : &quot;false&quot;;
</pre>
<p><i>Created by default</i>. Whether the component is currently set. This is different from being defined; initially, the component is not set (and if read, will return undef); it can be set to undef (which is a set value, which also returns undef). Having been set, the only way to unset the component is with &lt;*_reset&gt;.</p>
<p>If a default value is in effect, then &lt;*_isset&gt; will always return true.</p>
<p><i>*_clear</i><i></i></p>

<pre>  $m-&gt;a(5);
  $a = $m-&gt;a;       # 5
  $x = $m-&gt;a_isset; # true
  $m-&gt;a_clear;
  $a = $m-&gt;a;       # *undef*
  $x = $m-&gt;a_isset; # true
</pre>
<p><i>Created by default</i>. A shorthand for setting to undef. Note that the component will be set to undef, not reset, so *_isset will return true.</p>
<p><i>*_get</i><i></i></p>

<pre>  package MyClass;
  use Class::MethodMaker
    [ scalar =&gt; [{'*_get' =&gt; '*_get'}, 'a'],
      new    =&gt; new, ];
  package main;
  my $m = MyClass-&gt;new;
  $m-&gt;a(3);
  $a = $m-&gt;a_get;     # 3
  $a = $m-&gt;a_get(5);  # 3; ignores argument
  $a = $m-&gt;a_get(5);  # 3; unchanged by previous call
</pre>
<p><i>Created on request</i>. Retrieves the value of the component without setting (ignores any arguments passed).</p>
<p><i>*_set</i><i></i></p>

<pre>  package MyClass;
  use Class::MethodMaker
    [ scalar =&gt; [{'*_set' =&gt; '*_set'}, 'a'],
      new    =&gt; new, ];
  package main;
  my $m = MyClass-&gt;new;
  $m-&gt;a(3);
  $a = $m-&gt;a_set;     # *undef*
  $a = $m-&gt;a_set(5);  # *undef*; value is set but not returned
  $a = $m-&gt;a;         # 5
</pre>
<p><i>Created on request</i>. Sets the component to the first argument (or undef if no argument provided). Returns no value.</p>
