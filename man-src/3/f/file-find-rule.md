---
title: "File::Find::Rule(3)"
name: "file-find-rule"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-rule/"
description: "File::Find::Rule – Alternative interface to File::Find"
---

<p>File::Find::Rule – Alternative interface to File::Find</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Find::Rule;
  # find all the subdirectories of a given directory
  my @subdirs = File::Find::Rule-&gt;directory-&gt;in( $directory );
  # find all the .pm files in @INC
  my @files = File::Find::Rule-&gt;file()
                              -&gt;name( '*.pm' )
                              -&gt;in( @INC );
  # as above, but without method chaining
  my $rule =  File::Find::Rule-&gt;new;
  $rule-&gt;file;
  $rule-&gt;name( '*.pm' );
  my @files = $rule-&gt;in( @INC );</code></pre><h2>DESCRIPTION</h2>
<p>File::Find::Rule is a friendlier interface to File::Find. It allows you to build rules which specify the desired files and directories.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>A constructor. You need not invoke &quot;new&quot; manually unless you wish to, as each of the rule-making methods will auto-create a suitable object if called as class methods.</dd>
</dl> <h3>Matching Rules</h3>
<dl> 
<dt>name( @patterns )</dt> 
<dd>Specifies names that should match. May be globs or regular expressions.  <pre> $set-&gt;name( '*.mp3', '*.ogg' ); # mp3s or oggs
 $set-&gt;name( qr/\.(mp3|ogg)$/ ); # the same as a regex
 $set-&gt;name( 'foo.bar' );        # just things named foo.bar
    </pre> </dd> 
<dt>-X tests</dt> 
<dd>Synonyms are provided for each of the -X tests. See &quot;-X&quot; in perlfunc for details. None of these methods take arguments.  <pre>  Test | Method               Test |  Method
 ------|-------------        ------|----------------
   -r  |  readable             -R  |  r_readable
   -w  |  writeable            -W  |  r_writeable
   -w  |  writable             -W  |  r_writable
   -x  |  executable           -X  |  r_executable
   -o  |  owned                -O  |  r_owned
       |                           |
   -e  |  exists               -f  |  file
   -z  |  empty                -d  |  directory
   -s  |  nonempty             -l  |  symlink
       |                       -p  |  fifo
   -u  |  setuid               -S  |  socket
   -g  |  setgid               -b  |  block
   -k  |  sticky               -c  |  character
       |                       -t  |  tty
   -M  |  modified                 |
   -A  |  accessed             -T  |  ascii
   -C  |  changed              -B  |  binary
    </pre> <p>Though some tests are fairly meaningless as binary flags (&quot;modified&quot;, &quot;accessed&quot;, &quot;changed&quot;), they have been included for completeness.</p>  <pre> # find nonempty files
 $rule-&gt;file,
      -&gt;nonempty;
    </pre> </dd> 
<dt>stat tests</dt> 
<dd>The following &quot;stat&quot; based methods are provided: &quot;dev&quot;, &quot;ino&quot;, &quot;mode&quot;, &quot;nlink&quot;, &quot;uid&quot;, &quot;gid&quot;, &quot;rdev&quot;, &quot;size&quot;, &quot;atime&quot;, &quot;mtime&quot;, &quot;ctime&quot;, &quot;blksize&quot;, and &quot;blocks&quot;. See &quot;stat&quot; in perlfunc for details. <p>Each of these can take a number of targets, which will follow Number::Compare semantics.</p>  <pre> $rule-&gt;size( 7 );         # exactly 7
 $rule-&gt;size( &quot;&gt;7Ki&quot; );    # larger than 7 * 1024 * 1024 bytes
 $rule-&gt;size( &quot;&gt;=7&quot; )
      -&gt;size( &quot;&lt;=90&quot; );    # between 7 and 90, inclusive
 $rule-&gt;size( 7, 9, 42 );  # 7, 9 or 42
    </pre> </dd> 
<dt>any( @rules )</dt> 
 
