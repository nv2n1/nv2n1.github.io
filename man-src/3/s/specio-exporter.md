---
title: "Specio::Exporter(3)"
name: "specio-exporter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-exporter/"
description: "Specio::Exporter – Base class for type libraries"
---

<p>Specio::Exporter – Base class for type libraries</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Type::Library;
    use parent 'Specio::Exporter';
    use Specio::Declare;
    declare( ... );
    # more types here
    package MyApp::Foo;
    use MyApp::Type::Library</code></pre><h2>DESCRIPTION</h2>
<p>Inheriting from this package makes your package a type exporter. By default, types defined in a package are never visible outside of the package. When you inherit from this package, all the types you define internally become available via exports.</p>
<p>The exported types are available through the importing package's &quot;t&quot; subroutine.</p>
<p>By default, types your package imports are not re-exported:</p>

<pre>  package MyApp::Type::Library;
  use parent 'Specio::Exporter';
  use Specio::Declare;
  use Specio::Library::Builtins;
</pre>
<p>In this case, the types provided by Specio::Library::Builtins are not exported to packages which &quot;use MyApp::Type::Library&quot;.</p>
<p>You can explicitly ask for types to be re-exported:</p>

<pre>  package MyApp::Type::Library;
  use parent 'Specio::Exporter';
  use Specio::Declare;
  use Specio::Library::Builtins -reexport;
</pre>
<p>In this case, packages which &quot;use MyApp::Type::Library&quot; will get all the types from Specio::Library::Builtins as well as any types defined in &quot;MyApp::Type::Library&quot;.</p> <h2>ADDITIONAL EXPORTS</h2>
<p>If you want to export some additional subroutines from a package which has &quot;Specio::Exporter&quot; as its parent, define a sub named &quot;_also_export&quot;. This sub should return a <i>list</i> of subroutines defined in your package that should also be exported. These subs will be exported unconditionally to any package that uses your package.</p> <h2>COMBINING LIBRARIES WITH Specio::Subs</h2>
<p>You can combine loading libraries with subroutine generation using Specio::Subs by using &quot;_also_export&quot; and &quot;Specio::Subs::subs_installed_into&quot;:</p>

<pre>    package My::Library;
    use My::Library::Internal -reexport;
    use Specio::Library::Builtins -reexport;
    use Specio::Subs qw( My::Library::Internal Specio::Library::Builtins );
    sub _also_export {
        return Specio::Subs::subs_installed_into(__PACKAGE__);
    }
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
