---
title: "Path::Class::Dir(3)"
name: "path-class-dir"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-class-dir/"
description: "Path::Class::Dir – Objects representing directories"
---

<p>Path::Class::Dir – Objects representing directories</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Path::Class;  # Exports dir() by default
  
  my $dir = dir('foo', 'bar');       # Path::Class::Dir object
  my $dir = Path::Class::Dir-&gt;new('foo', 'bar');  # Same thing
  
  # Stringifies to 'foo/bar' on Unix, 'foo\bar' on Windows, etc.
  print "dir: $dir\n";
  
  if ($dir-&gt;is_absolute) { ... }
  if ($dir-&gt;is_relative) { ... }
  
  my $v = $dir-&gt;volume; # Could be 'C:' on Windows, empty string
                        # on Unix, 'Macintosh HD:' on Mac OS
  
  $dir-&gt;cleanup; # Perform logical cleanup of pathname
  $dir-&gt;resolve; # Perform physical cleanup of pathname
  
  my $file = $dir-&gt;file('file.txt'); # A file in this directory
  my $subdir = $dir-&gt;subdir('george'); # A subdirectory
  my $parent = $dir-&gt;parent; # The parent directory, 'foo'
  
  my $abs = $dir-&gt;absolute; # Transform to absolute path
  my $rel = $abs-&gt;relative; # Transform to relative path
  my $rel = $abs-&gt;relative('/foo'); # Relative to /foo
  
  print $dir-&gt;as_foreign('Mac');   # :foo:bar:
  print $dir-&gt;as_foreign('Win32'); #  foo\bar
  # Iterate with IO::Dir methods:
  my $handle = $dir-&gt;open;
  while (my $file = $handle-&gt;read) {
    $file = $dir-&gt;file($file);  # Turn into Path::Class::File object
    ...
  }
  
  # Iterate with Path::Class methods:
  while (my $file = $dir-&gt;next) {
    # $file is a Path::Class::File or Path::Class::Dir object
    ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Path::Class::Dir&quot; class contains functionality for manipulating directory names in a cross-platform way.</p> <h2>METHODS</h2>
<dl> 
<dt>$dir = Path::Class::Dir-&gt;new( &lt;dir1&gt;, &lt;dir2&gt;, ... )</dt> 
 
<dt>$dir = dir( &lt;dir1&gt;, &lt;dir2&gt;, ... )</dt> 
<dd>Creates a new &quot;Path::Class::Dir&quot; object and returns it. The arguments specify names of directories which will be joined to create a single directory object. A volume may also be specified as the first argument, or as part of the first argument. You can use platform-neutral syntax:  <pre>  my $dir = dir( 'foo', 'bar', 'baz' );
    </pre> <p>or platform-native syntax:</p>  <pre>  my $dir = dir( 'foo/bar/baz' );
    </pre> <p>or a mixture of the two:</p>  <pre>  my $dir = dir( 'foo/bar', 'baz' );
    </pre> <p>All three of the above examples create relative paths. To create an absolute path, either use the platform native syntax for doing so:</p>  <pre>  my $dir = dir( '/var/tmp' );
    </pre> <p>or use an empty string as the first argument:</p>  <pre>  my $dir = dir( '', 'var', 'tmp' );
    </pre> <p>If the second form seems awkward, that's somewhat intentional - paths like &quot;/var/tmp&quot; or &quot;\Windows&quot; aren't cross-platform concepts in the first place (many non-Unix platforms don't have a notion of a &quot;root directory&quot;), so they probably shouldn't appear in your code if you're trying to be cross-platform. The first form is perfectly natural, because paths like this may come from config files, user input, or whatever.</p> <p>As a special case, since it doesn't otherwise mean anything useful and it's convenient to define this way, &quot;Path::Class::Dir-&gt;new()&quot; (or &quot;dir()&quot;) refers to the current directory (&quot;File::Spec-&gt;curdir&quot;). To get the current directory as an absolute path, do &quot;dir()-&gt;absolute&quot;.</p> <p>Finally, as another special case &quot;dir(undef)&quot; will return undef, since that's usually an accident on the part of the caller, and returning the root directory would be a nasty surprise just asking for trouble a few lines later.</p> </dd> 
<dt>$dir-&gt;stringify</dt> 
<dd>This method is called internally when a &quot;Path::Class::Dir&quot; object is used in a string context, so the following are equivalent:  <pre>  $string = $dir-&gt;stringify;
  $string = &quot;$dir&quot;;
    </pre> </dd> 
<dt>$dir-&gt;volume</dt> 
<dd>Returns the volume (e.g. &quot;C:&quot; on Windows, &quot;Macintosh HD:&quot; on Mac OS, etc.) of the directory object, if any. Otherwise, returns the empty string.</dd> 
<dt>$dir-&gt;basename</dt> 
<dd>Returns the last directory name of the path as a string.</dd> 
<dt>$dir-&gt;is_dir</dt> 
<dd>Returns a boolean value indicating whether this object represents a directory. Not surprisingly, Path::Class::File objects always return false, and &quot;Path::Class::Dir&quot; objects always return true.</dd> 
<dt>$dir-&gt;is_absolute</dt> 
<dd>Returns true or false depending on whether the directory refers to an absolute path specifier (like &quot;/usr/local&quot; or &quot;\Windows&quot;).</dd> 
<dt>$dir-&gt;is_relative</dt> 
<dd>Returns true or false depending on whether the directory refers to a relative path specifier (like &quot;lib/foo&quot; or &quot;./dir&quot;).</dd> 
<dt>$dir-&gt;cleanup</dt> 
<dd>Performs a logical cleanup of the file path. For instance:  <pre>  my $dir = dir('/foo//baz/./foo')-&gt;cleanup;
  # $dir now represents '/foo/baz/foo';
    </pre> </dd> 
<dt>$dir-&gt;resolve</dt> 
<dd>Performs a physical cleanup of the file path. For instance:  <pre>  my $dir = dir('/foo//baz/../foo')-&gt;resolve;
  # $dir now represents '/foo/foo', assuming no symlinks
    </pre> <p>This actually consults the filesystem to verify the validity of the path.</p> </dd> 
<dt>$file = $dir-&gt;file( &lt;dir1&gt;, &lt;dir2&gt;, ..., &lt;file&gt; )</dt> 
<dd>Returns a Path::Class::File object representing an entry in $dir or one of its subdirectories. Internally, this just calls &quot;Path::Class::File-&gt;new( @_ )&quot;.</dd> 
<dt>$subdir = $dir-&gt;subdir( &lt;dir1&gt;, &lt;dir2&gt;, ... )</dt> 
<dd>Returns a new &quot;Path::Class::Dir&quot; object representing a subdirectory of $dir.</dd> 
<dt>$parent = $dir-&gt;parent</dt> 
<dd>Returns the parent directory of $dir. Note that this is the <i>logical</i> parent, not necessarily the physical parent. It really means we just chop off entries from the end of the directory list until we cain't chop no more. If the directory is relative, we start using the relative forms of parent directories. <p>The following code demonstrates the behavior on absolute and relative directories:</p>  <pre>  $dir = dir('/foo/bar');
  for (1..6) {
    print &quot;Absolute: $dir\n&quot;;
    $dir = $dir-&gt;parent;
  }
  
  $dir = dir('foo/bar');
  for (1..6) {
    print &quot;Relative: $dir\n&quot;;
    $dir = $dir-&gt;parent;
  }
  
  ########### Output on Unix ################
  Absolute: /foo/bar
  Absolute: /foo
  Absolute: /
  Absolute: /
  Absolute: /
  Absolute: /
  Relative: foo/bar
  Relative: foo
  Relative: .
  Relative: ..
  Relative: ../..
  Relative: ../../..
    </pre> </dd> 
<dt>@list = $dir-&gt;children</dt> 
<dd>Returns a list of Path::Class::File and/or &quot;Path::Class::Dir&quot; objects listed in this directory, or in scalar context the number of such objects. Obviously, it is necessary for $dir to exist and be readable in order to find its children. <p>Note that the children are returned as subdirectories of $dir, i.e. the children of <i>foo</i> will be <i>foo/bar</i> and <i>foo/baz</i>, not <i>bar</i> and <i>baz</i>.</p> <p>Ordinarily &quot;children()&quot; will not include the <i>self</i> and <i>parent</i> entries &quot;.&quot; and &quot;..&quot; (or their equivalents on non-Unix systems), because that's like I'm-my-own-grandpa business. If you do want all directory entries including these special ones, pass a true value for the &quot;all&quot; parameter:</p>  <pre>  @c = $dir-&gt;children(); # Just the children
  @c = $dir-&gt;children(all =&gt; 1); # All entries
    </pre> <p>In addition, there's a &quot;no_hidden&quot; parameter that will exclude all normally &quot;hidden&quot; entries - on Unix this means excluding all entries that begin with a dot (&quot;.&quot;):</p>  <pre>  @c = $dir-&gt;children(no_hidden =&gt; 1); # Just normally-visible entries
    </pre> </dd> 
<dt>$abs = $dir-&gt;absolute</dt> 
<dd>Returns a &quot;Path::Class::Dir&quot; object representing $dir as an absolute path. An optional argument, given as either a string or a &quot;Path::Class::Dir&quot; object, specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>$rel = $dir-&gt;relative</dt> 
<dd>Returns a &quot;Path::Class::Dir&quot; object representing $dir as a relative path. An optional argument, given as either a string or a &quot;Path::Class::Dir&quot; object, specifies the directory to use as the base of relativity - otherwise the current working directory will be used.</dd> 
<dt>$boolean = $dir-&gt;subsumes($other)</dt> 
<dd>Returns true if this directory spec subsumes the other spec, and false otherwise. Think of &quot;subsumes&quot; as &quot;contains&quot;, but we only look at the <i>specs</i>, not whether $dir actually contains $other on the filesystem. <p>The $other argument may be a &quot;Path::Class::Dir&quot; object, a Path::Class::File object, or a string. In the latter case, we assume it's a directory.</p>  <pre>  # Examples:
  dir('foo/bar' )-&gt;subsumes(dir('foo/bar/baz'))  # True
  dir('/foo/bar')-&gt;subsumes(dir('/foo/bar/baz')) # True
  dir('foo/..')-&gt;subsumes(dir('foo/../bar))      # True
  dir('foo/bar' )-&gt;subsumes(dir('bar/baz'))      # False
  dir('/foo/bar')-&gt;subsumes(dir('foo/bar'))      # False
  dir('foo/..')-&gt;subsumes(dir('bar'))            # False! Use C&lt;contains&gt; to resolve &quot;..&quot;
    </pre> </dd> 
<dt>$boolean = $dir-&gt;contains($other)</dt> 
<dd>Returns true if this directory actually contains $other on the filesystem. $other doesn't have to be a direct child of $dir, it just has to be subsumed after both paths have been resolved.</dd> 
<dt>$foreign = $dir-&gt;as_foreign($type)</dt> 
<dd>Returns a &quot;Path::Class::Dir&quot; object representing $dir as it would be specified on a system of type $type. Known types include &quot;Unix&quot;, &quot;Win32&quot;, &quot;Mac&quot;, &quot;VMS&quot;, and &quot;OS2&quot;, i.e. anything for which there is a subclass of &quot;File::Spec&quot;. <p>Any generated objects (subdirectories, files, parents, etc.) will also retain this type.</p> </dd> 
<dt>$foreign = Path::Class::Dir-&gt;new_foreign($type, @args)</dt> 
<dd>Returns a &quot;Path::Class::Dir&quot; object representing $dir as it would be specified on a system of type $type. Known types include &quot;Unix&quot;, &quot;Win32&quot;, &quot;Mac&quot;, &quot;VMS&quot;, and &quot;OS2&quot;, i.e. anything for which there is a subclass of &quot;File::Spec&quot;. <p>The arguments in @args are the same as they would be specified in &quot;new()&quot;.</p> </dd> 
<dt>@list = $dir-&gt;dir_list([OFFSET, [LENGTH]])</dt> 
<dd>Returns the list of strings internally representing this directory structure. Each successive member of the list is understood to be an entry in its predecessor's directory list. By contract, &quot;Path::Class-&gt;new( $dir-&gt;dir_list )&quot; should be equivalent to $dir. <p>The semantics of this method are similar to Perl's &quot;splice&quot; or &quot;substr&quot; functions; they return &quot;LENGTH&quot; elements starting at &quot;OFFSET&quot;. If &quot;LENGTH&quot; is omitted, returns all the elements starting at &quot;OFFSET&quot; up to the end of the list. If &quot;LENGTH&quot; is negative, returns the elements from &quot;OFFSET&quot; onward except for &quot;-LENGTH&quot; elements at the end. If &quot;OFFSET&quot; is negative, it counts backward &quot;OFFSET&quot; elements from the end of the list. If &quot;OFFSET&quot; and &quot;LENGTH&quot; are both omitted, the entire list is returned.</p> <p>In a scalar context, &quot;dir_list()&quot; with no arguments returns the number of entries in the directory list; &quot;dir_list(OFFSET)&quot; returns the single element at that offset; &quot;dir_list(OFFSET, LENGTH)&quot; returns the final element that would have been returned in a list context.</p> </dd> 
<dt>$dir-&gt;components</dt> 
<dd>Identical to &quot;dir_list()&quot;. It exists because there's an analogous method &quot;dir_list()&quot; in the &quot;Path::Class::File&quot; class that also returns the basename string, so this method lets someone call &quot;components()&quot; without caring whether the object is a file or a directory.</dd> 
<dt>$fh = $dir-&gt;<b>open()</b></dt> 
<dd>Passes $dir to &quot;IO::Dir-&gt;open&quot; and returns the result as an IO::Dir object. If the opening fails, &quot;undef&quot; is returned and $! is set.</dd> 
<dt>$dir-&gt;mkpath($verbose, $mode)</dt> 
<dd>Passes all arguments, including $dir, to &quot;File::Path::mkpath()&quot; and returns the result (a list of all directories created).</dd> 
<dt>$dir-&gt;rmtree($verbose, $cautious)</dt> 
<dd>Passes all arguments, including $dir, to &quot;File::Path::rmtree()&quot; and returns the result (the number of files successfully deleted).</dd> 
<dt>$dir-&gt;<b>remove()</b></dt> 
<dd>Removes the directory, which must be empty. Returns a boolean value indicating whether or not the directory was successfully removed. This method is mainly provided for consistency with &quot;Path::Class::File&quot;'s &quot;remove()&quot; method.</dd> 
<dt>$dir-&gt;tempfile(...)</dt> 
<dd>An interface to File::Temp's &quot;tempfile()&quot; function. Just like that function, if you call this in a scalar context, the return value is the filehandle and the file is &quot;unlink&quot;ed as soon as possible (which is immediately on Unix-like platforms). If called in a list context, the return values are the filehandle and the filename. <p>The given directory is passed as the &quot;DIR&quot; parameter.</p> <p>Here's an example of pretty good usage which doesn't allow race conditions, won't leave yucky tempfiles around on your filesystem, etc.:</p>  <pre>  my $fh = $dir-&gt;tempfile;
  print $fh &quot;Here's some data...\n&quot;;
  seek($fh, 0, 0);
  while (&lt;$fh&gt;) { do something... }
    </pre> <p>Or in combination with a &quot;fork&quot;:</p>  <pre>  my $fh = $dir-&gt;tempfile;
  print $fh &quot;Here's some more data...\n&quot;;
  seek($fh, 0, 0);
  if ($pid=fork()) {
    wait;
  } else {
    something($_) while &lt;$fh&gt;;
  }
    </pre> </dd> 
<dt>$dir_or_file = $dir-&gt;<b>next()</b></dt> 
<dd>A convenient way to iterate through directory contents. The first time &quot;next()&quot; is called, it will &quot;open()&quot; the directory and read the first item from it, returning the result as a &quot;Path::Class::Dir&quot; or Path::Class::File object (depending, of course, on its actual type). Each subsequent call to &quot;next()&quot; will simply iterate over the directory's contents, until there are no more items in the directory, and then the undefined value is returned. For example, to iterate over all the regular files in a directory:  <pre>  while (my $file = $dir-&gt;next) {
    next unless -f $file;
    my $fh = $file-&gt;open('r') or die &quot;Can't read $file: $!&quot;;
    ...
  }
    </pre> <p>If an error occurs when opening the directory (for instance, it doesn't exist or isn't readable), &quot;next()&quot; will throw an exception with the value of $!.</p> </dd> 
<dt>$dir-&gt;traverse( sub { ... }, @args )</dt> 
<dd>Calls the given callback for the root, passing it a continuation function which, when called, will call this recursively on each of its children. The callback function should be of the form:  <pre>  sub {
    my ($child, $cont, @args) = @_;
    # ...
  }
    </pre> <p>For instance, to calculate the number of files in a directory, you can do this:</p>  <pre>  my $nfiles = $dir-&gt;traverse(sub {
    my ($child, $cont) = @_;
    return sum($cont-&gt;(), ($child-&gt;is_dir ? 0 : 1));
  });
    </pre> <p>or to calculate the maximum depth of a directory:</p>  <pre>  my $depth = $dir-&gt;traverse(sub {
    my ($child, $cont, $depth) = @_;
    return max($cont-&gt;($depth + 1), $depth);
  }, 0);
    </pre> <p>You can also choose not to call the callback in certain situations:</p>  <pre>  $dir-&gt;traverse(sub {
    my ($child, $cont) = @_;
    return if -l $child; # don't follow symlinks
    # do something with $child
    return $cont-&gt;();
  });
    </pre> </dd> 
<dt>$dir-&gt;traverse_if( sub { ... }, sub { ... }, @args )</dt> 
<dd>traverse with additional &quot;should I visit this child&quot; callback. Particularly useful in case examined tree contains inaccessible directories. <p>Canonical example:</p>  <pre>  $dir-&gt;traverse_if(
    sub {
       my ($child, $cont) = @_;
       # do something with $child
       return $cont-&gt;();
    }, 
    sub {
       my ($child) = @_;
       # Process only readable items
       return -r $child;
    });
    </pre> <p>Second callback gets single parameter: child. Only children for which it returns true will be processed by the first callback.</p> <p>Remaining parameters are interpreted as in traverse, in particular &quot;traverse_if(callback, sub { 1 }, @args&quot; is equivalent to &quot;traverse(callback, @args)&quot;.</p> </dd> 
<dt>$dir-&gt;recurse( callback =&gt; sub {...} )</dt> 
<dd>Iterates through this directory and all of its children, and all of its children's children, etc., calling the &quot;callback&quot; subroutine for each entry. This is a lot like what the File::Find module does, and of course &quot;File::Find&quot; will work fine on Path::Class objects, but the advantage of the &quot;recurse()&quot; method is that it will also feed your callback routine &quot;Path::Class&quot; objects rather than just pathname strings. <p>The &quot;recurse()&quot; method requires a &quot;callback&quot; parameter specifying the subroutine to invoke for each entry. It will be passed the &quot;Path::Class&quot; object as its first argument.</p> <p>&quot;recurse()&quot; also accepts two boolean parameters, &quot;depthfirst&quot; and &quot;preorder&quot; that control the order of recursion. The default is a preorder, breadth-first search, i.e. &quot;depthfirst =&gt; 0, preorder =&gt; 1&quot;. At the time of this writing, all combinations of these two parameters are supported <i>except</i> &quot;depthfirst =&gt; 0, preorder =&gt; 0&quot;.</p> <p>&quot;callback&quot; is normally not required to return any value. If it returns special constant &quot;Path::Class::Entity::PRUNE()&quot; (more easily available as &quot;$item-&gt;PRUNE&quot;), no children of analyzed item will be analyzed (mostly as if you set &quot;$File::Find::prune=1&quot;). Of course pruning is available only in &quot;preorder&quot;, in postorder return value has no effect.</p> </dd> 
<dt>$st = $file-&gt;<b>stat()</b></dt> 
<dd>Invokes &quot;File::stat::stat()&quot; on this directory and returns a &quot;File::stat&quot; object representing the result.</dd> 
<dt>$st = $file-&gt;<b>lstat()</b></dt> 
<dd>Same as &quot;stat()&quot;, but if $file is a symbolic link, &quot;lstat()&quot; stats the link instead of the directory the link points to.</dd> 
<dt>$class = $file-&gt;<b>file_class()</b></dt> 
<dd>Returns the class which should be used to create file objects. <p>Generally overridden whenever this class is subclassed.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Williams, kwilliams@cpan.org</p> <h2>SEE ALSO</h2>
<p>Path::Class, Path::Class::File, File::Spec</p>
