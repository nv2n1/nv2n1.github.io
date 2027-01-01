---
title: "File::Find::Object::Rule(3)"
name: "file-find-object-rule"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-object-rule/"
description: "File::Find::Object::Rule – Alternative interface to File::Find::Object"
---

<p>File::Find::Object::Rule – Alternative interface to File::Find::Object</p> <h2>VERSION</h2>
<p>version 0.0313</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Find::Object::Rule;
  # find all the subdirectories of a given directory
  my @subdirs = File::Find::Object::Rule-&gt;directory-&gt;in( $directory );
  # find all the .pm files in @INC
  my @files = File::Find::Object::Rule-&gt;file()
                              -&gt;name( '*.pm' )
                              -&gt;in( @INC );
  # as above, but without method chaining
  my $rule =  File::Find::Object::Rule-&gt;new;
  $rule-&gt;file;
  $rule-&gt;name( '*.pm' );
  my @files = $rule-&gt;in( @INC );</code></pre><h2>DESCRIPTION</h2>
<p>File::Find::Object::Rule is a friendlier interface to File::Find::Object . It allows you to build rules which specify the desired files and directories.</p>
<p><b>WARNING</b> : This module is a fork of version 0.30 of File::Find::Rule (which has been unmaintained for several years as of February, 2009), and may still have some bugs due to its reliance on File::Find'isms. As such it is considered Alpha software. Please report any problems with File::Find::Object::Rule to its RT CPAN Queue.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>A constructor. You need not invoke &quot;new&quot; manually unless you wish to, as each of the rule-making methods will auto-create a suitable object if called as class methods.</dd>
</dl> <h3>finder</h3>
<p>The File::Find::Object finder instance itself.</p> <h3>my @rules = @{$ffor-&gt;<b>rules()</b>};</h3>
<p>The rules to match against. For internal use only.</p> <h3>Matching Rules</h3>
<dl> 
<dt>&quot;name( @patterns )&quot;</dt> 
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
<dt>&quot;any( @rules )&quot;</dt> 
 
<dt>&quot;or( @rules )&quot;</dt> 
<dd>Allows shortcircuiting boolean evaluation as an alternative to the default and-like nature of combined rules. &quot;any&quot; and &quot;or&quot; are interchangeable.  <pre> # find avis, movs, things over 200M and empty files
 $rule-&gt;any( File::Find::Object::Rule-&gt;name( '*.avi', '*.mov' ),
             File::Find::Object::Rule-&gt;size( '&gt;200M' ),
             File::Find::Object::Rule-&gt;file-&gt;empty,
           );
    </pre> </dd> 
<dt>&quot;none( @rules )&quot;</dt> 
 
<dt>&quot;not( @rules )&quot;</dt> 
<dd>Negates a rule. (The inverse of &quot;any&quot;.) &quot;none&quot; and &quot;not&quot; are interchangeable.  <pre>  # files that aren't 8.3 safe
  $rule-&gt;file
       -&gt;not( $rule-&gt;new-&gt;name( qr/^[^.]{1,8}(\.[^.]{0,3})?$/ ) );
    </pre> </dd> 
<dt>&quot;prune&quot;</dt> 
<dd>Traverse no further. This rule always matches.</dd> 
<dt>&quot;discard&quot;</dt> 
<dd>Don't keep this file. This rule always matches.</dd> 
<dt>&quot;exec( \&amp;subroutine( $shortname, $path, $fullname ) )&quot;</dt> 
<dd>Allows user-defined rules. Your subroutine will be invoked with parameters of the name, the path you're in, and the full relative filename. In addition, $_ is set to the current short name, but its use is discouraged since as opposed to File::Find::Rule, File::Find::Object::Rule does not cd to the containing directory. <p>Return a true value if your rule matched.</p>  <pre> # get things with long names
 $rules-&gt;exec( sub { length &gt; 20 } );
    </pre> </dd> 
