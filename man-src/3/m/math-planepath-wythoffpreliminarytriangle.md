---
title: "Math::PlanePath::WythoffPreliminaryTriangle(3)"
name: "math-planepath-wythoffpreliminarytriangle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-wythoffpreliminarytriangle/"
description: "Math::PlanePath::WythoffPreliminaryTriangle – Wythoff row containing X,Y recurrence"
---

<p>Math::PlanePath::WythoffPreliminaryTriangle -- Wythoff row containing X,Y recurrence</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::PlanePath::WythoffPreliminaryTriangle;
 my $path = Math::PlanePath::WythoffPreliminaryTriangle-&gt;new;
 my ($x, $y) = $path-&gt;n_to_xy (123);</code></pre><h2>DESCRIPTION</h2>
<p>This path is the Wythoff preliminary triangle by Clark Kimberling,</p>

<pre>     13  | 105 118 131 144  60  65  70  75  80  85  90  95 100
     12  |  97 110  47  52  57  62  67  72  77  82  87  92    
     11  |  34  39  44  49  54  59  64  69  74  79  84        
     10  |  31  36  41  46  51  56  61  66  71  76            
      9  |  28  33  38  43  48  53  58  63  26                
      8  |  25  30  35  40  45  50  55  23                    
      7  |  22  27  32  37  42  18  20                        
      6  |  19  24  29  13  15  17                            
      5  |  16  21  10  12  14                                
      4  |   5   7   9  11                                    
      3  |   4   6   8                                        
      2  |   3   2                                            
      1  |   1                                                
    Y=0  |                                                    
         +-----------------------------------------------------
           X=0   1   2   3   4   5   6   7   8   9  10  11  12
</pre>
<p>A given N is at an X,Y position in the triangle according to where row number N of the Wythoff array &quot;precurses&quot; back to. Each Wythoff row is a Fibonacci recurrence. Starting from the pair of values in the first and second columns of row N it can be run in reverse by</p>

<pre>    F[i-1] = F[i+i] - F[i]
</pre>
<p>It can be shown that such a reverse always reaches a pair Y and X with Y&gt;=1 and 0&lt;=X&lt;Y, hence making the triangular X,Y arrangement above.</p>

<pre>    N=7 WythoffArray row 7 is 17,28,45,73,...
    go backwards from 17,28 by subtraction
       11 = 28 - 17
        6 = 17 - 11
        5 = 11 - 6
        1 = 6 - 5
        4 = 5 - 1
    stop on reaching 4,1 which is Y=4,X=1 with Y&gt;=1 and 0&lt;=X&lt;Y
</pre>
<p>Conversely a coordinate pair X,Y is reckoned as the start of a Fibonacci style recurrence,</p>

<pre>    F[i+i] = F[i] + F[i-1]   starting F[1]=Y, F[2]=X
</pre>
<p>Iterating these values gives a row of the Wythoff array (Math::PlanePath::WythoffArray) after some initial iterations. The N value at X,Y is the row number of the Wythoff array which is reached. Rows are numbered starting from 1. For example,</p>

<pre>    Y=4,X=1 sequence:       4, 1, 5, 6, 11, 17, 28, 45, ...
    row 7 of WythoffArray:                  17, 28, 45, ...
    so N=7 at Y=4,X=1
</pre> <h2>FUNCTIONS</h2>
<p>See &quot;FUNCTIONS&quot; in Math::PlanePath for the behaviour common to all path classes.</p>
<dl> 
<dt>&quot;$path = Math::PlanePath::WythoffPreliminaryTriangle-&gt;new ()&quot;</dt> 
<dd>Create and return a new path object.</dd>
</dl> <h2>OEIS</h2>
<p>Entries in Sloane's Online Encyclopedia of Integer Sequences related to this path include</p>

<p>&lt;http://oeis.org/A165360&gt; (etc)</p>

<pre>    A165360     X
    A165359     Y
    A166309     N by rows
    A173027     N on Y axis
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::WythoffArray</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
