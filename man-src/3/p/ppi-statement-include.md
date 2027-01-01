---
title: "PPI::Statement::Include(3)"
name: "ppi-statement-include"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-include/"
description: "PPI::Statement::Include – Statements that include other code"
---

<p>PPI::Statement::Include – Statements that include other code</p> <h2>SYNOPSIS</h2>
<pre><code>  # The following are all includes
  use 5.006;
  use strict;
  use My::Module;
  use constant FOO =&gt; 'Foo';
  require Foo::Bar;
  require "Foo/Bar.pm";
  require $foo if 1;
  no strict 'refs';</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Include
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>Despite its name, the &quot;PPI::Statement::Include&quot; class covers a number of different types of statement that cover all statements starting with &quot;use&quot;, &quot;no&quot; and &quot;require&quot;.</p>
<p>But basically, they cover three situations.</p>
<p>Firstly, a dependency on a particular version of perl (for which the &quot;version&quot; method returns true), a pragma (for which the &quot;pragma&quot; method returns true), or the loading (and unloading via no) of modules.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Include&quot; has a number of methods in addition to the standard PPI::Statement, PPI::Node and PPI::Element methods.</p> <h3>type</h3>
<p>The &quot;type&quot; method returns the general type of statement ('use', 'no' or 'require').</p>
<p>Returns the type as a string, or &quot;undef&quot; if the type cannot be detected.</p> <h3>module</h3>
<p>The &quot;module&quot; method returns the module name specified in any include statement. This &quot;includes&quot; pragma names, because pragma are implemented as modules. (And lets face it, the definition of a pragma can be fuzzy at the best of times in any case)</p>
<p>This covers all of these...</p>

<pre>  use strict;
  use My::Module;
  no strict;
  require My::Module;
</pre>
<p>...but does not cover any of these...</p>

<pre>  use 5.006;
  require 5.005;
  require &quot;explicit/file/name.pl&quot;;
</pre>
<p>Returns the module name as a string, or &quot;undef&quot; if the include does not specify a module name.</p> <h3>module_version</h3>
<p>The &quot;module_version&quot; method returns the minimum version of the module required by the statement, if there is one.</p> <h3>pragma</h3>
<p>The &quot;pragma&quot; method checks for an include statement's use as a pragma, and returns it if so.</p>
<p>Or at least, it claims to. In practice it's a lot harder to say exactly what is or isn't a pragma, because the definition is fuzzy.</p>
<p>The &quot;intent&quot; of a pragma is to modify the way in which the parser works. This is done though the use of modules that do various types of internals magic.</p>
<p>For now, PPI assumes that any &quot;module name&quot; that is only a set of lowercase letters (and perhaps numbers, like &quot;use utf8;&quot;). This behaviour is expected to change, most likely to something that knows the specific names of the various &quot;pragmas&quot;.</p>
<p>Returns the name of the pragma, or false ('') if the include is not a pragma.</p> <h3>version</h3>
<p>The &quot;version&quot; method checks for an include statement that introduces a dependency on the version of &quot;perl&quot; the code is compatible with.</p>
<p>This covers two specific statements.</p>

<pre>  use 5.006;
  require 5.006;
</pre>
<p>Currently the version is returned as a string, although in future the version may be returned as a version object. If you want a numeric representation, use version_literal(). Returns false if the statement is not a version dependency.</p> <h3>version_literal</h3>
<p>The &quot;version_literal&quot; method has the same behavior as version(), but the version is returned as a numeric literal. Returns false if the statement is not a version dependency.</p> <h3>arguments</h3>
<p>The &quot;arguments&quot; method gives you the rest of the statement after the module/pragma and module version, i.e. the stuff that will be used to construct what gets passed to the module's import() subroutine. This does include the comma, etc. operators, but doesn't include non-significant direct children or any final semicolon.</p> <h3>feature_mods</h3>
<pre>        # `use feature 'signatures';`
        my %mods = $include-&gt;feature_mods;
        # { signatures =&gt; &quot;perl&quot; }
        # `use 5.036;`
        my %mods = $include-&gt;feature_mods;
        # { signatures =&gt; &quot;perl&quot; }
</pre>
<p>Returns a hashref of features identified as enabled by the include, or undef if the include does not enable features. The value for each feature indicates the provider of the feature.</p> <h2>TO DO</h2>
<p>- Write specific unit tests for this package</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
