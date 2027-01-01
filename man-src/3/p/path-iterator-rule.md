---
title: "Path::Iterator::Rule(3)"
name: "path-iterator-rule"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-iterator-rule/"
description: "Path::Iterator::Rule – Iterative, recursive file finder"
---

<p>Path::Iterator::Rule – Iterative, recursive file finder</p> <h2>VERSION</h2>
<p>version 1.015</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Iterator::Rule;
  my $rule = Path::Iterator::Rule-&gt;new; # match anything
  $rule-&gt;file-&gt;size("&gt;10k");         # add/chain rules
  # iterator interface
  my $next = $rule-&gt;iter( @dirs );
  while ( defined( my $file = $next-&gt;() ) ) {
    ...
  }
  # list interface
  for my $file ( $rule-&gt;all( @dirs ) ) {
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module iterates over files and directories to identify ones matching a user-defined set of rules. The API is based heavily on File::Find::Rule, but with more explicit distinction between matching rules and options that influence how directories are searched. A &quot;Path::Iterator::Rule&quot; object is a collection of rules (match criteria) with methods to add additional criteria. Options that control directory traversal are given as arguments to the method that generates an iterator.</p>
<p>Here is a summary of features for comparison to other file finding modules:</p>
<ul> <li>provides many &quot;helper&quot; methods for specifying rules</li> <li>offers (lazy) iterator and flattened list interfaces</li> <li>custom rules implemented with callbacks</li> <li>breadth-first (default) or pre- or post-order depth-first searching</li> <li>follows symlinks (by default, but can be disabled)</li> <li>directories visited only once (no infinite loop; can be disabled)</li> <li>doesn't chdir during operation</li> <li>provides an API for extensions</li>
</ul>
<p>As a convenience, the PIR module is an empty subclass of this one that is less arduous to type for one-liners.</p>
<p><b>Note</b>: paths are constructed with unix-style forward-slashes for efficiency rather than using File::Spec. If proper path separators are needed, call canonpath on the search results.</p> <h2>USAGE</h2> <h3>Constructors</h3>
<p><i></i><i>&quot;new&quot;</i><i></i></p>

<pre>  my $rule = Path::Iterator::Rule-&gt;new;
</pre>
<p>Creates a new rule object that matches any file or directory. It takes no arguments. For convenience, it may also be called on an object, in which case it still returns a new object that matches any file or directory.</p>
<p><i></i><i>&quot;clone&quot;</i><i></i></p>

<pre>  my $common      = Path::Iterator::Rule-&gt;new-&gt;file-&gt;not_empty;
  my $big_files   = $common-&gt;clone-&gt;size(&quot;&gt;1M&quot;);
  my $small_files = $common-&gt;clone-&gt;size(&quot;&lt;10K&quot;);
</pre>
<p>Creates a copy of a rule object. Useful for customizing different rule objects against a common base.</p> <h3>Matching and iteration</h3>
<p><i></i><i>&quot;iter&quot;</i><i></i></p>

<pre>  my $next = $rule-&gt;iter( @dirs, \%options);
  while ( defined( my $file = $next-&gt;() ) ) {
    ...
  }
</pre>
<p>Creates a subroutine reference iterator that returns a single result when dereferenced. This iterator is &quot;lazy&quot; -- results are not pre-computed.</p>
<p>It takes as arguments a list of directories to search and an optional hash reference of control options. If no search directories are provided, the current directory is used (&quot;.&quot;). Valid options include:</p>
<ul> <li>&quot;depthfirst&quot; -- Controls order of results. Valid values are &quot;1&quot; (post-order, depth-first search), &quot;0&quot; (breadth-first search) or &quot;-1&quot; (pre-order, depth-first search). Default is 0.</li> <li>&quot;error_handler&quot; -- Catches errors during execution of rule tests. Default handler dies with the filename and error. If set to undef, error handling is disabled.</li> <li>&quot;follow_symlinks&quot; -- Follow directory symlinks when true. Default is 1.</li> <li>&quot;report_symlinks&quot; -- Includes symlinks in results when true. Default is equal to &quot;follow_symlinks&quot;.</li> <li>&quot;loop_safe&quot; -- Prevents visiting the same directory more than once when true. Default is 1.</li> <li>&quot;relative&quot; -- Return matching items relative to the search directory. Default is 0.</li> <li>&quot;sorted&quot; -- Whether entries in a directory are sorted before processing. Default is 1.</li> <li>&quot;visitor&quot; -- An optional coderef that will be called on items matching all rules.</li>
</ul>
<p>Filesystem loops might exist from either hard or soft links. The &quot;loop_safe&quot; option prevents infinite loops, but adds some overhead by making &quot;stat&quot; calls. Because directories are visited only once when &quot;loop_safe&quot; is true, matches could come from a symlinked directory before the real directory depending on the search order.</p>
<p>To get only the real files, turn off &quot;follow_symlinks&quot;. You can have symlinks included in results, but not descend into symlink directories if you turn off &quot;follow_symlinks&quot;, but turn on &quot;report_symlinks&quot;.</p>
<p>Turning &quot;loop_safe&quot; off and leaving &quot;follow_symlinks&quot; on avoids &quot;stat&quot; calls and will be fastest, but with the risk of an infinite loop and repeated files. The default is slow, but safe.</p>
<p>The &quot;error_handler&quot; parameter must be a subroutine reference. It will be called when a rule test throws an exception. The first argument will be the file name being inspected and the second argument will be the exception.</p>
<p>The optional &quot;visitor&quot; parameter must be a subroutine reference. If set, it will be called for any result that matches. It is called the same way a custom rule would be (see &quot;EXTENDING&quot;) but its return value is ignored. It is called when an item is first inspected -- &quot;postorder&quot; is not respected.</p>
<p>The paths inspected and returned will be relative to the search directories provided. If these are absolute, then the paths returned will have absolute paths. If these are relative, then the paths returned will have relative paths.</p>
<p>If the search directories are absolute and the &quot;relative&quot; option is true, files returned will be relative to the search directory. Note that if the search directories are not mutually exclusive (whether containing subdirectories like @INC or symbolic links), files found could be returned relative to different initial search directories based on &quot;depthfirst&quot;, &quot;follow_symlinks&quot; or &quot;loop_safe&quot;.</p>
<p>When the iterator is exhausted, it will return undef.</p>
<p><i></i><i>&quot;iter_fast&quot;</i><i></i></p>
<p>This works just like &quot;iter&quot;, except that it optimizes for speed over safety. Don't do this unless you're sure you need it and accept the consequences. See &quot;PERFORMANCE&quot; for details.</p>
<p><i></i><i>&quot;all&quot;</i><i></i></p>

<pre>  my @matches = $rule-&gt;all( @dir, \%options );
</pre>
<p>Returns a list of paths that match the rule. It takes the same arguments and has the same behaviors as the &quot;iter&quot; method. The &quot;all&quot; method uses &quot;iter&quot; internally to fetch all results.</p>
<p>In scalar context, it will return the count of matched paths.</p>
<p>In void context, it is optimized to iterate over everything, but not store results. This is most useful with the &quot;visitor&quot; option:</p>

<pre>    $rule-&gt;all( $path, { visitor =&gt; \&amp;callback } );
</pre>
<p><i></i><i>&quot;all_fast&quot;</i><i></i></p>
<p>This works just like &quot;all&quot;, except that it optimizes for speed over safety. Don't do this unless you're sure you need it and accept the consequences. See &quot;PERFORMANCE&quot; for details.</p>
<p><i></i><i>&quot;test&quot;</i><i></i></p>

<pre>  if ( $rule-&gt;test( $path, $basename, $stash ) ) { ... }
</pre>
<p>Test a file path against a rule. Used internally, but provided should someone want to create their own, custom iteration algorithm.</p> <h3>Logic operations</h3>
<p>&quot;Path::Iterator::Rule&quot; provides three logic operations for adding rules to the object. Rules may be either a subroutine reference with specific semantics (described below in &quot;EXTENDING&quot;) or another &quot;Path::Iterator::Rule&quot; object.</p>
<p><i></i><i>&quot;and&quot;</i><i></i></p>

<pre>  $rule-&gt;and( sub { -r -w -x $_ } ); # stacked filetest example
  $rule-&gt;and( @more_rules );
</pre>
<p>Adds one or more constraints to the current rule. E.g. &quot;old rule AND new1 AND new2 AND ...&quot;. Returns the object to allow method chaining.</p>
<p><i></i><i>&quot;or&quot;</i><i></i></p>

<pre>  $rule-&gt;or(
    $rule-&gt;new-&gt;name(&quot;foo*&quot;),
    $rule-&gt;new-&gt;name(&quot;bar*&quot;),
    sub { -r -w -x $_ },
  );
</pre>
<p>Takes one or more alternatives and adds them as a constraint to the current rule. E.g. &quot;old rule AND ( new1 OR new2 OR ... )&quot;. Returns the object to allow method chaining.</p>
<p><i></i><i>&quot;not&quot;</i><i></i></p>

<pre>  $rule-&gt;not( sub { -r -w -x $_ } );
</pre>
<p>Takes one or more alternatives and adds them as a negative constraint to the current rule. E.g. &quot;old rule AND NOT ( new1 AND new2 AND ...)&quot;. Returns the object to allow method chaining.</p>
<p><i></i><i>&quot;skip&quot;</i><i></i></p>

<pre>  $rule-&gt;skip(
    $rule-&gt;new-&gt;dir-&gt;not_writeable,
    $rule-&gt;new-&gt;dir-&gt;name(&quot;foo&quot;),
  );
</pre>
<p>Takes one or more alternatives and will prune a directory if any of the criteria match or if any of the rules already indicate the directory should be pruned. Pruning means the directory will not be returned by the iterator and will not be searched.</p>
<p>For files, it is equivalent to &quot;$rule-&gt;not($rule-&gt;or(@rules))&quot;. Returns the object to allow method chaining.</p>
<p>This method should be called as early as possible in the rule chain. See &quot;skip_dirs&quot; below for further explanation and an example.</p> <h2>RULE METHODS</h2>
<p>Rule methods are helpers that add constraints. Internally, they generate a closure to accomplish the desired logic and add it to the rule object with the &quot;and&quot; method. Rule methods return the object to allow for method chaining.</p> <h3>File name rules</h3>
<p><i></i><i>&quot;name&quot;</i><i></i></p>

<pre>  $rule-&gt;name( &quot;foo.txt&quot; );
  $rule-&gt;name( qr/foo/, &quot;bar.*&quot;);
</pre>
<p>The &quot;name&quot; method takes one or more patterns and creates a rule that is true if any of the patterns match the <b>basename</b> of the file or directory path. Patterns may be regular expressions or glob expressions (or literal names).</p>
<p><i></i><i>&quot;iname&quot;</i><i></i></p>

<pre>  $rule-&gt;iname( &quot;foo.txt&quot; );
  $rule-&gt;iname( qr/foo/, &quot;bar.*&quot;);
</pre>
<p>The &quot;iname&quot; method is just like the &quot;name&quot; method, but matches case-insensitively.</p>
<p><i></i><i>&quot;skip_dirs&quot;</i><i></i></p>

<pre>  $rule-&gt;skip_dirs( @patterns );
</pre>
<p>The &quot;skip_dirs&quot; method skips directories that match one or more patterns. Patterns may be regular expressions or globs (just like &quot;name&quot;). Directories that match will not be returned from the iterator and will be excluded from further search. <b>This includes the starting directories.</b> If that isn't what you want, see &quot;skip_subdirs&quot; instead.</p>
<p><b>Note:</b> this rule should be specified early so that it has a chance to operate before a logical shortcut. E.g.</p>

<pre>  $rule-&gt;skip_dirs(&quot;.git&quot;)-&gt;file; # OK
  $rule-&gt;file-&gt;skip_dirs(&quot;.git&quot;); # Won't work
</pre>
<p>In the latter case, when a &quot;.git&quot; directory is seen, the &quot;file&quot; rule shortcuts the rule before the &quot;skip_dirs&quot; rule has a chance to act.</p>
<p><i></i><i>&quot;skip_subdirs&quot;</i><i></i></p>

<pre>  $rule-&gt;skip_subdirs( @patterns );
</pre>
<p>This works just like &quot;skip_dirs&quot;, except that the starting directories (depth 0) are not skipped and may be returned from the iterator unless excluded by other rules.</p> <h3>File test rules</h3>
<p>Most of the &quot;-X&quot; style filetest are available as boolean rules. The table below maps the filetest to its corresponding method name.</p>

<pre>   Test | Method               Test |  Method
  ------|-------------        ------|----------------
    -r  |  readable             -R  |  r_readable
    -w  |  writeable            -W  |  r_writeable
    -w  |  writable             -W  |  r_writable
    -x  |  executable           -X  |  r_executable
    -o  |  owned                -O  |  r_owned
        |                           |
    -e  |  exists               -f  |  file
    -z  |  empty                -d  |  directory, dir
    -s  |  nonempty             -l  |  symlink
        |                       -p  |  fifo
    -u  |  setuid               -S  |  socket
    -g  |  setgid               -b  |  block
    -k  |  sticky               -c  |  character
        |                       -t  |  tty
    -T  |  ascii
    -B  |  binary
</pre>
<p>For example:</p>

<pre>  $rule-&gt;file-&gt;nonempty; # -f -s $file
</pre>
<p>The -X operators for timestamps take a single argument in a form that Number::Compare can interpret.</p>

<pre>   Test | Method
  ------|-------------
    -A  |  accessed
    -M  |  modified
    -C  |  changed
</pre>
<p>For example:</p>

<pre>  $rule-&gt;modified(&quot;&gt;1&quot;); # -M $file &gt; 1
</pre> <h3>Stat test rules</h3>
<p>All of the &quot;stat&quot; elements have a method that takes a single argument in a form understood by Number::Compare.</p>

<pre>  stat()  |  Method
 --------------------
       0  |  dev
       1  |  ino
       2  |  mode
       3  |  nlink
       4  |  uid
       5  |  gid
       6  |  rdev
       7  |  size
       8  |  atime
       9  |  mtime
      10  |  ctime
      11  |  blksize
      12  |  blocks
</pre>
<p>For example:</p>

<pre>  $rule-&gt;size(&quot;&gt;10K&quot;)
</pre> <h3>Depth rules</h3>
<pre>  $rule-&gt;min_depth(3);
  $rule-&gt;max_depth(5);
</pre>
<p>The &quot;min_depth&quot; and &quot;max_depth&quot; rule methods take a single argument and limit the paths returned to a minimum or maximum depth (respectively) from the starting search directory. A depth of 0 means the starting directory itself. A depth of 1 means its children. (This is similar to the Unix &quot;find&quot; utility.)</p> <h3>Perl file rules</h3>
<pre>  # All perl rules
  $rule-&gt;perl_file;
  # Individual perl file rules
  $rule-&gt;perl_module;     # .pm files
  $rule-&gt;perl_pod;        # .pod files
  $rule-&gt;perl_test;       # .t files
  $rule-&gt;perl_installer;  # Makefile.PL or Build.PL
  $rule-&gt;perl_script;     # .pl or 'perl' in the shebang
</pre>
<p>These rule methods match file names (or a shebang line) that are typical of Perl distribution files.</p> <h3>Version control file rules</h3>
<pre>  # Skip all known VCS files
  $rule-&gt;skip_vcs;
  # Skip individual VCS files
  $rule-&gt;skip_cvs;
  $rule-&gt;skip_rcs;
  $rule-&gt;skip_svn;
  $rule-&gt;skip_git;
  $rule-&gt;skip_bzr;
  $rule-&gt;skip_hg;
  $rule-&gt;skip_darcs;
</pre>
<p>Skips files and/or prunes directories related to a version control system. Just like &quot;skip_dirs&quot;, these rules should be specified early to get the correct behavior.</p> <h3>File content rules</h3>
<p><i></i><i>&quot;contents_match&quot;</i><i></i></p>

<pre>  $rule-&gt;contents_match(qr/BEGIN .* END/xs);
</pre>
<p>The &quot;contents_match&quot; rule takes a list of regular expressions and returns files that match one of the expressions.</p>
<p>The expressions are applied to the file's contents as a single string. For large files, this is likely to take significant time and memory.</p>
<p>Files are assumed to be encoded in UTF-8, but alternative Perl IO layers can be passed as the first argument:</p>

<pre>  $rule-&gt;contents_match(&quot;:encoding(iso-8859-1)&quot;, qr/BEGIN .* END/xs);
</pre>
<p>See perlio for further details.</p>
<p><i></i><i>&quot;line_match&quot;</i><i></i></p>

<pre>  $rule-&gt;line_match(qr/^new/i, qr/^Addition/);
</pre>
<p>The &quot;line_match&quot; rule takes a list of regular expressions and returns files with at least one line that matches one of the expressions.</p>
<p>Files are assumed to be encoded in UTF-8, but alternative Perl IO layers can be passed as the first argument.</p>
<p><i></i><i>&quot;shebang&quot;</i><i></i></p>

<pre>  $rule-&gt;shebang(qr/#!.*\bperl\b/);
</pre>
<p>The &quot;shebang&quot; rule takes a list of regular expressions or glob patterns and checks them against the first line of a file.</p> <h3>Other rules</h3>
<p><i></i><i>&quot;dangling&quot;</i><i></i></p>

<pre>  $rule-&gt;symlink-&gt;dangling;
  $rule-&gt;not_dangling;
</pre>
<p>The &quot;dangling&quot; rule method matches dangling symlinks. Use it or its inverse to control how dangling symlinks should be treated.</p> <h3>Negated rules</h3>
<p>Most rule methods have a negated form preceded by &quot;not_&quot;.</p>

<pre>  $rule-&gt;not_name(&quot;foo.*&quot;)
</pre>
<p>Because this happens automatically, it includes somewhat silly ones like &quot;not_nonempty&quot; (which is thus a less efficient way of saying &quot;empty&quot;).</p>
<p>Rules that skip directories or version control files do not have a negated version.</p> <h2>EXTENDING</h2> <h3>Custom rule subroutines</h3>
<p>Rules are implemented as (usually anonymous) subroutine callbacks that return a value indicating whether or not the rule matches. These callbacks are called with three arguments. The first argument is a path, which is also locally aliased as the $_ global variable for convenience in simple tests.</p>

<pre>  $rule-&gt;and( sub { -r -w -x $_ } ); # tests $_
</pre>
<p>The second argument is the basename of the path, which is useful for certain types of name checks:</p>

<pre>  $rule-&gt;and( sub { $_[1] =~ /foo|bar/ } ); &quot;foo&quot; or &quot;bar&quot; in basename;
</pre>
<p>The third argument is a hash reference that can be used to maintain state. Keys beginning with an underscore are <b>reserved</b> for &quot;Path::Iterator::Rule&quot; to provide additional data about the search in progress. For example, the &quot;_depth&quot; key is used to support minimum and maximum depth checks.</p>
<p>The custom rule subroutine must return one of four values:</p>
<ul> <li>A true value -- indicates the constraint is satisfied</li> <li>A false value -- indicates the constraint is not satisfied</li> <li>&quot;\1&quot; -- indicate the constraint is satisfied, and prune if it's a directory</li> <li>&quot;\0&quot; -- indicate the constraint is not satisfied, and prune if it's a directory</li>
</ul>
<p>A reference is a special flag that signals that a directory should not be searched recursively, regardless of whether the directory should be returned by the iterator or not.</p>
<p>The legacy &quot;0 but true&quot; value used previously for pruning is no longer valid and will throw an exception if it is detected.</p>
<p>Here is an example. This is equivalent to the &quot;max_depth&quot; rule method with a depth of 3:</p>

<pre>  $rule-&gt;and(
    sub {
      my ($path, $basename, $stash) = @_;
      return 1 if $stash-&gt;{_depth} &lt; 3;
      return \1 if $stash-&gt;{_depth} == 3;
      return \0; # should never get here
    }
  );
</pre>
<p>Files and directories and directories up to depth 3 will be returned and directories will be searched. Files of depth 3 will be returned. Directories of depth 3 will be returned, but their contents will not be added to the search.</p>
<p>Returning a reference is &quot;sticky&quot; -- they will propagate through &quot;and&quot; and &quot;or&quot; logic.</p>

<pre>    0 &amp;&amp; \0 = \0    \0 &amp;&amp; 0 = \0    0 || \0 = \0    \0 || 0 = \0
    0 &amp;&amp; \1 = \0    \0 &amp;&amp; 1 = \0    0 || \1 = \1    \0 || 1 = \1
    1 &amp;&amp; \0 = \0    \1 &amp;&amp; 0 = \0    1 || \0 = \1    \1 || 0 = \1
    1 &amp;&amp; \1 = \1    \1 &amp;&amp; 1 = \1    1 || \1 = \1    \1 || 1 = \1
</pre>
<p>Once a directory is flagged to be pruned, it will be pruned regardless of subsequent rules.</p>

<pre>    $rule-&gt;max_depth(3)-&gt;name(qr/foo/);
</pre>
<p>This will return files or directories with &quot;foo&quot; in the name, but all directories at depth 3 will be pruned, regardless of whether they match the name rule.</p>
<p>Generally, if you want to do directory pruning, you are encouraged to use the &quot;skip&quot; method instead of writing your own logic using &quot;\0&quot; and &quot;\1&quot;.</p> <h3>Extension modules and custom rule methods</h3>
<p>One of the strengths of File::Find::Rule is the many CPAN modules that extend it. &quot;Path::Iterator::Rule&quot; provides the &quot;add_helper&quot; method to provide a similar mechanism for extensions.</p>
<p>The &quot;add_helper&quot; class method takes three arguments, a &quot;name&quot; for the rule method, a closure-generating callback, and a flag for not generating a negated form of the rule. Unless the flag is true, an inverted &quot;not_*&quot; method is generated automatically. Extension classes should call this as a class method to install new rule methods. For example, this adds a &quot;foo&quot; method that checks if the filename is &quot;foo&quot;:</p>

<pre>  package Path::Iterator::Rule::Foo;
  use Path::Iterator::Rule;
  Path::Iterator::Rule-&gt;add_helper(
    foo =&gt; sub {
      my @args = @_; # do this to customize closure with arguments
      return sub {
        my ($item, $basename) = @_;
        return if -d &quot;$item&quot;;
        return $basename =~ /^foo$/;
      }
    }
  );
  1;
</pre>
<p>This allows the following rule methods:</p>

<pre>  $rule-&gt;foo;
  $fule-&gt;not_foo;
</pre>
<p>The &quot;add_helper&quot; method will warn and ignore a helper with the same name as an existing method.</p> <h3>Subclassing</h3>
<p>Instead of processing and returning strings, this module may be subclassed to operate on objects that represent files. Such objects <b>must</b> stringify to a file path.</p>
<p>The following private implementation methods must be overridden:</p>
<ul> <li>_objectify -- given a path, return an object</li> <li>_children -- given a directory, return an (unsorted) list of [ basename, full path ] entries within it, excluding &quot;.&quot; and &quot;..&quot;</li>
</ul>
<p>Note that &quot;_children&quot; should return a <i>list</i> of <i>tuples</i>, where the tuples are array references containing basename and full path.</p>
<p>See Path::Class::Rule source for an example.</p> <h2>LEXICAL WARNINGS</h2>
<p>If you run with lexical warnings enabled, &quot;Path::Iterator::Rule&quot; will issue warnings in certain circumstances (such as an unreadable directory that must be skipped). To disable these categories, put the following statement at the correct scope:</p>

<pre>  no warnings 'Path::Iterator::Rule';
</pre> <h2>PERFORMANCE</h2>
<p>By default, &quot;Path::Iterator::Rule&quot; iterator options are &quot;slow but safe&quot;. They ensure uniqueness, return files in sorted order, and throw nice error messages if something goes wrong.</p>
<p>If you want speed over safety, set these options:</p>

<pre>    %options = (
        loop_safe =&gt; 0,
        sorted =&gt; 0,
        depthfirst =&gt; -1,
        error_handler =&gt; undef
    );
</pre>
<p>Alternatively, use the &quot;iter_fast&quot; and &quot;all_fast&quot; methods instead, which set these options for you.</p>

<pre>    $iter = $rule-&gt;iter( @dirs, \%options );
    $iter = $rule-&gt;iter_fast( @dirs ); # same thing
</pre>
<p>Depending on the file structure being searched, &quot;depthfirst =&gt; -1&quot; may or may not be a good choice. If you have lots of nested directories and all the files at the bottom, a depth first search might do less work or use less memory, particularly if the search will be halted early (e.g. finding the first N matches.)</p>
<p>Rules will shortcut on failure, so be sure to put rules likely to fail early in a rule chain.</p>
<p>Consider:</p>

<pre>    $r1 = Path::Iterator::Rule-&gt;new-&gt;name(qr/foo/)-&gt;file;
    $r2 = Path::Iterator::Rule-&gt;new-&gt;file-&gt;name(qr/foo/);
</pre>
<p>If there are lots of files, but only a few containing &quot;foo&quot;, then $r1 above will be faster.</p>
<p>Rules are implemented as code references, so long chains have some overhead. Consider testing with a custom coderef that combines several tests into one.</p>
<p>Consider:</p>

<pre>    $r3 = Path::Iterator::Rule-&gt;new-&gt;and( sub { -x -w -r $_ } );
    $r4 = Path::Iterator::Rule-&gt;new-&gt;executable-&gt;writeable-&gt;readable;
</pre>
<p>Rule $r3 above will be much faster, not only because it stacks the file tests, but because it requires only a single code reference.</p> <h2>CAVEATS</h2>
<p>Some features are still unimplemented:</p>
<ul> <li>Untainting options</li> <li>Some File::Find::Rule helpers (e.g. &quot;grep&quot;)</li> <li>Extension class loading via &quot;import()&quot;</li>
</ul>
<p>Filetest operators and stat rules are subject to the usual portability considerations. See perlport for details.</p> <h2>SEE ALSO</h2>
<p>There are many other file finding modules out there. They all have various features/deficiencies, depending on your preferences and needs. Here is an (incomplete) list of alternatives, with some comparison commentary.</p>
<p>Path::Class::Rule and IO::All::Rule are subclasses of &quot;Path::Iterator::Rule&quot; and operate on Path::Class and IO::All objects, respectively. Because of this, they are substantially slower on large directory trees than just using this module directly.</p>
<p>File::Find is part of the Perl core. It requires the user to write a callback function to process each node of the search. Callbacks must use global variables to determine the current node. It only supports depth-first search (both pre- and post-order). It supports pre- and post-processing callbacks; the former is required for sorting files to process in a directory. File::Find::Closures can be used to help create a callback for File::Find.</p>
<p>File::Find::Rule is an object-oriented wrapper around File::Find. It provides a number of helper functions and there are many more &quot;File::Find::Rule::*&quot; modules on CPAN with additional helpers. It provides an iterator interface, but precomputes all the results.</p>
<p>File::Next provides iterators for file, directories or &quot;everything&quot;. It takes two callbacks, one to match files and one to decide which directories to descend. It does not allow control over breadth/depth order, though it does provide means to sort files for processing within a directory. Like File::Find, it requires callbacks to use global variables.</p>
<p>Path::Class::Iterator walks a directory structure with an iterator. It is implemented as Path::Class subclasses, which adds a degree of extra complexity. It takes a single callback to define &quot;interesting&quot; paths to return. The callback gets a Path::Class::Iterator::File or Path::Class::Iterator::Dir object for evaluation.</p>
<p>File::Find::Object and companion File::Find::Object::Rule are like File::Find and File::Find::Rule, but without File::Find inside. They use an iterator that does not precompute results. They can return File::Find::Object::Result objects, which give a subset of the utility of Path::Class objects. File::Find::Object::Rule appears to be a literal translation of File::Find::Rule, including oddities like making &quot;-M&quot; into a boolean.</p>
<p>File::chdir::WalkDir recursively descends a tree, calling a callback on each file. No iterator. Supports exclusion patterns. Depth-first post-order by default, but offers pre-order option. Does not process symlinks.</p>
<p>File::Find::Iterator is based on iterator patterns in Higher Order Perl. It allows a filtering callback. Symlinks are followed automatically without infinite loop protection. No control over order. It offers a &quot;state file&quot; option for resuming interrupted work.</p>
<p>File::Find::Declare has declarative helper rules, no iterator, is Moose-based and offers no control over ordering or following symlinks.</p>
<p>File::Find::Node has no iterator, does matching via callback and offers no control over ordering.</p>
<p>File::Set builds up a set of files to operate on from a list of directories to include or exclude, with control over recursion. A callback is applied to each file (or directory) in the set. There is no iterator. There is no control over ordering. Symlinks are not followed. It has several extra features for checksumming the set and creating tarballs with <i>/bin/tar</i>.</p> <h2>THANKS</h2>
<p>Thank you to Ricardo Signes (rjbs) for inspiring me to write yet another file finder module, for writing file finder optimization benchmarks, and tirelessly running my code over and over to see if it got faster.</p>
<dl> 
<dt>•</dt> 
<dd>See the speed of Perl file finders &lt;http://rjbs.manxome.org/rubric/entry/1981&gt;</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Path-Iterator-Rule/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Path-Iterator-Rule&gt;</p>

<pre>  git clone https://github.com/dagolden/Path-Iterator-Rule.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Diab Jerius &lt;djerius@cfa.harvard.edu&gt;</li> <li>Edward Betts &lt;edward@4angle.com&gt;</li> <li>Gian Piero Carrubba &lt;gpiero@butterfly.fdc.rm-rf.it&gt;</li> <li>Graham Knop &lt;haarg@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Slaven Rezic &lt;slaven.rezic@idealo.de&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
