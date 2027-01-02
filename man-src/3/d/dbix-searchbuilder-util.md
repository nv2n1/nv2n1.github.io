---
title: "DBIx::SearchBuilder::Util(3)"
name: "dbix-searchbuilder-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-util/"
description: "DBIx::SearchBuilder::Util – Utility and convenience functions for DBIx::SearchBuilder"
---

<p>DBIx::SearchBuilder::Util – Utility and convenience functions for DBIx::SearchBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBIx::SearchBuilder::Util qw( sorted_values );  # or other function you want</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>sorted_values</h3>
<p>Takes a hash or hashref and returns the values sorted by their respective keys.</p>
<p>Equivalent to</p>

<pre>    map { $hash{$_} } sort keys %hash
</pre>
<p>but far more convenient.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2013 Best Practical Solutions, LLC. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
