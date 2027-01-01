---
title: "Specio::Constraint::Structurable(3)"
name: "specio-constraint-structurable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-structurable/"
description: "Specio::Constraint::Structurable – A class which represents structurable constraints"
---

<p>Specio::Constraint::Structurable – A class which represents structurable constraints</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $tuple = t('Tuple');
    my $tuple_of_str_int = $tuple-&gt;parameterize( of =&gt; [ t('Str'), t('Int') ] );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the API for structurable types like &quot;Dict&quot;, &quot;Map&quot;&lt; and &quot;Tuple&quot;.</p> <h2>API</h2>
<p>This class implements the same API as Specio::Constraint::Simple, with a few additions.</p> <h3>Specio::Constraint::Structurable-&gt;new(...)</h3>
<p>This class's constructor accepts two additional parameters:</p>
<ul> <li>parameterization_args_builder <p>This is a subroutine that takes the values passed to &quot;of&quot; and returns a hash of named arguments. These arguments will then be passed into the &quot;structured_constraint_generator&quot; or &quot;structured_inline_generator&quot;.</p> <p>This should also do argument checking to make sure that the argument passed are valid. For example, the &quot;Tuple&quot; type turns the arrayref passed to &quot;of&quot; into a hash, along the way checking that the caller did not do things like interleave optional and required elements or mix optional and slurpy together in the definition.</p> <p>This parameter is required.</p> </li> <li>name_builder <p>This is a subroutine that is called to generate a name for the structured type when it is created. This will be called as a method on the &quot;Specio::Constraint::Structurable&quot; object. It will be passed the hash of arguments returned by the &quot;parameterization_args_builder&quot;.</p> <p>This parameter is required.</p> </li> <li>structured_constraint_generator <p>This is a subroutine that generates a new constraint subroutine when the type is structured.</p> <p>It will be called as a method on the type and will be passed the hash of arguments returned by the &quot;parameterization_args_builder&quot;.</p> <p>This parameter is mutually exclusive with the &quot;structured_inline_generator&quot; parameter.</p> <p>This parameter or the &quot;structured_inline_generator&quot; parameter is required.</p> </li> <li>structured_inline_generator <p>This is a subroutine that generates a new inline generator subroutine when the type is structured.</p> <p>It will be called as a method on the Specio::Constraint::Structured object when that object needs to generate an inline constraint. It will receive the type parameter as the first argument and the variable name as a string as the second.</p> <p>The remaining arguments will be the parameter hash returned by the &quot;parameterization_args_builder&quot;.</p> <p>This probably seems fairly confusing, so looking at the examples in the Specio::Library::Structured::* code may be helpful.</p> <p>This parameter is mutually exclusive with the &quot;structured_constraint_generator&quot; parameter.</p> <p>This parameter or the &quot;structured_constraint_generator&quot; parameter is required.</p> </li>
</ul> <h3>$type-&gt;parameterize(...)</h3>
<p>This method takes two arguments. The &quot;of&quot; argument should be an object which does the Specio::Constraint::Role::Interface role, and is required.</p>
<p>The other argument, &quot;declared_at&quot;, is optional. If it is not given, then a new Specio::DeclaredAt object is creating using a call stack depth of 1.</p>
<p>This method returns a new Specio::Constraint::Structured object.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
