---
title: "Mojo::File(3)"
name: "mojo-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-file/"
description: "Mojo::File – File system paths"
---

<p>Mojo::File – File system paths</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::File;
  # Portably deal with file system paths
  my $path = Mojo::File-&gt;new('/home/sri/.vimrc');
  say $path-&gt;slurp;
  say $path-&gt;dirname;
  say $path-&gt;basename;
  say $path-&gt;extname;
  say $path-&gt;sibling('.bashrc');
  # Use the alternative constructor
  use Mojo::File qw(path);
  my $path = path('/tmp/foo/bar')-&gt;make_path;
  $path-&gt;child('test.txt')-&gt;spew('Hello Mojo!');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::File is a scalar-based container for file system paths that provides a friendly API for dealing with different operating systems.</p>

<pre>  # Access scalar directly to manipulate path
  my $path = Mojo::File-&gt;new('/home/sri/test');
  $$path .= '.txt';
</pre> <h2>FUNCTIONS</h2>
<p>Mojo::File implements the following functions, which can be imported individually.</p> <h3>curfile</h3>
<pre>  my $path = curfile;
</pre>
<p>Construct a new scalar-based Mojo::File object for the absolute path to the current source file.</p> <h3>path</h3>
<pre>  my $path = path;
  my $path = path('/home/sri/.vimrc');
  my $path = path('/home', 'sri', '.vimrc');
  my $path = path(File::Temp-&gt;newdir);
</pre>
<p>Construct a new scalar-based Mojo::File object, defaults to using the current working directory.</p>

<pre>  # &quot;foo/bar/baz.txt&quot; (on UNIX)
  path('foo', 'bar', 'baz.txt');
</pre> <h3>tempdir</h3>
<pre>  my $path = tempdir;
  my $path = tempdir('tempXXXXX');
</pre>
<p>Construct a new scalar-based Mojo::File object for a temporary directory with File::Temp.</p>

<pre>  # Longer version
  my $path = path(File::Temp-&gt;newdir('tempXXXXX'));
</pre> <h3>tempfile</h3>
<pre>  my $path = tempfile;
  my $path = tempfile(DIR =&gt; '/tmp');
</pre>
<p>Construct a new scalar-based Mojo::File object for a temporary file with File::Temp.</p>

<pre>  # Longer version
  my $path = path(File::Temp-&gt;new(DIR =&gt; '/tmp'));
</pre> <h2>METHODS</h2>
<p>Mojo::File implements the following methods.</p> <h3>basename</h3>
<pre>  my $name = $path-&gt;basename;
  my $name = $path-&gt;basename('.txt');
</pre>
<p>Return the last level of the path with File::Basename.</p>

<pre>  # &quot;.vimrc&quot; (on UNIX)
  path('/home/sri/.vimrc')-&gt;basename;
  # &quot;test&quot; (on UNIX)
  path('/home/sri/test.txt')-&gt;basename('.txt');
</pre> <h3>child</h3>
<pre>  my $child = $path-&gt;child('.vimrc');
</pre>
<p>Return a new Mojo::File object relative to the path.</p>

<pre>  # &quot;/home/sri/.vimrc&quot; (on UNIX)
  path('/home')-&gt;child('sri', '.vimrc');
</pre> <h3>chmod</h3>
<pre>  $path = $path-&gt;chmod(0644);
</pre>
<p>Change file permissions.</p> <h3>copy_to</h3>
<pre>  my $destination = $path-&gt;copy_to('/home/sri');
  my $destination = $path-&gt;copy_to('/home/sri/.vimrc.backup');
</pre>
<p>Copy file with File::Copy and return the destination as a Mojo::File object.</p> <h3>dirname</h3>
<pre>  my $name = $path-&gt;dirname;
</pre>
<p>Return all but the last level of the path with File::Basename as a Mojo::File object.</p>

<pre>  # &quot;/home/sri&quot; (on UNIX)
  path('/home/sri/.vimrc')-&gt;dirname;
</pre> <h3>download</h3>
<pre>  my $bool = $path-&gt;download('https://example.com/test.tar.gz');
  my $bool = $path-&gt;download('https://example.com/test.tar.gz', {headers =&gt; {Accept =&gt; '*/*'}});
  my $bool = $path-&gt;download('https://example.com/test.tar.gz', {ua =&gt; Mojo::UserAgent-&gt;new});
