---
title: "MooseX::Has::Options(3)"
name: "moosex-has-options"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-has-options/"
description: "MooseX::Has::Options – Succinct options for Moose"
---

<p>MooseX::Has::Options – Succinct options for Moose</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moose;
    use MooseX::Has::Options;
    has 'some_attribute' =&gt; (
        qw(:ro :required),
        isa =&gt; 'Str',
        ...
    );
    has 'another_attribute' =&gt; (
        qw(:ro :lazy_build),
        isa =&gt; 'Str',
        ...
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a succinct syntax for declaring options for Moose attributes.</p> <h2>USAGE</h2> <h3>Declaring options</h3>
<p>&quot;MooseX::Has::Params&quot; works by checking the arguments to &quot;has&quot; for strings that look like options, i.e. alphanumeric strings preceded by a colon, and replaces them with a hash whose keys are the names of the options (sans the colon) and the values are 1's. Thus,</p>

<pre>    has 'some_attribute', ':required';
</pre>
<p>becomes:</p>

<pre>    has 'some_attribute', required =&gt; 1;
</pre>
<p>Options must come in the beginning of the argument list. MooseX::Has::Options will stop searching for options after the first alphanumeric string that does not start with a colon.</p>
<p>The default behaviour can be customised per attribute. For example, here is how &quot;ro&quot;, &quot;rw&quot; and &quot;bare&quot; work:</p>

<pre>    has 'some_attribute', ':ro';
</pre>
<p>becomes:</p>

<pre>    has 'some_attribute', is =&gt; 'ro';
</pre>
<p>See below for details.</p> <h3>Handlers</h3>
<p>&quot;MooseX::Has::Options&quot; allows you to expand specific 'shortcut' arguments to arbitrary values via the handler interface. A 'handler' is a module in the MooseX::Has::Options::Handler namespace that provides a &quot;handler&quot; function. The handler function should return a hash whose keys are shortcut names, and the values are hashrefs with the values that the respective shortcuts should be expanded to. In order to enable the shortcuts supplied by a given handler you need to add it in the import statement:</p>

<pre>    use MooseX::Has::Options qw(NativeTypes);
    has 'some_attribute', qw(:ro :hash), default =&gt; sub {{ foo =&gt; bar }};
</pre>
<p>The following handlers ship with the default distribution:</p>
<ul> <li>MooseX::Has::Options::Handler::Accessors (included by default when you import this module)</li> <li>MooseX::Has::Options::Handler::NativeTypes</li> <li>MooseX::Has::Options::Handler::NoInit</li>
</ul> <h2>IMPLEMENTATION DETAILS</h2>
<p>&quot;MooseX::Has::Options&quot; hijacks the &quot;has&quot; function imported by Moose and replaces it with one that understands the options syntax described above. This is not an optimal solution, but the current implementation of &quot;Moose::Meta::Attribute&quot; prevents this functionality from being provided as a meta trait.</p> <h2>DEPRECATED BEHAVIOUR</h2>
<p>Previous versions of &quot;MooseX::Has::Params&quot; allowed you to specify during import the name of the function too hook into, like so:</p>

<pre>    use HTML::FormHandler::Moose;
    use MooseX::Has::Options qw(has_field);
    has_field 'name' =&gt; (
        qw(:required),
        type =&gt; 'Text',
    );
</pre>
<p>This behaviour is deprecated as of version 0.003 as this syntax is now used for specifying handlers. If you need to hook into a different function see the implementation of &quot;MooseX::Has::Options::import()&quot; and &quot;MooseX::Has::Options::import_into()&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooseX::Has::Sugar</dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Shangov &lt;pshangov@yahoo.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Peter Shangov.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
