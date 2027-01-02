---
title: "Math::PlanePath::Base::NSEW(3)"
name: "math-planepath-base-nsew"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-planepath-base-nsew/"
description: "Math::PlanePath::Base::NSEW – multi-inheritance mixin for North, South, East, West unit steps"
---

<p>Math::PlanePath::Base::NSEW -- multi-inheritance mixin for North, South, East, West unit steps</p> <h2>SYNOPSIS</h2>
<pre><code> package Math::PlanePath::Foo;
 use Math::PlanePath;
 use Math::PlanePath::Base::NSEW;
 @ISA = ('Math::PlanePath::Base::NSEW', 'Math::PlanePath');</code></pre><h2>DESCRIPTION</h2>
<p>This is a multi-inheritance mixin for paths which take only steps North, South, East and West by distance 1 each time. This includes for example the &quot;SquareSpiral&quot; and also things like the &quot;DragonCurve&quot; or &quot;CCurve&quot;.</p>
<p>The following path descriptive methods are provided</p>

<pre>                        value
    dx_minimum()         -1
    dx_maximum()          1
    dy_minimum()         -1
    dy_maximum()          1
    dsumxy_minimum()     -1
    dsumxy_maximum()      1
    ddiffxy_minimum()    -1
    ddiffxy_maximum()     1
    dir_maximum_dxdy()   0,-1    # maximum South
</pre> <h2>SEE ALSO</h2>
<p>Math::PlanePath, Math::PlanePath::Base::Generic</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/math-planepath/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2014, 2015, 2016, 2017, 2018, 2019, 2020 Kevin Ryde</p>
<p>This file is part of Math-PlanePath.</p>
<p>Math-PlanePath is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Math-PlanePath is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Math-PlanePath. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
