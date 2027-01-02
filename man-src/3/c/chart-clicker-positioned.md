---
title: "Chart::Clicker::Positioned(3)"
name: "chart-clicker-positioned"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-positioned/"
description: "Chart::Clicker::Positioned – Role for components that care about position."
---

<p>Chart::Clicker::Positioned – Role for components that care about position.</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Component;
    use Moose;
    extends 'Chart::Clicker::Drawing::Component';
    with 'Chart::Clicker::Positioned';
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Some components draw differently depending on which 'side' they are positioned. If an Axis is on the left, it will put the numbers left and the bar on the right. If positioned on the other side then those two piece are reversed.</p> <h2>ATTRIBUTES</h2> <h3>position</h3>
<p>The 'side' on which this component is positioned.</p> <h2>METHODS</h2> <h3>is_left</h3>
<p>Returns true if the component is positioned left.</p> <h3>is_right</h3>
<p>Returns true if the component is positioned right.</p> <h3>is_top</h3>
<p>Returns true if the component is positioned top.</p> <h3>is_bottom</h3>
<p>Returns true if the component is positioned bottom.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