</pre>
<p>Download file from URL, returns true once the file has been downloaded completely. Incomplete downloads are resumed. Follows 10 redirects by default and does not limit the size of the response, which will be streamed memory efficiently. Note that this method is <b>EXPERIMENTAL</b> and might change without warning!</p> <h3>extname</h3>
<pre>  my $ext = $path-&gt;extname;
</pre>
<p>Return file extension of the path.</p>

<pre>  # &quot;js&quot;
  path('/home/sri/test.js')-&gt;extname;
</pre> <h3>is_abs</h3>
<pre>  my $bool = $path-&gt;is_abs;
</pre>
<p>Check if the path is absolute.</p>

<pre>  # True (on UNIX)
  path('/home/sri/.vimrc')-&gt;is_abs;
  # False (on UNIX)
  path('.vimrc')-&gt;is_abs;
</pre> <h3>list</h3>
<pre>  my $collection = $path-&gt;list;
  my $collection = $path-&gt;list({hidden =&gt; 1});
</pre>
<p>List all files in the directory and return a Mojo::Collection object containing the results as Mojo::File objects. The list does not include &quot;.&quot; and &quot;..&quot;.</p>

<pre>  # List files
  say for path('/home/sri/myapp')-&gt;list-&gt;each;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>dir</dt> 
<dd> <pre>  dir =&gt; 1
    </pre> <p>Include directories.</p> </dd> 
<dt>hidden</dt> 
<dd> <pre>  hidden =&gt; 1
    </pre> <p>Include hidden files.</p> </dd>
</dl> <h3>list_tree</h3>
<pre>  my $collection = $path-&gt;list_tree;
  my $collection = $path-&gt;list_tree({hidden =&gt; 1});
</pre>
<p>List all files recursively in the directory and return a Mojo::Collection object containing the results as Mojo::File objects. The list does not include &quot;.&quot; and &quot;..&quot;, and symbolic links to directories are not followed.</p>

<pre>  # List all templates
  say for path('/home/sri/myapp/templates')-&gt;list_tree-&gt;each;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>dir</dt> 
<dd> <pre>  dir =&gt; 1
    </pre> <p>Include directories.</p> </dd> 
<dt>hidden</dt> 
<dd> <pre>  hidden =&gt; 1
    </pre> <p>Include hidden files and directories.</p> </dd> 
<dt>max_depth</dt> 
<dd> <pre>  max_depth =&gt; 3
    </pre> <p>Maximum number of levels to descend when searching for files.</p> </dd>
</dl> <h3>lstat</h3>
<pre>  my $stat = $path-&gt;lstat;
</pre>
<p>Return a File::stat object for the symlink.</p>

<pre>  # Get symlink size
  say path('/usr/sbin/sendmail')-&gt;lstat-&gt;size;
  # Get symlink modification time
  say path('/usr/sbin/sendmail')-&gt;lstat-&gt;mtime;
</pre> <h3>make_path</h3>
<pre>  $path = $path-&gt;make_path;
  $path = $path-&gt;make_path({mode =&gt; 0711});
</pre>
<p>Create the directories if they don't already exist, any additional arguments are passed through to File::Path.</p> <h3>move_to</h3>
<pre>  my $destination = $path-&gt;move_to('/home/sri');
  my $destination = $path-&gt;move_to('/home/sri/.vimrc.backup');
</pre>
<p>Move file with File::Copy and return the destination as a Mojo::File object.</p> <h3>new</h3>
<pre>  my $path = Mojo::File-&gt;new;
  my $path = Mojo::File-&gt;new('/home/sri/.vimrc');
  my $path = Mojo::File-&gt;new('/home', 'sri', '.vimrc');
  my $path = Mojo::File-&gt;new(File::Temp-&gt;new);
  my $path = Mojo::File-&gt;new(File::Temp-&gt;newdir);
</pre>
<p>Construct a new Mojo::File object, defaults to using the current working directory.</p>

<pre>  # &quot;foo/bar/baz.txt&quot; (on UNIX)
  Mojo::File-&gt;new('foo', 'bar', 'baz.txt');
</pre> <h3>open</h3>
<pre>  my $handle = $path-&gt;open('+&lt;');
  my $handle = $path-&gt;open('r+');
  my $handle = $path-&gt;open(O_RDWR);
  my $handle = $path-&gt;open('&lt;:encoding(UTF-8)');
</pre>
<p>Open file with IO::File.</p>

