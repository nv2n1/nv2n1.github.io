---
title: "Getopt::Yath::Option::List(3)"
name: "getopt-yath-option-list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-list/"
description: "Getopt::Yath::Option::List – Options that can take multiple values."
---

<p>Getopt::Yath::Option::List – Options that can take multiple values.</p> <h2>DESCRIPTION</h2>
<p>Can take multiple values. &quot;--opt VAL&quot; appends a value to the list. &quot;--no-opt&quot; will empty the list. If a &quot;split_on&quot; parameter is provided then a single use can set multiple values. For example if &quot;split_on&quot; is set to &quot;,&quot; then &quot;--opt foo,bar&quot; is provided, then &quot;foo&quot; and &quot;bar&quot; will both be added to the list.</p> <h2>SYNOPSIS</h2>
<pre><code>    option copy_env =&gt; (
        short =&gt; 'e',
        type =&gt; 'List',
        description =&gt; "Specify environment variables to pass along with their current values",
        long_examples =&gt; [ ' HOME', ' SHELL' ],
        short_examples =&gt; [ ' HOME', ' SHELL' ],
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: true</dt> 
 
<dt>allows_list: true</dt> 
<dd>Each use of &quot;--opt VAL&quot; appends to the list. &quot;--no-opt&quot; empties it.</dd> 
<dt>normalize_value(@input)</dt> 
<dd>If the input looks like a JSON array (e.g., '[&quot;a&quot;,&quot;b&quot;]'), it is decoded and the elements are returned. If &quot;split_on&quot; is set, values are split on that delimiter before normalization.</dd> 
<dt>get_initial_value</dt> 
<dd>Checks &quot;from_env_vars&quot; for initial values. Unlike the base class, multiple environment variables can each contribute a value. Returns an empty arrayref if no environment values are found.</dd>
</dl> <h2>ADDITIONAL ATTRIBUTES</h2>
<dl> 
<dt>split_on =&gt; $delimiter</dt> 
<dd>A string or regex to split values on. For example, with &quot;split_on =&gt; ','&quot;, &quot;--opt foo,bar&quot; adds both &quot;foo&quot; and &quot;bar&quot; to the list.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
