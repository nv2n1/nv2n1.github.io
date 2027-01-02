---
title: "Jifty::DBI::Filter::YAML(3)"
name: "jifty-dbi-filter-yaml"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-yaml/"
description: "Jifty::DBI::Filter::YAML – This filter stores arbitrary Perl via YAML"
---

<p>Jifty::DBI::Filter::YAML – This filter stores arbitrary Perl via YAML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Jifty::DBI::Record schema {
      column my_data =&gt;
          type is 'text',
          filters are qw/ Jifty::DBI::Filter::YAML /;
  };
  my $thing = __PACKAGE__-&gt;new;
  $thing-&gt;create( my_data =&gt; { foo =&gt; 'bar', baz =&gt; [ 1, 2, 3 ] } );
  my $my_data = $thing-&gt;my_data;
  while (my ($key, $value) = %$my_data) {
      # do something...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This filter provides the ability to store arbitrary data structures into a database column using YAML. This is very similar to the Jifty::DBI::Filter::Storable filter except that the YAML format remains human-readable in the database. You can store virtually any Perl data, scalar, hash, array, or object into the database using this filter.</p>
<p>In addition, YAML (at least the storage of scalars, hashes, and arrays) is compatible with data structures written in other languages, so you may store or read data between applications written in different languages.</p> <h2>METHODS</h2> <h3>encode</h3>
<p>This method is used to encode the Perl data structure into YAML formatted text.</p> <h3>decode</h3>
<p>This method is used to decode the YAML formatted text from the database into the Perl data structure.</p> <h2>IMPLEMENTATION</h2>
<p>This class will attempt to use YAML::Syck if it is available and then fall back upon YAML. This has been done because the Syck library is written in C and is considerably faster.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, YAML, YAML::Syck</p> <h2>AUTHOR</h2>
<p>Andrew Sterling Hanenkamp &lt;hanenkamp@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software and may be modified or distributed under the same terms as Perl itself.</p>
