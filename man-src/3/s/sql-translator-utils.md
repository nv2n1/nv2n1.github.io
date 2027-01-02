---
title: "SQL::Translator::Utils(3)"
name: "sql-translator-utils"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-utils/"
description: "SQL::Translator::Utils – SQL::Translator Utility functions"
---

<p>SQL::Translator::Utils – SQL::Translator Utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Utils qw(debug);
  debug("PKG: Bad things happened");</code></pre><h2>DESCSIPTION</h2>
<p>&quot;SQL::Translator::Utils&quot; contains utility functions designed to be used from the other modules within the &quot;SQL::Translator&quot; modules.</p>
<p>Nothing is exported by default.</p> <h2>EXPORTED FUNCTIONS AND CONSTANTS</h2> <h3>debug</h3>
<p>&quot;debug&quot; takes 0 or more messages, which will be sent to STDERR using &quot;warn&quot;. Occurances of the strings <i>PKG</i>, <i>SUB</i>, and <i>LINE</i> will be replaced by the calling package, subroutine, and line number, respectively, as reported by <a href="/docs/linux/man/1-caller/">caller</a>(1).</p>
<p>For example, from within &quot;foo&quot; in <i>SQL/Translator.pm</i>, at line 666:</p>

<pre>  debug(&quot;PKG: Error reading file at SUB/LINE&quot;);
</pre>
<p>Will warn</p>

<pre>  [SQL::Translator: Error reading file at foo/666]
</pre>
<p>The entire message is enclosed within &quot;[&quot; and &quot;]&quot; for visual clarity when STDERR is intermixed with STDOUT.</p> <h3>normalize_name</h3>
<p>&quot;normalize_name&quot; takes a string and ensures that it is suitable for use as an identifier. This means: ensure that it starts with a letter or underscore, and that the rest of the string consists of only letters, numbers, and underscores. A string that begins with something other than [a-zA-Z] will be prefixer with an underscore, and all other characters in the string will be replaced with underscores. Finally, a trailing underscore will be removed, because that's ugly.</p>

<pre>  normalize_name(&quot;Hello, world&quot;);
</pre>
<p>Produces:</p>

<pre>  Hello_world
</pre>
<p>A more useful example, from the &quot;SQL::Translator::Parser::Excel&quot; test suite:</p>

<pre>  normalize_name(&quot;silly field (with random characters)&quot;);
</pre>
<p>returns:</p>

<pre>  silly_field_with_random_characters
</pre> <h3>header_comment</h3>
<p>Create the header comment. Takes 1 mandatory argument (the producer classname), an optional comment character (defaults to $DEFAULT_COMMENT), and 0 or more additional comments, which will be appended to the header, prefixed with the comment character. If additional comments are provided, then a comment string must be provided ($DEFAULT_COMMENT is exported for this use). For example, this:</p>

<pre>  package My::Producer;
  use SQL::Translator::Utils qw(header_comment $DEFAULT_COMMENT);
  print header_comment(__PACKAGE__,
                       $DEFAULT_COMMENT,
                       &quot;Hi mom!&quot;);
</pre>
<p>produces:</p>

<pre>  --
  -- Created by My::Prodcuer
  -- Created on Fri Apr 25 06:56:02 2003
  --
  -- Hi mom!
  --
</pre>
<p>Note the gratuitous spacing.</p> <h3>parse_list_arg</h3>
<p>Takes a string, list or arrayref (all of which could contain comma-separated values) and returns an array reference of the values. All of the following will return equivalent values:</p>

<pre>  parse_list_arg('id');
  parse_list_arg('id', 'name');
  parse_list_arg( 'id, name' );
  parse_list_arg( [ 'id', 'name' ] );
  parse_list_arg( qw[ id name ] );
</pre> <h3>truncate_id_uniquely</h3>
<p>Takes a string ($desired_name) and int ($max_symbol_length). Truncates $desired_name to $max_symbol_length by including part of the hash of the full name at the end of the truncated name, giving a high probability that the symbol will be unique. For example,</p>

<pre>  truncate_id_uniquely( 'a' x 100, 64 )
  truncate_id_uniquely( 'a' x 99 . 'b', 64 );
  truncate_id_uniquely( 'a' x 99,  64 )
</pre>
<p>Will give three different results; specifically:</p>

<pre>  aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa_7f900025
  aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa_6191e39a
  aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa_8cd96af2
</pre> <h3>$DEFAULT_COMMENT</h3>
<p>This is the default comment string, '--' by default. Useful for &quot;header_comment&quot;.</p> <h3>parse_mysql_version</h3>
<p>Used by both Parser::MySQL and Producer::MySQL in order to provide a consistent format for both &quot;parser_args-&gt;{mysql_parser_version}&quot; and &quot;producer_args-&gt;{mysql_version}&quot; respectively. Takes any of the following version specifications:</p>

<pre>  5.0.3
  4.1
  3.23.2
  5
  5.001005  (perl style)
  30201     (mysql style)
</pre> <h3>parse_dbms_version</h3>
<p>Takes a version string (X.Y.Z) or perl style (XX.YYYZZZ) and a target ('perl' or 'native') transforms the string to the given target style. to</p> <h3>throw</h3>
<p>Throws the provided string as an object that will stringify back to the original string. This stops it from being mangled by Moo's &quot;isa&quot; code.</p> <h3>ex2err</h3>
<p>Wraps an attribute accessor to catch any exception raised using &quot;throw&quot; and store them in &quot;$self-&gt;error()&quot;, finally returning undef. A reference to this function can be passed directly to &quot;around&quot; in Moo.</p>

<pre>    around foo =&gt; \&amp;ex2err;
    around bar =&gt; sub {
        my ($orig, $self) = (shift, shift);
        return ex2err($orig, $self, @_) if @_;
        ...
    };
</pre> <h3>carp_ro</h3>
<p>Takes a field name and returns a reference to a function can be used around a read-only accessor to make it carp instead of die when passed an argument.</p> <h3>batch_alter_table_statements</h3>
<p>Takes diff and argument hashes as passed to batch_alter_table and an optional list of producer functions to call on the calling package. Returns the list of statements returned by the producer functions.</p>
<p>If no producer functions are specified, the following functions in the calling package are called:</p>
<dl> 
<dt>1. rename_table</dt> 
 
<dt>2. alter_drop_constraint</dt> 
 
<dt>3. alter_drop_index</dt> 
 
<dt>4. drop_field</dt> 
 
<dt>5. add_field</dt> 
 
<dt>5. alter_field</dt> 
 
<dt>6. rename_field</dt> 
 
<dt>7. alter_create_index</dt> 
 
<dt>8. alter_create_constraint</dt> 
 
<dt>9. alter_table</dt> 

</dl>
<p>If the corresponding array in the hash has any elements, but the caller doesn't implement that function, an exception is thrown.</p> <h2>AUTHORS</h2>
<p>Darren Chamberlain &lt;darren@cpan.org&gt;, Ken Y. Clark &lt;kclark@cpan.org&gt;.</p>
