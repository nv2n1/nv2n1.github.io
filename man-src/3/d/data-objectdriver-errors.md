---
title: "Data::ObjectDriver::Errors(3)"
name: "data-objectdriver-errors"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver-errors/"
description: "Data::ObjectDriver::Errors – container class for common database error codes"
---

<p>Data::ObjectDriver::Errors – container class for common database error codes</p> <h2>SYNOPSIS</h2>
<pre><code>    eval { $driver-&gt;insert($obj); };
    if ($@ &amp;&amp; $driver-&gt;last_error() == Data::ObjectDriver::Errors-&gt;UNIQUE_CONSTRAINT) {
        ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver::Errors</i> is a container class for error codes resulting from DBI database operations. Database drivers can map particular database servers' DBI errors to these constants with their &quot;map_error_code&quot; methods.</p> <h2>DEFINED ERROR CODES</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;UNIQUE_CONSTRAINT&quot; <p>The application issued an insert or update that would violate the uniqueness constraint on a particular column, such as attempting to save a duplicate value to an indexed key field.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;Data::ObjectDriver::Driver::DBD::map_error_code&quot;</p> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