<dt>or( @rules )</dt> 
<dd>Allows shortcircuiting boolean evaluation as an alternative to the default and-like nature of combined rules. &quot;any&quot; and &quot;or&quot; are interchangeable.  <pre> # find avis, movs, things over 200M and empty files
 $rule-&gt;any( File::Find::Rule-&gt;name( '*.avi', '*.mov' ),
             File::Find::Rule-&gt;size( '&gt;200M' ),
             File::Find::Rule-&gt;file-&gt;empty,
           );
    </pre> </dd> 
<dt>none( @rules )</dt> 
 
<dt>not( @rules )</dt> 
<dd>Negates a rule. (The inverse of &quot;any&quot;.) &quot;none&quot; and &quot;not&quot; are interchangeable.  <pre>  # files that aren't 8.3 safe
  $rule-&gt;file
       -&gt;not( $rule-&gt;new-&gt;name( qr/^[^.]{1,8}(\.[^.]{0,3})?$/ ) );
    </pre> </dd> 
<dt>&quot;prune&quot;</dt> 
<dd>Traverse no further. This rule always matches.</dd> 
<dt>&quot;discard&quot;</dt> 
<dd>Don't keep this file. This rule always matches.</dd> 
<dt>&quot;exec( \&amp;subroutine( $shortname, $path, $fullname ) )&quot;</dt> 
<dd>Allows user-defined rules. Your subroutine will be invoked with $_ set to the current short name, and with parameters of the name, the path you're in, and the full relative filename. <p>Return a true value if your rule matched.</p>  <pre> # get things with long names
 $rules-&gt;exec( sub { length &gt; 20 } );
    </pre> </dd> 
