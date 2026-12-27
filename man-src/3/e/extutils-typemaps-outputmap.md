---
title: "ExtUtils::Typemaps::OutputMap(3)"
name: "extutils-typemaps-outputmap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-outputmap/"
description: "ExtUtils::Typemaps::OutputMap – Entry in the OUTPUT section of a typemap"
---

<p>ExtUtils::Typemaps::OutputMap – Entry in the OUTPUT section of a typemap</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps;
  ...
  my $output = $typemap-&gt;get_output_map('T_NV');
  my $code = $output-&gt;code();
  $output-&gt;code("...");</code></pre><h2>DESCRIPTION</h2>
<p>Refer to ExtUtils::Typemaps for details.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Requires &quot;xstype&quot; and &quot;code&quot; parameters.</p> <h3>code</h3>
<p>Returns or sets the OUTPUT mapping code for this entry.</p> <h3>xstype</h3>
<p>Returns the name of the XS type of the OUTPUT map.</p> <h3>cleaned_code</h3>
<p>Returns a cleaned-up copy of the code to which certain transformations have been applied to make it more ANSI compliant.</p> <h3>targetable_legacy</h3>
<p>Do not use for new code.</p>
<p>This is the original version of the <b>targetable()</b> method, whose behaviour has been frozen for backwards compatibility. It is used to determine whether to emit an early &quot;dXSTARG&quot;, which will be in scope for most of the XSUB. More recent XSUB code generation emits a &quot;dXSTARG&quot; in a tighter scope if one has not already been emitted. Some XS code assumes that &quot;TARG&quot; has been declared, so continue to declare it under the same conditions as before. The newer &quot;targetable&quot; method may be true under additional circumstances.</p>
<p>If the optimization can not be applied, this returns undef. If it can be applied, this method returns a hash reference containing the following information:</p>

<pre>  type:      Any of the characters i, u, n, p
  with_size: Bool indicating whether this is the sv_setpvn variant
  what:      The code that actually evaluates to the output scalar
  what_size: If &quot;with_size&quot;, this has the string length (as code,
             not constant, including leading comma)
</pre> <h3>targetable</h3>
<p>Class method.</p>
<p>Return a boolean indicating whether the supplied code snippet is suitable for using TARG as the destination SV rather than an new mortal.</p>
<p>In principle most things are, except expressions which would set the SV to a ref value. That can cause the referred value to never be freed, as targs aren't freed (at least for the lifetime of their CV). So in practice, we restrict it to an approved list of <b>sv_setfoo()</b> forms, and only where there is no extra code following the <b>sv_setfoo()</b> (so we have to match the closing bracket, allowing for nested brackets etc within).</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &quot;&lt;smueller@cpan.org&quot;&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, 2010, 2011, 2012 Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
