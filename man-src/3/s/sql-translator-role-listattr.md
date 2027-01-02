---
title: "SQL::Translator::Role::ListAttr(3)"
name: "sql-translator-role-listattr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-role-listattr/"
description: "SQL::Translator::Role::ListAttr – context-sensitive list attributes"
---

<p>SQL::Translator::Role::ListAttr – context-sensitive list attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
        use Moo;
        use SQL::Translator::Role::ListAttr;
        with ListAttr foo =&gt; ( uniq =&gt; 1, append =&gt; 1 );</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a variable Moo::Role for context-sensitive list attributes.</p> <h2>FUNCTIONS</h2> <h3>ListAttr $name =&gt; %parameters;</h3>
<p>Returns a Moo::Role providing an arrayref attribute named $name, and wrapping the accessor to provide context-sensitivity both for setting and getting. If no &quot;builder&quot; or &quot;default&quot; is provided, the default value is the empty list.</p>
<p>On setting, the arguments are parsed using &quot;parse_list_arg&quot; in SQL::Translator::Utils, and the accessor will return an array reference or a list, depending on context.</p>
<p><i>Parameters</i></p>
<dl> 
<dt>append</dt> 
<dd>If true, the setter will append arguments to the existing ones, rather than replacing them.</dd> 
<dt>uniq</dt> 
<dd>If true, duplicate items will be removed, keeping the first one seen.</dd> 
<dt>may_throw</dt> 
<dd>If accessing the attribute might throw an exception (e.g. from a &quot;builder&quot; or &quot;isa&quot; check), this should be set to make the accessor store the exception using SQL::Translator::Role::Error and return undef.</dd> 
<dt>undef_if_empty</dt> 
<dd>If true, and the list is empty, the accessor will return &quot;undef&quot; instead of a reference to an empty in scalar context.</dd>
</dl>
<p>Unknown parameters are passed through to the has call for the attribute.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>SQL::Translator::Utils</dt> 
 
<dt>SQL::Translator::Role::Error</dt> 

</dl>