<pre>  # Combine &quot;fcntl.h&quot; constants
  use Fcntl qw(O_CREAT O_EXCL O_RDWR);
  my $handle = path('/home/sri/test.pl')-&gt;open(O_RDWR | O_CREAT | O_EXCL);
</pre> <h3>realpath</h3>
<pre>  my $realpath = $path-&gt;realpath;
</pre>
<p>Resolve the path with Cwd and return the result as a Mojo::File object.</p> <h3>remove</h3>
<pre>  $path = $path-&gt;remove;
</pre>
<p>Delete file.</p> <h3>remove_tree</h3>
<pre>  $path = $path-&gt;remove_tree;
  $path = $path-&gt;remove_tree({keep_root =&gt; 1});
</pre>
<p>Delete this directory and any files and subdirectories it may contain, any additional arguments are passed through to File::Path.</p> <h3>sibling</h3>
<pre>  my $sibling = $path-&gt;sibling('.vimrc');
</pre>
<p>Return a new Mojo::File object relative to the directory part of the path.</p>

<pre>  # &quot;/home/sri/.vimrc&quot; (on UNIX)
  path('/home/sri/.bashrc')-&gt;sibling('.vimrc');
  # &quot;/home/sri/.ssh/known_hosts&quot; (on UNIX)
  path('/home/sri/.bashrc')-&gt;sibling('.ssh', 'known_hosts');
</pre> <h3>slurp</h3>
<pre>  my $bytes = $path-&gt;slurp;
  my $chars = $path-&gt;slurp('UTF-8');
</pre>
<p>Read all data at once from the file. If an encoding is provided, an attempt will be made to decode the content.</p> <h3>spew</h3>
<pre>  $path = $path-&gt;spew($bytes);
  $path = $path-&gt;spew($chars, 'UTF-8');
</pre>
<p>Write all data at once to the file. If an encoding is provided, an attempt to encode the content will be made prior to writing.</p> <h3>spurt</h3>
<pre>  $path = $path-&gt;spurt(@bytes);
</pre>
<p>Alias for &quot;spew&quot; that writes multiple chunks of bytes.</p> <h3>stat</h3>
<pre>  my $stat = $path-&gt;stat;
</pre>
<p>Return a File::stat object for the path.</p>

<pre>  # Get file size
  say path('/home/sri/.bashrc')-&gt;stat-&gt;size;
  # Get file modification time
  say path('/home/sri/.bashrc')-&gt;stat-&gt;mtime;
</pre> <h3>tap</h3>
<pre>  $path = $path-&gt;tap(sub {...});
</pre>
<p>Alias for &quot;tap&quot; in Mojo::Base.</p> <h3>to_abs</h3>
<pre>  my $absolute = $path-&gt;to_abs;
</pre>
<p>Return absolute path as a Mojo::File object, the path does not need to exist on the file system.</p> <h3>to_array</h3>
<pre>  my $parts = $path-&gt;to_array;
</pre>
<p>Split the path on directory separators.</p>

<pre>  # &quot;home:sri:.vimrc&quot; (on UNIX)
  join ':', @{path('/home/sri/.vimrc')-&gt;to_array};
</pre> <h3>to_rel</h3>
<pre>  my $relative = $path-&gt;to_rel('/some/base/path');
</pre>
<p>Return a relative path from the original path to the destination path as a Mojo::File object.</p>

<pre>  # &quot;sri/.vimrc&quot; (on UNIX)
  path('/home/sri/.vimrc')-&gt;to_rel('/home');
</pre> <h3>to_string</h3>
<pre>  my $str = $path-&gt;to_string;
</pre>
<p>Stringify the path.</p> <h3>touch</h3>
<pre>  $path = $path-&gt;touch;
</pre>
<p>Create file if it does not exist or change the modification and access time to the current time.</p>

<pre>  # Safely read file
  say path('.bashrc')-&gt;touch-&gt;slurp;
</pre> <h3>with_roles</h3>
<pre>  my $new_class = Mojo::File-&gt;with_roles('Mojo::File::Role::One');
  my $new_class = Mojo::File-&gt;with_roles('+One', '+Two');
  $path         = $path-&gt;with_roles('+One', '+Two');
</pre>
<p>Alias for &quot;with_roles&quot; in Mojo::Base.</p> <h2>OPERATORS</h2>
<p>Mojo::File overloads the following operators.</p> <h3>array</h3>
<pre>  my @parts = @$path;
</pre>
<p>Alias for &quot;to_array&quot;.</p> <h3>bool</h3>
<pre>  my $bool = !!$path;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$path&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
