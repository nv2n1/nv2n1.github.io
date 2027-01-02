---
title: "Math::PlanePath::Base::Generic(3)"
name: "math-planepath-base-generic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-base-generic/"
description: "Math::PlanePath::Base::Generic – various path helpers"
---

<p>Math::PlanePath::Base::Generic -- various path helpers</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::Base::Generic 'round_nearest';
 $x = round_nearest($x);</code></pre><h2>DESCRIPTION</h2>
<p>This is a few generic helper functions for the PlanePath code. They're designed to work on plain Perl integers and floats and in some cases there's some special support for &quot;Math::BigInt&quot;.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default but each function below can be as in the usual Exporter style,</p>

<pre>    use Math::PlanePath::Base::Generic 'round_nearest';
</pre>
<p>(But not &quot;parameter_info_nstart0()&quot; and &quot;parameter_info_nstart1()&quot;, for the reason described below.)</p> <h2>FUNCTIONS</h2> <h3>Generic</h3>
<dl> 
<dt>&quot;$x = round_nearest ($x)&quot;</dt> 
<dd>Return $x rounded to the nearest integer. If $x is half way, such as 2.5 then it's round upwards to 3.  <pre>   $x = round_nearest($x);
    </pre> </dd> 
<dt>&quot;$href = Math::PlanePath::Base::Generic::parameter_info_nstart0()&quot;</dt> 
 
<dt>&quot;$href = Math::PlanePath::Base::Generic::parameter_info_nstart1()&quot;</dt> 
<dd>Return an &quot;n_start&quot; parameter hashref suitable for use in a &quot;parameter_info_array()&quot;, with default either 0 or 1. For example,  <pre>    # alone
    package Math::PlanePath::MySubclass;
    use constant parameter_info_array =&gt;
      [ Math::PlanePath::Base::Generic::parameter_info_nstart1() ];
    # or with other parameters too
    package Math::PlanePath::MySubclass;
    use constant parameter_info_array =&gt;
      [
       { name            =&gt; 'something',
         type            =&gt; 'integer',
         default         =&gt; '123',
       },
       Math::PlanePath::Base::Generic::parameter_info_nstart1(),
      ];
    </pre> <p>This function is not exportable since it's meant for a one-off call in an initializer and so no need to import it for repeated use.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::Base::Digits, Math::PlanePath::Base::NSEW</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
