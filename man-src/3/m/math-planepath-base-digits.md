---
title: "Math::PlanePath::Base::Digits(3)"
name: "math-planepath-base-digits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-base-digits/"
description: "Math::PlanePath::Base::Digits – helpers for digit based paths"
---

<p>Math::PlanePath::Base::Digits -- helpers for digit based paths</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::Base::Digits 'digit_split_lowtohigh';
 foreach my $digit (digit_split_lowtohigh ($n, 16)) {
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a few generic helper functions for paths based on digits or powering.</p>
<p>They're designed to work on plain Perl integers and floats and there's some special case support for &quot;Math::BigInt&quot;.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default but each function below can be as in the usual Exporter style,</p>

<pre>    use Math::PlanePath::Base::Digits 'round_down_pow';
</pre>
<p>(But not &quot;parameter_info_radix2()&quot;, for the reason described below.)</p> <h2>FUNCTIONS</h2> <h3>Generic</h3>
<dl> 
<dt>&quot;($power, $exponent) = round_up_pow ($n, $radix)&quot;</dt> 
 
<dt>&quot;($power, $exponent) = round_down_pow ($n, $radix)&quot;</dt> 
<dd>Return the power of $radix equal to or either higher or lower than $n. For example  <pre>   ($pow, $exp) = round_down_pow (260, 2);
   # $pow==512  # the next higher power
   # $exp==9    # the exponent in that power
   # 2**9=512 is next above 260
   ($pow, $exp) = round_down_pow (260, 2);
   # $pow==256  # the next lower power
   # $exp==8    # the exponent in that power
   # 2**8=256 is next below 260
    </pre> </dd> 
<dt>&quot;@digits = digit_split_lowtohigh ($n, $radix)&quot;</dt> 
 
<dt>&quot;@bits = bit_split_lowtohigh ($n)&quot;</dt> 
<dd>Return a list of digits from $n in base $radix, or in binary. For example,  <pre>   @digits = digit_split_lowtohigh (12345, 10);
   # @digits = (5,4,3,2,1)   # decimal digits low to high
    </pre> <p>If &quot;$n==0&quot; then the return is an empty list. The current code expects &quot;$n &gt;= 0&quot;.</p> <p>&quot;lowtohigh&quot; in the name tries to make it clear which way the digits are returned. &quot;reverse()&quot; can be used to get high to low instead (see &quot;reverse&quot; in perlfunc).</p> <p>&quot;bit_split_lowtohigh()&quot; is the same as &quot;digit_split_lowtohigh()&quot; called with radix=2.</p> </dd> 
<dt>&quot;$n = digit_join_lowtohigh ($arrayref, $radix)&quot;</dt> 
 
<dt>&quot;$n = digit_join_lowtohigh ($arrayref, $radix, $zero)&quot;</dt> 
<dd>Return a value made by joining digits from $arrayref in base $radix. For example,  <pre>   @digits = (5,4,3,2,1)   # decimal digits low to high
   $n = digit_split_lowtohigh (\@digits, 10);
   # $n == 12345
    </pre> <p>Optional $zero can be a 0 of an overloaded number type such as &quot;Math::BigInt&quot; to give a returned $n of that type.</p> </dd>
</dl> <h3>Subclassing</h3>
<dl> 
<dt>&quot;$aref = parameter_info_array()&quot;</dt> 
<dd>Return an arrayref of a &quot;radix&quot; parameter, default 2. This is designed to be imported into a PlanePath subclass as its &quot;parameter_info_array()&quot; method.  <pre>    package Math::PlanePath::MySubclass;
    use Math::PlanePath::Base::Digits 'parameter_info_array';
    </pre> <p>The arrayref is</p>  <pre>    [ { name      =&gt; 'radix',
        share_key =&gt; 'radix_2',
        display   =&gt; 'Radix',
        type      =&gt; 'integer',
        minimum   =&gt; 2,
        default   =&gt; 2,
        width     =&gt; 3,
        description =&gt; 'Radix (number base).',
      }
    ]
    </pre> </dd> 
<dt>&quot;$href = Math::PlanePath::Base::Digits::parameter_info_radix2()&quot;</dt> 
<dd>Return the single &quot;radix&quot; parameter hashref from the info above. This can be used when a subclass wants the radix parameter and other parameters too,  <pre>    package Math::PlanePath::MySubclass;
    use constant parameter_info_array =&gt;
      [
       { name            =&gt; 'something_else',
         type            =&gt; 'integer',
         default         =&gt; '123',
       },
       Math::PlanePath::Base::Digits::parameter_info_radix2(),
      ];
    </pre> <p>If the &quot;description&quot; part should be more specific or more detailed then it could be overridden with for example</p>  <pre>   { %{Math::PlanePath::Base::Digits::parameter_info_radix2()},
     description =&gt; 'Radix, for both something and something.',
   },
    </pre> <p>This function is not exportable since it's meant for a one-off call in an initializer and so no need to import it for repeated use.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::Base::Generic</p>
<p>Math::BigInt</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
