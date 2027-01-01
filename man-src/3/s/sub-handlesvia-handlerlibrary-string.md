---
title: "Sub::HandlesVia::HandlerLibrary::String(3)"
name: "sub-handlesvia-handlerlibrary-string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-string/"
description: "Sub::HandlesVia::HandlerLibrary::String – library of string-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::String – library of string-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'Str';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Str,
      handles_via =&gt; 'String',
      handles =&gt; {
        'my_append' =&gt; 'append',
        'my_chomp' =&gt; 'chomp',
        'my_chop' =&gt; 'chop',
        'my_clear' =&gt; 'clear',
        'my_cmp' =&gt; 'cmp',
        'my_cmpi' =&gt; 'cmpi',
        'my_contains' =&gt; 'contains',
        'my_contains_i' =&gt; 'contains_i',
        'my_ends_with' =&gt; 'ends_with',
        'my_ends_with_i' =&gt; 'ends_with_i',
        'my_eq' =&gt; 'eq',
        'my_eqi' =&gt; 'eqi',
        'my_fc' =&gt; 'fc',
        'my_ge' =&gt; 'ge',
        'my_gei' =&gt; 'gei',
        'my_get' =&gt; 'get',
        'my_gt' =&gt; 'gt',
        'my_gti' =&gt; 'gti',
        'my_inc' =&gt; 'inc',
        'my_lc' =&gt; 'lc',
        'my_le' =&gt; 'le',
        'my_lei' =&gt; 'lei',
        'my_length' =&gt; 'length',
        'my_lt' =&gt; 'lt',
        'my_lti' =&gt; 'lti',
        'my_match' =&gt; 'match',
        'my_match_i' =&gt; 'match_i',
        'my_ne' =&gt; 'ne',
        'my_nei' =&gt; 'nei',
        'my_prepend' =&gt; 'prepend',
        'my_replace' =&gt; 'replace',
        'my_replace_globally' =&gt; 'replace_globally',
        'my_reset' =&gt; 'reset',
        'my_set' =&gt; 'set',
        'my_starts_with' =&gt; 'starts_with',
        'my_starts_with_i' =&gt; 'starts_with_i',
        'my_substr' =&gt; 'substr',
        'my_trim' =&gt; 'trim',
        'my_uc' =&gt; 'uc',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>append( $tail )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Appends another string to the end of the current string and updates the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_append( 'bar' );
  say $object-&gt;attr; ## ==&gt; 'foobar'
</pre> <h3>chomp()</h3>
<p>Like &quot;chomp&quot; from perlfunc.</p> <h3>chop()</h3>
<p>Like &quot;chop&quot; from perlfunc.</p> <h3>clear()</h3>
<p>Sets the string to the empty string.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_clear;
  say $object-&gt;attr; ## nothing
</pre> <h3>cmp( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr cmp $str&quot;.</p> <h3>cmpi( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) cmp fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>contains( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string contains $str.</p> <h3>contains_i( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string contains $str case-insensitvely.</p> <h3>ends_with( $tail )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string ends with $tail.</p> <h3>ends_with_i( $tail )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string ends with $tail case-insensitvely.</p> <h3>eq( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr eq $str&quot;.</p> <h3>eqi( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) eq fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>fc()</h3>
<p>Returns fc($object-&gt;attr).</p> <h3>ge( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr ge $str&quot;.</p> <h3>gei( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) ge fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>get()</h3>
<p>Gets the current value of the string.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  say $object-&gt;my_get; ## ==&gt; 'foo'
</pre> <h3>gt( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr gt $str&quot;.</p> <h3>gti( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) gt fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>inc()</h3>
<p>Performs &quot;++&quot; on the string.</p> <h3>lc()</h3>
<p>Returns lc($object-&gt;attr).</p> <h3>le( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr le $str&quot;.</p> <h3>lei( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) le fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>length()</h3>
<p>Like &quot;length&quot; from perlfunc.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  say $object-&gt;my_length; ## ==&gt; 3
</pre> <h3>lt( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr lt $str&quot;.</p> <h3>lti( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) lt fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>match( $regexp )</h3>
<p>Arguments: <b>Str|RegexpRef</b>.</p>
<p>Returns true iff the string matches the regexp.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  if ( $object-&gt;my_match( '^f..$' ) ) {
    say 'matched!';
  }
</pre> <h3>match_i( $regexp )</h3>
<p>Arguments: <b>Str|RegexpRef</b>.</p>
<p>Returns true iff the string matches the regexp case-insensitively.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  if ( $object-&gt;my_match_i( '^F..$' ) ) {
    say 'matched!';
  }
</pre> <h3>ne( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;$object-&gt;attr ne $str&quot;.</p> <h3>nei( $str )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns &quot;fc($object-&gt;attr) ne fc($str)&quot;. Uses &quot;lc&quot; instead of &quot;fc&quot; in versions of Perl older than 5.16.</p> <h3>prepend( $head )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Prepends another string to the start of the current string and updates the attribute.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_prepend( 'bar' );
  say $object-&gt;attr; ## ==&gt; 'barfoo'
</pre> <h3>&quot;replace( $regexp, $replacement )&quot;</h3>
<p>Arguments: <b>Str|RegexpRef</b>, <b>Str|CodeRef</b>.</p>
<p>Replaces the first regexp match within the string with the replacement string.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_replace( 'o' =&gt; 'a' );
  say $object-&gt;attr; ## ==&gt; 'fao'
  my $object2 = My::Class-&gt;new( attr =&gt; 'foo' );
  $object2-&gt;my_replace( qr/O/i =&gt; sub { return 'e' } );
  say $object2-&gt;attr; ## ==&gt; 'feo'
</pre> <h3>&quot;replace_globally( $regexp, $replacement )&quot;</h3>
<p>Arguments: <b>Str|RegexpRef</b>, <b>Str|CodeRef</b>.</p>
<p>Replaces the all regexp matches within the string with the replacement string.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_replace_globally( 'o' =&gt; 'a' );
  say $object-&gt;attr; ## ==&gt; 'faa'
  my $object2 = My::Class-&gt;new( attr =&gt; 'foo' );
  $object2-&gt;my_replace_globally( qr/O/i =&gt; sub { return 'e' } );
  say $object2-&gt;attr; ## ==&gt; 'fee'
</pre> <h3>reset()</h3>
<p>Resets the attribute to its default value, or an empty string if it has no default.</p> <h3>set( $value )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Sets the string to a new value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; 'foo' );
  $object-&gt;my_set( 'bar' );
  say $object-&gt;attr; ## ==&gt; 'bar'
</pre> <h3>starts_with( $head )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string starts with $head.</p> <h3>starts_with_i( $head )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Returns true iff the string starts with $head case-insensitvely.</p> <h3>&quot;substr( $start, $length?, $replacement? )&quot;</h3>
<p>Arguments: <b>Int</b>, <b>Optional[Int]</b>, <b>Optional[Str]</b>.</p>
<p>Like &quot;substr&quot; from perlfunc, but is not an lvalue.</p> <h3>trim()</h3>
<p>Like &quot;trim&quot; from builtin, but in-place.</p> <h3>uc()</h3>
<p>Returns uc($object-&gt;attr).</p> <h2>EXTENDED EXAMPLES</h2> <h3>Using eq for Enum</h3>
<pre>  use strict;
  use warnings;
  
  package My::Person {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard qw( Str Enum );
    
    has name =&gt; (
      is =&gt; 'ro',
      isa =&gt; Str,
      required =&gt; 1,
    );
    
    has status =&gt; (
      is =&gt; 'rwp',
      isa =&gt; Enum[ 'alive', 'dead' ],
      handles_via =&gt; 'String',
      handles =&gt; {
        is_alive =&gt; [ eq  =&gt; 'alive' ],
        is_dead  =&gt; [ eq  =&gt; 'dead' ],
        kill     =&gt; [ set =&gt; 'dead' ],
      },
      default =&gt; 'alive',
    );
    
    # Note: method modifiers work on delegated methods
    #
    before kill =&gt; sub {
      my $self = shift;
      warn &quot;overkill&quot; if $self-&gt;is_dead;
    };
  }
  
  my $bob = My::Person-&gt;new( name =&gt; 'Robert' );
  say $bob-&gt;is_alive; ## ==&gt; true
  say $bob-&gt;is_dead;  ## ==&gt; false
  $bob-&gt;kill;
  say $bob-&gt;is_alive; ## ==&gt; false
  say $bob-&gt;is_dead;  ## ==&gt; true
</pre>
<p>See also MooX::Enumeration and MooseX::Enumeration.</p> <h3>Match with curried regexp</h3>
<pre>  use strict;
  use warnings;
  
  package My::Component {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard qw( Str Int );
    
    has id =&gt; (
      is =&gt; 'ro',
      isa =&gt; Int,
      required =&gt; 1,
    );
    
    has name =&gt; (
      is =&gt; 'ro',
      isa =&gt; Str,
      required =&gt; 1,
      handles_via =&gt; 'String',
      handles =&gt; {
        name_is_safe_filename =&gt; [ match =&gt; qr/\A[A-Za-z0-9]+\z/ ],
        _lc_name =&gt; 'lc',
      },
    );
    
    sub config_filename {
      my $self = shift;
      if ( $self-&gt;name_is_safe_filename ) {
        return sprintf( '%s.ini', $self-&gt;_lc_name );
      }
      return sprintf( 'component-%d.ini', $self-&gt;id );
    }
  }
  
  my $foo = My::Component-&gt;new( id =&gt; 42, name =&gt; 'Foo' );
  say $foo-&gt;config_filename; ## ==&gt; 'foo.ini'
  
  my $bar4 = My::Component-&gt;new( id =&gt; 99, name =&gt; 'Bar #4' );
  say $bar4-&gt;config_filename; ## ==&gt; 'component-99.ini'
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
