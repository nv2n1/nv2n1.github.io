---
title: "Tk::waitVariableX(3)"
name: "tk-waitvariablex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-waitvariablex/"
description: "Tk::waitVariableX – a waitVariable with extensions."
---

<p>Tk::waitVariableX – a waitVariable with extensions.</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk::waitVariableX;
 $splash-&gt;waitVariableX( [$millis, $destroy_splashscreen], \$v1, \$v2} );</code></pre><h2>DESCRIPTION</h2>
<p>This subroutine waits for a list of variables, with a timeout - the subroutine returns when one of the variables changes value or the timeout expires, whichever occurs first.</p>
<p>Although the millisecond parameter is required, it may be zero, which effects no timeout. The milliscond paramter may also be an array of two elements, the first the millisecond value, and the second a normal Per/Tk callback. The callback is invoked just before waitVariableX returns.</p>
<p>Callback format is patterned after the Perl/Tk scheme: supply either a code reference, or, supply an array reference and pass the callback code reference in the first element of the array, followed by callback arguments.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000 - 2002 Stephen O. Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
