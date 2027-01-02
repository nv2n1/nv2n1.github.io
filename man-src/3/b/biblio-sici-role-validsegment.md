---
title: "Biblio::SICI::Role::ValidSegment(3)"
name: "biblio-sici-role-validsegment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici-role-validsegment/"
description: "Biblio::SICI::Role::ValidSegment – Role to provide common validation error handling functionality to the segments"
---

<p>Biblio::SICI::Role::ValidSegment – Role to provide common validation error handling functionality to the segments</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>DESCRIPTION</h2>
<p>A role that provides an attribute and some methods used for validation error handling functionality in the three SICI segments.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>validationErrors</dt> 
<dd>Stores the problem reports that are gathered when any attribute is set. Do not access this directly - use the methods below.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;log_problem_on&quot;( STRING, ARRAYREF )</dt> 
<dd>Stores an array ref of problem descriptions for a particular attribute.</dd> 
<dt>&quot;clear_problem_on&quot;( STRING )</dt> 
<dd>Removes the problem report for a particular attribute.</dd> 
<dt>HASH &quot;list_problems&quot;()</dt> 
<dd>Returns a hash structure with all error reports.</dd> 
<dt>BOOL &quot;is_valid&quot;()</dt> 
<dd>Checks if any problem reports were recorded for any attribute. If yes, returns <i>FALSE</i>; otherwise, returns <i>TRUE</i>. <p>Does not yet do extended verification; e.g. checking if all required data is present or if there are any conflicts within the stored SICI data!</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
