---
title: "DBIx::Class::UUIDColumns::UUIDMaker(3)"
name: "dbix-class-uuidcolumns-uuidmaker"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-uuidcolumns-uuidmaker/"
description: "DBIx::Class::UUIDColumns::UUIDMaker – UUID wrapper module"
---

<p>DBIx::Class::UUIDColumns::UUIDMaker – UUID wrapper module</p> <h2>SYNOPSIS</h2>
<pre><code>  package CustomUUIDMaker;
  use base qw/DBIx::Class::UUIDColumns::UUIDMaker/;
  sub as_string {
    my $uuid;
    ...magic incantations...
    return $uuid;
  };</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Class::UUIDColumns::UUIDMaker is a base class used by the various uuid generation subclasses.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>Returns the new uuid as a string.</p> <h3>new</h3>
<p>Returns a new uuid maker subclass.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::UUIDColumns, DBIx::Class::UUIDColumns::UUIDMaker::UUID, DBIx::Class::UUIDColumns::UUIDMaker::APR::UUID, DBIx::Class::UUIDColumns::UUIDMaker::Data::UUID, DBIx::Class::UUIDColumns::UUIDMaker::Win32::Guidgen, DBIx::Class::UUIDColumns::UUIDMaker::Win32API::GUID, DBIx::Class::UUIDColumns::UUIDMaker::Data::Uniqid</p> <h2>AUTHOR</h2>
<p>Chris Laco &lt;claco@chrislaco.com&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
