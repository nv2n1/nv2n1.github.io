---
title: "Catalyst::Script::Create(3)"
name: "catalyst-script-create"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-script-create/"
description: "Catalyst::Script::Create – Create a new Catalyst Component"
---

<p>Catalyst::Script::Create – Create a new Catalyst Component</p> <h2>SYNOPSIS</h2>
<pre><code> myapp_create.pl [options] model|view|controller name [helper] [options]
 Options:
   --force        don't create a .new file where a file to be created exists
   --mechanize    use Test::WWW::Mechanize::Catalyst for tests if available
   --help         display this help and exits
 Examples:
   myapp_create.pl controller My::Controller
   myapp_create.pl controller My::Controller BindLex
   myapp_create.pl --mechanize controller My::Controller
   myapp_create.pl view My::View
   myapp_create.pl view MyView TT
   myapp_create.pl view TT TT
   myapp_create.pl model My::Model
   myapp_create.pl model SomeDB DBIC::Schema MyApp::Schema create=dynamic\
   dbi:SQLite:/tmp/my.db
   myapp_create.pl model AnotherDB DBIC::Schema MyApp::Schema create=static\
   dbi:Pg:dbname=foo root 4321
 See also:
   perldoc Catalyst::Manual
   perldoc Catalyst::Manual::Intro</code></pre><h2>DESCRIPTION</h2>
<p>Create a new Catalyst Component.</p>
<p>Existing component files are not overwritten. If any of the component files to be created already exist the file will be written with a '.new' suffix. This behavior can be suppressed with the &quot;--force&quot; option.</p> <h2>SEE ALSO</h2>
<p>Catalyst::ScriptRunner</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