<dt>grep( @specifiers )</dt> 
<dd>Opens a file and tests it each line at a time. <p>For each line it evaluates each of the specifiers, stopping at the first successful match. A specifier may be a regular expression or a subroutine. The subroutine will be invoked with the same parameters as an -&gt;exec subroutine.</p> <p>It is possible to provide a set of negative specifiers by enclosing them in anonymous arrays. Should a negative specifier match the iteration is aborted and the clause is failed. For example:</p>  <pre> $rule-&gt;grep( qr/^#!.*\bperl/, [ sub { 1 } ] );
    </pre> <p>Is a passing clause if the first line of a file looks like a perl shebang line.</p> </dd> 
<dt>maxdepth( $level )</dt> 
<dd>Descend at most $level (a non-negative integer) levels of directories below the starting point. <p>May be invoked many times per rule, but only the most recent value is used.</p> </dd> 
<dt>mindepth( $level )</dt> 
<dd>Do not apply any tests at levels less than $level (a non-negative integer).</dd> 
<dt>extras( \%extras )</dt> 
<dd>Specifies extra values to pass through to &quot;File::File::find&quot; as part of the options hash. <p>For example this allows you to specify following of symlinks like so:</p>  <pre> my $rule = File::Find::Rule-&gt;extras({ follow =&gt; 1 });
    </pre> <p>May be invoked many times per rule, but only the most recent value is used.</p> </dd> 
<dt>&quot;relative&quot;</dt> 
<dd>Trim the leading portion of any path found</dd> 
<dt>&quot;canonpath&quot;</dt> 
<dd>Normalize paths found using &quot;File::Spec-&quot;canonpath&gt;. This will return paths with a file-seperator that is native to your OS (as determined by File::Spec), <br/> instead of the default &quot;/&quot;. <p>For example, this will return &quot;tmp/foobar&quot; on Unix-ish OSes and &quot;tmp\foobar&quot; on Win32.</p> </dd> 
<dt>&quot;not_*&quot;</dt> 
<dd>Negated version of the rule. An effective shortand related to ! in the procedural interface.  <pre> $foo-&gt;not_name('*.pl');
 $foo-&gt;not( $foo-&gt;new-&gt;name('*.pl' ) );
    </pre> </dd>
</dl> <h3>Query Methods</h3>
<dl> 
<dt>in( @directories )</dt> 
<dd>Evaluates the rule, returns a list of paths to matching files and directories.</dd> 
<dt>start( @directories )</dt> 
<dd>Starts a find across the specified directories. Matching items may then be queried using &quot;match&quot;. This allows you to use a rule as an iterator.  <pre> my $rule = File::Find::Rule-&gt;file-&gt;name(&quot;*.jpeg&quot;)-&gt;start( &quot;/web&quot; );
 while ( defined ( my $image = $rule-&gt;match ) ) {
     ...
 }
    </pre> </dd> 
<dt>&quot;match&quot;</dt> 
<dd>Returns the next file which matches, false if there are no more.</dd>
</dl> <h3>Extensions</h3>
<p>Extension modules are available from CPAN in the File::Find::Rule namespace. In order to use these extensions either use them directly:</p>

<pre> use File::Find::Rule::ImageSize;
 use File::Find::Rule::MMagic;
 # now your rules can use the clauses supplied by the ImageSize and
 # MMagic extension
</pre>
<p>or, specify that File::Find::Rule should load them for you:</p>

<pre> use File::Find::Rule qw( :ImageSize :MMagic );
</pre>
<p>For notes on implementing your own extensions, consult File::Find::Rule::Extending</p> <h3>Further examples</h3>
<dl> 
<dt>Finding perl scripts</dt> 
<dd> <pre> my $finder = File::Find::Rule-&gt;or
  (
   File::Find::Rule-&gt;name( '*.pl' ),
   File::Find::Rule-&gt;exec(
                          sub {
                              if (open my $fh, $_) {
                                  my $shebang = &lt;$fh&gt;;
                                  close $fh;
                                  return $shebang =~ /^#!.*\bperl/;
                              }
                              return 0;
                          } ),
  );
    </pre> <p>Based upon this message http://use.perl.org/comments.pl?sid=7052&amp;cid=10842</p> </dd> 
<dt>ignore CVS directories</dt> 
<dd> <pre> my $rule = File::Find::Rule-&gt;new;
 $rule-&gt;or($rule-&gt;new
                -&gt;directory
                -&gt;name('CVS')
                -&gt;prune
                -&gt;discard,
           $rule-&gt;new);
    </pre> <p>Note here the use of a null rule. Null rules match anything they see, so the effect is to match (and discard) directories called 'CVS' or to match anything.</p> </dd>
</dl> <h2>TWO FOR THE PRICE OF ONE</h2>
<p>File::Find::Rule also gives you a procedural interface. This is documented in File::Find::Rule::Procedural</p> <h2>EXPORTS</h2>
<p>&quot;find&quot;, &quot;rule&quot;</p> <h2>TAINT MODE INTERACTION</h2>
<p>As of 0.32 File::Find::Rule doesn't capture the current working directory in a taint-unsafe manner. File::Find itself still does operations that the taint system will flag as insecure but you can use the &quot;extras&quot; feature to ask File::Find to internally &quot;untaint&quot; file paths with a regex like so:</p>

<pre>    my $rule = File::Find::Rule-&gt;extras({ untaint =&gt; 1 });
</pre>
<p>Please consult File::Find's documentation for &quot;untaint&quot;, &quot;untaint_pattern&quot;, and &quot;untaint_skip&quot; for more information.</p> <h2>BUGS</h2>
<p>The code makes use of the &quot;our&quot; keyword and as such requires perl version 5.6.0 or newer.</p>
<p>Currently it isn't possible to remove a clause from a rule object. If this becomes a significant issue it will be addressed.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; with input gained from this use.perl discussion: http://use.perl.org/~richardc/journal/6467</p>
<p>Additional proofreading and input provided by Kake, Greg McCarroll, and Andy Lester andy@petdance.com.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004, 2006, 2009, 2011 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find, Text::Glob, Number::Compare, <b><a href="/docs/linux/man/1-find/">find</a></b>(1)</p>
<p>If you want to know about the procedural interface, see File::Find::Rule::Procedural, and if you have an idea for a neat extension File::Find::Rule::Extending</p>
