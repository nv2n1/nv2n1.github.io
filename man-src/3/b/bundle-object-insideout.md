---
title: "Bundle::Object::InsideOut(3)"
name: "bundle-object-insideout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bundle-object-insideout/"
description: "Bundle::Object::InsideOut – A bundle of modules for full Object::InsideOut support"
---

<p>Bundle::Object::InsideOut – A bundle of modules for full Object::InsideOut support</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MCPAN -e "install Bundle::Object::InsideOut"</code></pre><h2>CONTENTS</h2>
<p>Test::Harness 3.42 - Used for module testing</p>
<p>Test::Simple 1.302140 - Used for module testing</p>
<p>Scalar::Util 1.50 - Used by Object::InsideOut</p>
<p>Pod::Escapes 1.07 - Used by Pod::Simple</p>
<p>Pod::Simple 3.35 - Used by Test::Pod</p>
<p>Test::Pod 1.52 - Checks POD syntax</p>
<p>Devel::Symdump 2.18 - Used by Pod::Coverage</p>
<p>File::Spec 3.75 - Used by Pod::Parser</p>
<p>Pod::Parser 1.63 - Used by Pod::Coverage</p>
<p>Pod::Coverage 0.23 - Used by Test::Pod::Coverage</p>
<p>Test::Pod::Coverage 1.10 - Tests POD coverage</p>
<p>threads 2.22 - Support for threads</p>
<p>threads::shared 1.58 - Support for sharing objects between threads</p>
<p>Want 0.29 - :lvalue accessor support</p>
<p>Data::Dumper 2.172 - Object serialization support</p>
<p>Storable 3.11 - Object serialization support</p>
<p>Devel::StackTrace 2.03 - Used by Exception::Class</p>
<p>Class::Data::Inheritable 0.08 - Used by Exception::Class</p>
<p>Exception::Class 1.44 - Error handling</p>
<p>Object::InsideOut 4.05 - Inside-out object support</p>
<p>URI 1.74 - Used by LWP::UserAgent</p>
<p>HTML::Tagset 3.20 - Used by LWP::UserAgent</p>
<p>HTML::Parser 3.72 - Used by LWP::UserAgent</p>
<p>LWP::UserAgent 6.36 - Used by Math::Random::MT::Auto</p>
<p>Win32::API 0.82 - Used by Math::Random::MT::Auto (Win XP only)</p>
<p>Math::Random::MT::Auto 6.23 - Support for :SECURE mode</p> <h2>DESCRIPTION</h2>
<p>This bundle includes all the modules used to test and support Object::InsideOut.</p> <h2>CAVEATS</h2>
<p>For ActivePerl on Win XP, if Win32::API doesn't install using CPAN, then try installing it using PPM:</p>

<pre> ppm install Win32-API
</pre>
<p>Obviously, Win32::API will not install on all platforms - just Windows and Cygwin.</p> <h2>AUTHOR</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 - 2012 Jerry D. Hedden. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
