---
title: "XML::Validator::Schema::TypeLibrary(3)"
name: "xml-validator-schema-typelibrary"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validator-schema-typelibrary/"
description: "XML::Validator::Schema::TypeLibrary – internal module"
---

<p>XML::Validator::Schema::TypeLibrary – internal module</p> <h2>DESCRIPTION</h2>
<p>Internal module used to implement a library of types, simple and complex.</p> <h2>USAGE</h2>
<pre>  # get a new type library, containing just the builtin types
  $library = XML::Validator::Schema::TypeLibrary-&gt;new();
  # add a new type
  $library-&gt;add(name =&gt; 'myString',
                ns   =&gt; 'http://my/ns',
                obj  =&gt; $type_obj);
  # lookup a type
  my $type = $library-&gt;find(name =&gt; 'myString',
                            ns   =&gt; 'http://my/ns');
</pre>
