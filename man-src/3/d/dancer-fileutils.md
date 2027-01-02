---
title: "Dancer::FileUtils(3)"
name: "dancer-fileutils"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-fileutils/"
description: "Dancer::FileUtils – helper providing file utilities"
---

<p>Dancer::FileUtils – helper providing file utilities</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer::FileUtils qw/dirname path/;
    # for 'path/to/file'
    my $dir  = dirname($path); # returns 'path/to'
    my $path = path($path);    # returns '/abs/path/to/file'
    use Dancer::FileUtils qw/path read_file_content/;
    my $content = read_file_content( path( 'folder', 'folder', 'file' ) );
    my @content = read_file_content( path( 'folder', 'folder', 'file' ) );
    use Dancer::FileUtils qw/read_glob_content set_file_mode/;
    open my $fh, '&lt;', $file or die "$!\n";
    set_file_mode($fh);
    my @content = read_file_content($fh);
    my $content = read_file_content($fh);</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::FileUtils includes a few file related utilities related that Dancer uses internally. Developers may use it instead of writing their own file reading subroutines or using additional modules.</p> <h2>SUBROUTINES/METHODS</h2> <h3>dirname</h3>
<pre>    use Dancer::FileUtils 'dirname';
    my $dir = dirname($path);
</pre>
<p>Exposes File::Basename's <i>dirname</i>, to allow fetching a directory name from a path. On most OS, returns all but last level of file path. See File::Basename for details.</p> <h3>open_file</h3>
<pre>    use Dancer::FileUtils 'open_file';
    my $fh = open_file('&lt;', $file) or die $message;
</pre>
<p>Calls open and returns a filehandle. Takes in account the 'charset' setting from Dancer's configuration to open the file in the proper encoding (or defaults to utf-8 if setting not present).</p> <h3>path</h3>
<pre>    use Dancer::FileUtils 'path';
    my $path = path( 'folder', 'folder', 'filename');
</pre>
<p>Provides comfortable path resolving, internally using File::Spec.</p> <h3>read_file_content</h3>
<pre>    use Dancer::FileUtils 'read_file_content';
    my @content = read_file_content($file);
    my $content = read_file_content($file);
</pre>
<p>Returns either the content of a file (whose filename is the input), <i>undef</i> if the file could not be opened.</p>
<p>In array context it returns each line (as defined by $/) as a separate element; in scalar context returns the entire contents of the file.</p> <h3>read_glob_content</h3>
<pre>    use Dancer::FileUtils 'read_glob_content';
    open my $fh, '&lt;', $file or die &quot;$!\n&quot;;
    my @content = read_glob_content($fh);
    my $content = read_glob_content($fh);
</pre>
<p>Same as <i>read_file_content</i>, only it accepts a file handle. Returns the content and <b>closes the file handle</b>.</p> <h3>set_file_mode</h3>
<pre>    use Dancer::FileUtils 'set_file_mode';
    set_file_mode($fh);
</pre>
<p>Applies charset setting from Dancer's configuration. Defaults to utf-8 if no charset setting.</p> <h2>EXPORT</h2>
<p>Nothing by default. You can provide a list of subroutines to import.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
