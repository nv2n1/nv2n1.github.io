---
title: "Tie::Array::CSV::HoldRow(3)"
name: "tie-array-csv-holdrow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-array-csv-holdrow/"
description: "Tie::Array::CSV::HoldRow – A Tie::Array::CSV subclass for deferring row operations"
---

<p>Tie::Array::CSV::HoldRow – A Tie::Array::CSV subclass for deferring row operations</p> <h2>SYNOPSIS</h2>
<pre><code> use strict; use warnings;
 use Tie::Array::CSV::HoldRow;
 tie my @file, 'Tie::Array::CSV::HoldRow', 'filename';
 print $file[0][2];
 $file[3][5] = "Camel";</code></pre><h2>DESCRIPTION</h2>
<p>This module is an experimental subclass of Tie::Array::CSV, see usage information in that documentation.</p>
<p>While the usage is the same, the timing of the file IO is different. As opposed to the base module, the file is not updated while the reference to the row is still in scope. Note that for both modules, the parsed row is still held in memory while the row is in scope, the ONLY difference is that the file reflects changes immediately when &quot;hold_row&quot; is false. To reiterate, this option only affects file IO, not memory usage.</p>
<p>When multiple rows are kept alive/removed/modified there was the possibility that conflicting directives could be given to a single physical line. To combat this possibility, as of version 0.05, all (living) child row objects are made aware of line number changes in the parent (outer array) should these occur. Futher if a row object is alive, but the parent object removes that line, the row object is remains intact, but the links between the row object and parent/file are severed.</p> <h2>SOURCE REPOSITORY</h2>
<p>&lt;http://github.com/jberger/Tie-Array-CSV&gt;</p> <h2>AUTHOR</h2>
<p>Joel Berger, &lt;joel.a.berger@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013 by Joel Berger</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
