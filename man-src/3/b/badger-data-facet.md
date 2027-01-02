---
title: "Badger::Data::Facet(3)"
name: "badger-data-facet"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-data-facet/"
description: "Badger::Data::Facet – base class validation facet for simple data types"
---

<p>Badger::Data::Facet – base class validation facet for simple data types</p> <h2>SYNOPSIS</h2>
<pre><code>TODO</code></pre><h2>PLEASE NOTE</h2>
<p>This module is a work in progress. The implementation is subject to change and the documentation may be incomplete or incorrect in places.</p> <h2>DESCRIPTION</h2>
<p>This module implements a base class validation facet for data types.</p> <h2>METHODS</h2> <h3>init($config)</h3>
<p>Custom initialisation method for data facets. Subclasses may redefine this method to do something different. Otherwise the default behaviour is as follows.</p>
<p>It first looks for any $ARGS package variables (in the current and any base classes) which denote the names of mandatory arguments for the data type.</p>

<pre>    our $ARGS = ['foo', 'bar'];
</pre>
<p>It then asserts that each of these is defined in the $config and copies the value into $self.</p>
<p>Any optional parameters can be specified using the $OPTS package variable.</p>

<pre>    our $OPTS = 'baz';              # single string is sugar for ['baz']
</pre>
<p>If any of these value(s) are defined in the $config then they will be copied into $self.</p> <h3>validate($value,$type)</h3>
<p>This is the main validation method for facets. Subclasses must redefine this method to implement their own validation routine.</p>
<p>The first argument is a <i>reference</i> to the candidate value. For list and hash data types, this will be a reference to the list or hash respectively, as you would usually expect. If the value is a non-reference scalar (e.g. a number or text string) then a <i>reference</i> will also be passed. You may not be expecting this.</p>

<pre>    $facet-&gt;validate(\$text);
    $facet-&gt;validate(\@list);
    $facet-&gt;validate(\%hash);
</pre> <h3>invalid($message)</h3>
<p>This method is used internally (e.g. by the <b>validate()</b> method) to report invalid values.</p>

<pre>    $self-&gt;invalid(&quot;The value specified is not valid&quot;);
</pre> <h3>invalid_msg($format,@args)</h3>
<p>This method is used internally (e.g. by the <b>validate()</b> method) to report invalid values using a pre-defined <b>message()</b> format.</p>

<pre>    our $MESSAGES = {
        not_orange =&gt; 'The colour specified is not orange: %s',
    };
    sub validate {
        my ($self, $value) = @_;
        
        return $$value eq 'orange'
            || $self-&gt;invalid_msg( not_orange =&gt; $$value );
    }
</pre> <h2>PACKAGE VARIABLES</h2> <h3>$MESSAGES</h3>
<p>Subclasses may defined their own message formats (for use with <b>invalid_msg()</b>) using the $MESSAGES package variable. This should be a reference to a hash array mapping short names to message formats. These formats are expanded using the &quot;xprintf()|Badger::Utils/xprintf()&quot; function in Badger::Utils. This is a wrapper around sprintf() with some extra syntactic sugar for handling positional arguments.</p>

<pre>    our $MESSAGES = {
        # messages taking one and two parameters
        not_orange =&gt; 'The colour specified is not orange: %s',
        not_colour =&gt; 'The colour specified is not %s: %s',
        # message specifying parameters in a different order
        alt_colour =&gt; 'You specified the colour &lt;2&gt; but that is not &lt;1&gt;.',
    };
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is derived from the XML::Schema::Facet module, also written by Andy Wardley under funding from Canon Research Europe Ltd.</p> <h2>SEE ALSO</h2>
<p>Badger::Data::Type::Simple</p>