<dt>-&gt;grep( @specifiers );</dt> 
<dd>Opens a file and tests it each line at a time. <p>For each line it evaluates each of the specifiers, stopping at the first successful match. A specifier may be a regular expression or a subroutine. The subroutine will be invoked with the same parameters as an -&gt;exec subroutine.</p> <p>It is possible to provide a set of negative specifiers by enclosing them in anonymous arrays. Should a negative specifier match the iteration is aborted and the clause is failed. For example:</p>  <pre> $rule-&gt;grep( qr/^#!.*\bperl/, [ sub { 1 } ] );
    </pre> <p>Is a passing clause if the first line of a file looks like a perl shebang line.</p> </dd> 
<dt>&quot;maxdepth( $level )&quot;</dt> 
<dd>Descend at most $level (a non-negative integer) levels of directories below the starting point. <p>May be invoked many times per rule, but only the most recent value is used.</p> </dd> 
<dt>&quot;mindepth( $level )&quot;</dt> 
<dd>Do not apply any tests at levels less than $level (a non-negative integer).</dd> 
<dt>&quot;extras( \%extras )&quot;</dt> 
<dd>Specifies extra values to pass through to &quot;File::File::find&quot; as part of the options hash. <p>For example this allows you to specify following of symlinks like so:</p>  <pre> my $rule = File::Find::Object::Rule-&gt;extras({ follow =&gt; 1 });
    </pre> <p>May be invoked many times per rule, but only the most recent value is used.</p> </dd> 
<dt>&quot;relative&quot;</dt> 
<dd>Trim the leading portion of any path found</dd> 
<dt>&quot;not_*&quot;</dt> 
<dd>Negated version of the rule. An effective shortand related to ! in the procedural interface.  <pre> $foo-&gt;not_name('*.pl');
 $foo-&gt;not( $foo-&gt;new-&gt;name('*.pl' ) );
    </pre> </dd>
</dl> <h3>Query Methods</h3>
<dl> 
<dt>&quot;in( @directories )&quot;</dt> 
<dd>Evaluates the rule, returns a list of paths to matching files and directories.</dd> 
<dt>&quot;start( @directories )&quot;</dt> 
<dd>Starts a find across the specified directories. Matching items may then be queried using &quot;match&quot;. This allows you to use a rule as an iterator.  <pre> my $rule = File::Find::Object::Rule-&gt;file-&gt;name(&quot;*.jpeg&quot;)-&gt;start( &quot;/web&quot; );
 while ( my $image = $rule-&gt;match ) {
     ...
 }
    </pre> </dd> 
<dt>&quot;match&quot;</dt> 
<dd>Returns the next file which matches, false if there are no more.</dd>
</dl> <h3>Extensions</h3>
<p>Extension modules are available from CPAN in the File::Find::Object::Rule namespace. In order to use these extensions either use them directly:</p>

<pre> use File::Find::Object::Rule::ImageSize;
 use File::Find::Object::Rule::MMagic;
 # now your rules can use the clauses supplied by the ImageSize and
 # MMagic extension
</pre>
<p>or, specify that File::Find::Object::Rule should load them for you:</p>

<pre> use File::Find::Object::Rule qw( :ImageSize :MMagic );
</pre>
<p>For notes on implementing your own extensions, consult File::Find::Object::Rule::Extending</p> <h3>Further examples</h3>
<dl> 
<dt>Finding perl scripts</dt> 
<dd> <pre> my $finder = File::Find::Object::Rule-&gt;or
  (
   File::Find::Object::Rule-&gt;name( '*.pl' ),
   File::Find::Object::Rule-&gt;exec(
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
<dd> <pre> my $rule = File::Find::Object::Rule-&gt;new;
 $rule-&gt;or($rule-&gt;new
                -&gt;directory
                -&gt;name('CVS')
                -&gt;prune
                -&gt;discard,
           $rule-&gt;new);
    </pre> <p>Note here the use of a null rule. Null rules match anything they see, so the effect is to match (and discard) directories called 'CVS' or to match anything.</p> </dd>
</dl> <h2>TWO FOR THE PRICE OF ONE</h2>
<p>File::Find::Object::Rule also gives you a procedural interface. This is documented in File::Find::Object::Rule::Procedural</p> <h2>EXPORTS</h2> <h3>find</h3> <h3>rule</h3> <h2>Tests</h2> <h3>accessed</h3>
<p>Corresponds to &quot;-A&quot;.</p> <h3>ascii</h3>
<p>Corresponds to &quot;-T&quot;.</p> <h3>atime</h3>
<p>See &quot;stat tests&quot;.</p> <h3>binary</h3>
<p>Corresponds to &quot;-b&quot;.</p> <h3>blksize</h3>
<p>See &quot;stat tests&quot;.</p> <h3>block</h3>
<p>Corresponds to &quot;-b&quot;.</p> <h3>blocks</h3>
<p>See &quot;stat tests&quot;.</p> <h3>changed</h3>
<p>Corresponds to &quot;-C&quot;.</p> <h3>character</h3>
<p>Corresponds to &quot;-c&quot;.</p> <h3>ctime</h3>
<p>See &quot;stat tests&quot;.</p> <h3>dev</h3>
<p>See &quot;stat tests&quot;.</p> <h3>directory</h3>
<p>Corresponds to &quot;-d&quot;.</p> <h3>empty</h3>
<p>Corresponds to &quot;-z&quot;.</p> <h3>executable</h3>
<p>Corresponds to &quot;-x&quot;.</p> <h3>exists</h3>
<p>Corresponds to &quot;-e&quot;.</p> <h3>fifo</h3>
<p>Corresponds to &quot;-p&quot;.</p> <h3>file</h3>
<p>Corresponds to &quot;-f&quot;.</p> <h3>gid</h3>
<p>See &quot;stat tests&quot;.</p> <h3>ino</h3>
<p>See &quot;stat tests&quot;.</p> <h3>mode</h3>
<p>See &quot;stat tests&quot;.</p> <h3>modified</h3>
<p>Corresponds to &quot;-M&quot;.</p> <h3>mtime</h3>
<p>See &quot;stat tests&quot;.</p> <h3>nlink</h3>
<p>See &quot;stat tests&quot;.</p> <h3>r_executable</h3>
<p>Corresponds to &quot;-X&quot;.</p> <h3>r_owned</h3>
<p>Corresponds to &quot;-O&quot;.</p> <h3>nonempty</h3>
<p>A predicate that determines if the file is empty. Uses &quot;-s&quot;.</p> <h3>owned</h3>
<p>Corresponds to &quot;-o&quot;.</p> <h3>r_readable</h3>
<p>Corresponds to &quot;-R&quot;.</p> <h3>r_writeable</h3> <h3>r_writable</h3>
<p>Corresponds to &quot;-W&quot;.</p> <h3>rdev</h3>
<p>See &quot;stat tests&quot;.</p> <h3>readable</h3>
<p>Corresponds to &quot;-r&quot;.</p> <h3>setgid</h3>
<p>Corresponds to &quot;-g&quot;.</p> <h3>setuid</h3>
<p>Corresponds to &quot;-u&quot;.</p> <h3>size</h3>
<p>See stat tests.</p> <h3>socket</h3>
<p>Corresponds to &quot;-S&quot;.</p> <h3>sticky</h3>
<p>Corresponds to &quot;-k&quot;.</p> <h3>symlink</h3>
<p>Corresponds to &quot;-l&quot;.</p> <h3>uid</h3>
<p>See &quot;stat tests&quot;.</p> <h3>tty</h3>
<p>Corresponds to &quot;-t&quot;.</p> <h3><b>writable()</b></h3>
<p>Corresponds to &quot;-w&quot;.</p> <h2>BUGS</h2>
<p>The code relies on qr// compiled regexes, therefore this module requires perl version 5.005_03 or newer.</p>
<p>Currently it isn't possible to remove a clause from a rule object. If this becomes a significant issue it will be addressed.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; with input gained from this use.perl discussion: http://use.perl.org/~richardc/journal/6467</p>
<p>Additional proofreading and input provided by Kake, Greg McCarroll, and Andy Lester andy@petdance.com.</p>
<p>Ported to use File::Find::Object as File::Find::Object::Rule by Shlomi Fish.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004, 2006 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Object, Text::Glob, Number::Compare, <b><a href="/docs/linux/man/1-find/">find</a></b>(1)</p>
<p>If you want to know about the procedural interface, see File::Find::Object::Rule::Procedural, and if you have an idea for a neat extension, see File::Find::Object::Rule::Extending .</p>
<p>Path::Class::Rule Xs SEE ALSO contains a review of many directory traversal modules on CPAN, including File::Find::Object::Rule and File::Find::Rule (on which this module is based).</p> <h2>KNOWN BUGS</h2>
<p>The tests don't run successfully when directly inside an old Subversion checkout, due to the presence of &quot;.svn&quot; directories. &quot;./Build disttest&quot; or &quot;./Build distruntest&quot; run fine.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/File-Find-Object-Rule&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Find-Object-Rule&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/F/File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=File::Find::Object::Rule&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-find-object-rule at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-Find-Object-Rule&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule&gt;</p>

<pre>  git clone git://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Richard Clamp &lt;richardc@unixbeard.net&gt;</li> <li>Andy Lester andy@petdance.com.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Richard Clamp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
