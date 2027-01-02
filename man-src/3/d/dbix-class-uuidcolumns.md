---
title: "DBIx::Class::UUIDColumns(3)"
name: "dbix-class-uuidcolumns"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-uuidcolumns/"
description: "DBIx::Class::UUIDColumns – Implicit uuid columns"
---

<p>DBIx::Class::UUIDColumns – Implicit uuid columns</p> <h2>SYNOPSIS</h2>
<p>In your DBIx::Class table class:</p><pre><code>  __PACKAGE__-&gt;load_components(qw/UUIDColumns ... Core/);
  __PACKAGE__-&gt;uuid_columns('artist_id');</code></pre><p>Note: The component needs to be loaded before Core.</p><h2>DESCRIPTION</h2>
<p>This DBIx::Class component resembles the behaviour of Class::DBI::UUID, to make some columns implicitly created as uuid.</p>
<p>When loaded, &quot;UUIDColumns&quot; will search for a suitable uuid generation module from the following list of supported modules:</p>

<pre>  Data::UUID
  APR::UUID*
  UUID
  Win32::Guidgen
  Win32API::GUID
</pre>
<p>If no supporting module can be found, an exception will be thrown.</p>
<p>*APR::UUID will not be loaded under OpenBSD due to an as yet unidentified XS issue.</p>
<p>If you would like to use a specific module, you can set &quot;uuid_class&quot;:</p>

<pre>  __PACKAGE__-&gt;uuid_class('::Data::UUID');
  __PACKAGE__-&gt;uuid_class('MyUUIDGenerator');
</pre> <h2>METHODS</h2> <h3>get_uuid</h3>
<p>Returns a uuid string from the current uuid_maker.</p> <h3>insert</h3>
<p>Inserts a new uuid string into each column in &quot;uuid_columns&quot;.</p> <h3>uuid_columns</h3>
<p>Gets/sets the list of columns to be filled with uuids during insert.</p>

<pre>  __PACKAGE__-&gt;uuid_columns('artist_id');
</pre> <h3>uuid_class</h3>
<p>Takes the name of a UUIDMaker subclass to be used for uuid value generation. This can be a fully qualified class name, or a shortcut name starting with :: that matches one of the available DBIx::Class::UUIDColumns::UUIDMaker subclasses:</p>

<pre>  __PACKAGE__-&gt;uuid_class('CustomUUIDGenerator');
  # loads CustomeUUIDGenerator
  __PACKAGE__-&gt;uuid_class('::Data::UUID');
  # loads DBIx::Class::UUIDMaker::Data::UUID;
</pre>
<p>Note that &quot;uuid_class&quot; checks to see that the specified class isa DBIx::Class::UUIDColumns::UUIDMaker subclass and throws and exception if it isn't.</p> <h3>uuid_maker</h3>
<p>Returns the current UUIDMaker instance for the given module.</p>

<pre>  my $uuid = __PACKAGE__-&gt;uuid_maker-&gt;as_string;
</pre> <h2>SEE ALSO</h2>
<p>DBIx::Class::UUIDColumns::UUIDMaker</p> <h2>AUTHOR</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p> <h2>CONTRIBUTERS</h2>
<p>Chris Laco &lt;claco@chrislaco.com&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
