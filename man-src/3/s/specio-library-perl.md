---
title: "Specio::Library::Perl(3)"
name: "specio-library-perl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-library-perl/"
description: "Specio::Library::Perl – Implements type constraint objects for some common Perl language things"
---

<p>Specio::Library::Perl – Implements type constraint objects for some common Perl language things</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>DESCRIPTION</h2>
<p>This library provides some additional string types for common cases.</p> <h3>PackageName</h3>
<p>A valid package name. Unlike the &quot;ClassName&quot; constraint from the Specio::Library::Builtins library, this package does not need to be loaded.</p>
<p>This type does allow Unicode characters.</p> <h3>ModuleName</h3>
<p>Same as &quot;PackageName&quot;.</p> <h3>DistName</h3>
<p>A valid distribution name like &quot;DBD-Pg&quot; Basically this is the same as a package name with the double-colons replaced by dashes. Note that there are some historical distribution names that don't fit this pattern, like &quot;CGI.pm&quot;.</p>
<p>This type does allow Unicode characters.</p> <h3>Identifier</h3>
<p>An Identifier is something that could be used as a symbol name or other identifier (filehandle, directory handle, subroutine name, format name, or label). It's what you put after the sigil (dollar sign, at sign, percent sign) in a variable name. Generally, it's a bunch of word characters not starting with a digit.</p>
<p>This type does allow Unicode characters.</p> <h3>SafeIdentifier</h3>
<p>This is just like an &quot;Identifier&quot; but it excludes the single-character variables underscore (&quot;_&quot;), &quot;a&quot;&lt; and &quot;b&quot;, as these are special variables to the Perl interpreter.</p> <h3>LaxVersionStr and StrictVersionStr</h3>
<p>Lax and strict version strings use the is_lax and is_strict methods from &quot;version&quot; to check if the given string would be a valid lax or strict version. version::Internals covers the details but basically: lax versions are everything you may do, and strict omit many of the usages best avoided.</p> <h3>CREDITS</h3>
<p>Much of the code and docs for this library comes from MooseX::Types::Perl, written by Ricardo SIGNES &lt;rjbs@cpan.org&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
