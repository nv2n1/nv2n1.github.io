---
title: "Dancer2::FileUtils(3)"
name: "dancer2-fileutils"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-fileutils/"
description: "Dancer2::FileUtils – File utility helpers"
---

<p>Dancer2::FileUtils – File utility helpers</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer2::FileUtils qw/dirname path path_or_empty/;
    # for 'path/to/file'
    my $dir  = dirname($path); # returns 'path/to'
    my $path = path($path);    # returns '/abs/path/to/file'
    my $path = path_or_empty($path);    # returns '' if file doesn't exist
    use Dancer2::FileUtils qw/path read_file_content/;
    my $content = read_file_content( path( 'folder', 'folder', 'file' ) );
    my @content = read_file_content( path( 'folder', 'folder', 'file' ) );
    use Dancer2::FileUtils qw/read_glob_content set_file_mode/;
    open my $fh, '&lt;', $file or die "$!\n";
    set_file_mode($fh);
    my @content = read_glob_content($fh);
    my $content = read_glob_content($fh);
    use Dancer2::FileUtils qw/open_file/;
    my $fh = open_file('&lt;', $file) or die $message;
    use Dancer2::FileUtils 'set_file_mode';
    set_file_mode($fh);</code></pre><h2>DESCRIPTION</h2>
<p>Dancer2::FileUtils includes a few file related utilities that Dancer2 uses internally. Developers may use it instead of writing their own file reading subroutines or using additional modules.</p> <h2>FUNCTIONS</h2> <h3>my $path = path( 'folder', 'folder', 'filename');</h3>
<p>Calls Path::Tiny's &quot;path(...)-&gt;stringify&quot; path parts. Better if you use Path::Tiny::path(@parts) directly instead.</p>
<p>If you want to normalize the path (for existing path), use:</p>

<pre>    Path::Tiny::path(@parts)-&gt;realpath-&gt;stringify;
</pre> <h3>my $path = path_or_empty('folder, 'folder','filename');</h3>
<p>Like path, but returns '' if path doesn't exist.</p> <h3>dirname</h3>
<pre>    use Dancer2::FileUtils 'dirname';
    my $dir = dirname($path);
    # Same thing:
    use Path::Tiny qw&lt; path &gt;;
    my $dir       = path($path)-&gt;parent;
    my $as_string = $dir-&gt;stringify;
</pre>
<p>Fetches the directory name of a path On most OS, returns all but last level of file path. See Path::Tiny for details.</p> <h3>set_file_mode($fh, $charset);</h3>
<pre>    use Dancer2::FileUtils 'set_file_mode';
    set_file_mode($fh);
</pre>
<p>Applies the specified charset. Defaults to utf-8 if no charset is provided. An empty charset disables encoding layers.</p> <h3>my $fh = open_file('&lt;', $file, $charset) or die $message;</h3>
<pre>    use Dancer2::FileUtils 'open_file';
    my $fh = open_file('&lt;', $file) or die $message;
</pre>
<p>Calls open and returns a filehandle. If a charset is provided, opens the file in that encoding; otherwise defaults to utf-8. An empty charset disables encoding layers.</p> <h3>my $content = read_file_content($file, $charset);</h3>
<pre>    use Dancer2::FileUtils 'read_file_content';
    my @content = read_file_content($file);
    my $content = read_file_content($file);
</pre>
<p>Returns either the content of a file (whose filename is the input), or <i>undef</i> if the file could not be opened.</p>
<p>In array context it returns each line (as defined by $/) as a separate element; in scalar context returns the entire contents of the file.</p> <h3>my $content = read_glob_content($fh);</h3>
<pre>    use Dancer2::FileUtils 'read_glob_content';
    open my $fh, '&lt;', $file or die &quot;$!\n&quot;;
    binmode $fh, ':encoding(utf-8)';
    my @content = read_glob_content($fh);
    my $content = read_glob_content($fh);
</pre>
<p>Similar to <i>read_file_content</i>, only it accepts a file handle. It is assumed that the appropriate PerlIO layers are applied to the file handle. Returns the content and <b>closes the file handle</b>.</p> <h3>my $escaped_filename = escape_filename( $filename );</h3>
<p>Escapes characters in a filename that may alter a path when concatenated.</p>

<pre>  use Dancer2::FileUtils 'escape_filename';
  my $safe = escape_filename( &quot;a/../b.txt&quot; ); # a+2f+2e+2e+2fb+2etxt
</pre> <h2>EXPORT</h2>
<p>Nothing by default. You can provide a list of subroutines to import.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
