---
title: "Template::Plugin::Math(3)"
name: "template-plugin-math"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-math/"
description: "Template::Plugin::Math – Plugin providing mathematical functions"
---

<p>Template::Plugin::Math – Plugin providing mathematical functions</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE Math %]
    [% Math.sqrt(9) %]</code></pre><h2>DESCRIPTION</h2>
<p>The Math plugin provides numerous mathematical functions for use within templates.</p> <h2>METHODS</h2>
<p>&quot;Template::Plugin::Math&quot; makes available the following functions from the Perl core:</p>
<dl> 
<dt>abs</dt> 
 
<dt>atan2</dt> 
 
<dt>cos</dt> 
 
<dt>exp</dt> 
 
<dt>hex</dt> 
 
<dt>int</dt> 
 
<dt>log</dt> 
 
<dt>oct</dt> 
 
<dt>rand</dt> 
 
<dt>sin</dt> 
 
<dt>sqrt</dt> 
 
<dt>srand</dt> 

</dl>
<p>In addition, if the Math::Trig module can be loaded, the following functions are also available:</p>
<dl> 
<dt>pi</dt> 
 
<dt>tan</dt> 
 
<dt>csc</dt> 
 
<dt>cosec</dt> 
 
<dt>sec</dt> 
 
<dt>cot</dt> 
 
<dt>cotan</dt> 
 
<dt>asin</dt> 
 
<dt>acos</dt> 
 
<dt>atan</dt> 
 
<dt>acsc</dt> 
 
<dt>acosec</dt> 
 
<dt>asec</dt> 
 
<dt>acot</dt> 
 
<dt>acotan</dt> 
 
<dt>sinh</dt> 
 
<dt>cosh</dt> 
 
<dt>tanh</dt> 
 
<dt>csch</dt> 
 
<dt>cosech</dt> 
 
<dt>sech</dt> 
 
<dt>coth</dt> 
 
<dt>cotanh</dt> 
 
<dt>asinh</dt> 
 
<dt>acosh</dt> 
 
<dt>atanh</dt> 
 
<dt>acsch</dt> 
 
<dt>acosech</dt> 
 
<dt>asech</dt> 
 
<dt>acoth</dt> 
 
<dt>acotanh</dt> 
 
<dt>rad2deg</dt> 
 
<dt>rad2grad</dt> 
 
<dt>deg2rad</dt> 
 
<dt>deg2grad</dt> 
 
<dt>grad2rad</dt> 
 
<dt>grad2deg</dt> 

</dl>
<p>If the Math::TrulyRandom module is available, and you've got the time to wait, the &quot;truly_random_number&quot; method is available:</p>

<pre>    [% Math.truly_random_number %]
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
