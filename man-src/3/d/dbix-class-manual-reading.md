---
title: "DBIx::Class::Manual::Reading(3)"
name: "dbix-class-manual-reading"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-reading/"
description: "DBIx::Class::Manual::Reading – How to read and write DBIx::Class POD."
---

<p>DBIx::Class::Manual::Reading – How to read and write DBIx::Class POD.</p> <h2>DESCRIPTION</h2>
<p>This doc should help users to understand how the examples and documentation found in the DBIx::Class distribution can be interpreted.</p>
<p>Writers of DBIx::Class POD should also check here to make sure their additions are consistent with the rest of the documentation.</p> <h2>METHODS</h2>
<p>Methods should be documented in the files which also contain the code for the method, or that file should be hidden from PAUSE completely, in which case the methods are documented in the file which loads it. Methods may also be documented and referred to in files representing the major objects or components on which they can be called.</p>
<p>For example, DBIx::Class::Relationship documents the methods actually coded in the helper relationship classes like DBIx::Class::Relationship::BelongsTo. The BelongsTo file itself is hidden from PAUSE as it has no documentation. The accessors created by relationships should be mentioned in DBIx::Class::Row, the major object that they will be called on.</p> <h3>Method documentation</h3>
<ul> <li>Each method starts with a &quot;head2&quot; statement of its name. <p>Just the plain method name, not an example of how to call it, or a link. This is to ensure easy linking to method documentation from other POD.</p> </li> <li>The header is followed by a two-item list. This contains a description of the arguments the method is expected to take, and an indication of what the method returns. <p>The first item provides a list of all possible values for the arguments of the method in order, separated by &quot;, &quot;, preceded by the text &quot;Arguments: &quot;</p> <p>Example (for the belongs_to relationship):</p>  <pre>  =item Arguments: $accessor_name, $related_class, $fk_column|\%cond|\@cond?, \%attr?
    </pre> <p>The following possible argument sigils can be shown:</p> </li>
</ul> <ul> <li>$var - A scalar (string or numeric) variable.</li> <li>\%var - A variable containing reference to a hash.</li> <li>\@var - A variable containing a reference to an array.</li> <li>\$var - A variable containing a reference to a scalar variable.</li> <li>%var - A hashref variable (list of key/value pairs) - rarely used in DBIx::Class. <p>Reading an argument as a hash variable will consume all subsequent method arguments, use with caution.</p> </li> <li>@var - An array variable (list of values). <p>Reading an argument as a array variable will consume all subsequent method arguments, use with caution.</p> </li> <li>$obj - Reference to the source class or object definition <p>All arguments and return values should provide a link to the object's class documentation or definition, even if it's the same class as the current documentation. For example:</p>  <pre>  ## Correct, if stated within DBIx::Class::ResultSet
  L&lt;$resultset|/new&gt;
  ## Correct, if stated outside DBIx::Class::ResultSet
  L&lt;$resultset|DBIx::Class::ResultSet&gt;
    </pre> </li> <li>? - Optional, should be placed after the argument type and name.  <pre>  ## Correct
  \%myhashref|\@myarrayref?
  ## Wrong
  \%myhashref?|\@myarrayref
    </pre> <p>Applies to the entire argument.</p> <p>Optional arguments can be left out of method calls, unless the caller needs to pass in any of the following arguments. In which case the caller should pass &quot;undef&quot; in place of the missing argument.</p> </li> <li>| - Alternate argument content types. <p>At least one of these must be supplied unless the argument is also marked optional.</p> </li>
</ul> <p>The second item starts with the text &quot;Return Value:&quot;. The remainder of the line is either the text &quot;not defined&quot; or a variable with a descriptive name.</p>

<pre>  ## Good examples
  =item Return Value: not defined
  =item Return Value: L&lt;$schema|DBIx::Class::Schema&gt;
  =item Return Value: $classname
  ## Bad examples
  =item Return Value: The names
</pre>
<p>&quot;not defined&quot; means the method does not deliberately return a value, and the caller should not use or rely on anything it does return. (Perl functions always return something, usually the result of the last code statement, if there is no explicit return statement.) This is different than specifying &quot;undef&quot;, which means that it explicitly returns undef, though usually this is used an alternate return (like &quot;$obj | undef&quot;).</p> <ul> <li>The argument/return list is followed by a single paragraph describing what the method does.</li> <li>The description paragraph is followed by another list. Each item in the list explains one of the possible argument/type combinations. <p>This list may be omitted if the author feels that the variable names are self-explanatory enough to not require it. Use best judgement.</p> </li> <li>The argument/return list is followed by some examples of how to use the method, using its various types of arguments. <p>The examples can also include ways to use the results if applicable. For instance, if the documentation is for a relationship type, the examples can include how to call the resulting relation accessor, how to use the relation name in a search and so on.</p> <p>If some of the examples assume default values, these should be shown with and without the actual arguments, with hints about the equivalent calls.</p> <p>The example should be followed by one or more paragraphs explaining what it does.</p> <p>Examples and explaining paragraphs can be repeated as necessary.</p> </li>
</ul> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
