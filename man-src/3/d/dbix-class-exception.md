---
title: "DBIx::Class::Exception(3)"
name: "dbix-class-exception"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-exception/"
description: "DBIx::Class::Exception – Exception objects for DBIx::Class"
---

<p>DBIx::Class::Exception – Exception objects for DBIx::Class</p> <h2>DESCRIPTION</h2>
<p>Exception objects of this class are used internally by the default error handling of &quot;throw_exception&quot; in DBIx::Class::Schema and derivatives.</p>
<p>These objects stringify to the contained error message, and use overload fallback to give natural boolean/numeric values.</p> <h2>METHODS</h2> <h3>throw</h3>
<dl> 
<dt>Arguments: $exception_scalar, $stacktrace</dt> 

</dl>
<p>This is meant for internal use by DBIx::Class's &quot;throw_exception&quot; code, and shouldn't be used directly elsewhere.</p>
<p>Expects a scalar exception message. The optional boolean $stacktrace causes it to output a full trace similar to confess.</p>

<pre>  DBIx::Class::Exception-&gt;throw('Foo');
  try { ... } catch { DBIx::Class::Exception-&gt;throw(shift) }
</pre> <h3>rethrow</h3>
<p>This method provides some syntactic sugar in order to re-throw exceptions.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
