---
title: "DBIx::Class::UUIDColumns::UUIDMaker::Win32::Guidgen(3)"
name: "dbix-class-uuidcolumns-uuidmaker-win32-guidgen"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-uuidcolumns-uuidmaker-win32-guidgen/"
description: "DBIx::Class::UUIDColumns::UUIDMaker::Win32::Guidgen – Create uuids using Win32::Guidgen"
---

<p>DBIx::Class::UUIDColumns::UUIDMaker::Win32::Guidgen – Create uuids using Win32::Guidgen</p> <h2>SYNOPSIS</h2>
<pre><code>  package Artist;
  __PACKAGE__-&gt;load_components(qw/UUIDColumns Core DB/);
  __PACKAGE__-&gt;uuid_columns( 'artist_id' );
  __PACKAGE__-&gt;uuid_class('::Win32::Guidgen');</code></pre><h2>DESCRIPTION</h2>
<p>This DBIx::Class::UUIDColumns::UUIDMaker subclass uses Win32::Guidgen to generate uuid strings in the following format:</p>

<pre>  098f2470-bae0-11cd-b579-08002b30bfeb
</pre> <h2>METHODS</h2> <h3>as_string</h3>
<p>Returns the new uuid as a string.</p> <h2>SEE ALSO</h2>
<p>Win32::Guidgen</p> <h2>AUTHOR</h2>
<p>Chris Laco &lt;claco@chrislaco.com&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
