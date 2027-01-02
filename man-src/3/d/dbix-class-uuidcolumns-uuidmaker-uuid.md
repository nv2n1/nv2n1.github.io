---
title: "DBIx::Class::UUIDColumns::UUIDMaker::UUID(3)"
name: "dbix-class-uuidcolumns-uuidmaker-uuid"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-uuidcolumns-uuidmaker-uuid/"
description: "DBIx::Class::UUIDColumns::UUIDMaker::UUID – Create uuids using UUID"
---

<p>DBIx::Class::UUIDColumns::UUIDMaker::UUID – Create uuids using UUID</p> <h2>SYNOPSIS</h2>
<pre><code>  package Artist;
  __PACKAGE__-&gt;load_components(qw/UUIDColumns Core DB/);
  __PACKAGE__-&gt;uuid_columns( 'artist_id' );
  __PACKAGE__-&gt;uuid_class('::UUID');</code></pre><h2>DESCRIPTION</h2>
<p>This DBIx::Class::UUIDColumns::UUIDMaker subclass uses UUID to generate uuid strings in the following format:</p>

<pre>  098f2470-bae0-11cd-b579-08002b30bfeb
</pre> <h2>METHODS</h2> <h3>as_string</h3>
<p>Returns the new uuid as a string.</p> <h2>SEE ALSO</h2>
<p>UUID</p> <h2>AUTHOR</h2>
<p>Chris Laco &lt;claco@chrislaco.com&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
