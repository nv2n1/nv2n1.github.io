---
title: "SVN::Web::DiffParser(3)"
name: "svn-web-diffparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-diffparser/"
description: "SVN::Web::DiffParser – Parse patch files containing unified and standard diffs"
---

<p>SVN::Web::DiffParser – Parse patch files containing unified and standard diffs</p> <h2>NOTE</h2>
<p>This is Text::Diff::Parser, plus some local bug fixes that were exposed by use with SVN::Web. For more details about Text::Diff::Parser please see CPAN.</p> <h2>SYNOPSIS</h2>
<pre><code>    use SVN::Web::DiffParser;
    # create the object
    my $parser = SVN::Web::DiffParser-&gt;new();
    # With options
    $parser = SVN::Web::DiffParser-&gt;new( Simplify=&gt;1, # simplify the diff
                                       Strip=&gt;2 );  # strip 2 directories
    # Create object.  Parse $file
    $parser = SVN::Web::DiffParser-&gt;new( $file );
    $parser = SVN::Web::DiffParser-&gt;new( File=&gt;$file );
    # Create object.  Parse text
    my $parser = SVN::Web::DiffParser-&gt;new( $text );
    $parser = SVN::Web::DiffParser-&gt;new( Diff=&gt;$text );
    # parse a file
    $parser-&gt;parse_file( $filename );
    # parse a string
    $parser-&gt;parse( $text );
    
    # Remove no-change lines.  Combine line substitutions
    $parser-&gt;simplify;
    # Find results
    foreach my $change ( $parser-&gt;changes ) {
        print "File1: ", $change-&gt;filename1;
        print "Line1: ", $change-&gt;line1;
        print "File2: ", $change-&gt;filename2;
        print "Line2: ", $change-&gt;line2;
        print "Type: ", $change-&gt;type;
        my $size = $change-&gt;size;
        foreach my $line ( 0..($size-1) ) {
            print "Line: ", $change-&gt;line( $size );
        }
    }
    # In scalar context, returns the number of changes
    my $n = $parser-&gt;changes;
    print "There are $n changes", 
    # Get the changes to a given file
    my @changes = $parser-&gt;changes( 'Makefile.PL' );
    # Get list of files changed by the diff
    my @files = $parser-&gt;files;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SVN::Web::DiffParser&quot; parses diff files and patches. It allows you to access the changes to a file in a standardized way, even if multiple patch formats are used.</p>
<p>A diff may be viewed a series of operations on a file, either adding, removing or modifying lines of one file (the &quot;from-file&quot;) to produce another file (the &quot;to-file&quot;). Diffs are generally produced either by hand with diff, or by your version control system (&quot;cvs diff&quot;, &quot;svn diff&quot;, ...). Some diff formats, notably unified diffs, also contain null operations, that is lines that</p>
<p>&quot;SVN::Web::DiffParser&quot; currently parses unified diff format and standard diff format.</p>
<p>Unified diffs look like the following.</p>

<pre>    --- Filename1 2006-04-12 18:47:22.000000000 -0400
    +++ Filename2 2006-04-12 19:21:16.000000000 -0400
    @@ -1,4 +1,6 @@
     ONE
     TWO
    -THREE
    +honk
     FOUR
    +honk
    +honk
</pre>
<p>Standard diffs look like the following.</p>

<pre>    diff something something.4
    3c3
    &lt; THREE
    ---
    &gt; honk
    4a5,6
    &gt; honk
    &gt; honk
</pre>
<p>The diff line isn't in fact part of the format but is necessary to find which files the chunks deal with. It is output by &quot;cvs diff&quot; and &quot;svn diff&quot; so that isn't a problem.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $parser = SVN::Web::DiffParser-&gt;new;
    $parser = SVN::Web::DiffParser-&gt;new( $file );
    $parser = SVN::Web::DiffParser-&gt;new( $handle );
    $parser = SVN::Web::DiffParser-&gt;new( %params );
    $parser = SVN::Web::DiffParser-&gt;new( \%params );
</pre>
<p>Object constructor.</p>
<dl> 
<dt>Diff</dt> 
<dd>String that contains a diff. This diff will be parse before &quot;new&quot; returns.</dd> 
<dt>File</dt> 
<dd>File name or file handle that is parsed before &quot;new&quot; returns.</dd> 
<dt>Simplify</dt> 
<dd>Simplifying a patch involves dropping all null-operations and converting and remove operation followed by an add operation (or an add followed by a remove) of the same size on the same lines into a modify operation.</dd> 
<dt>Strip</dt> 
<dd>Strip N leading directories from all filenames. Less then useful for standard diffs produced by &quot;cvs diff&quot;, because they don't contain directory information.</dd> 
<dt>Verbose</dt> 
<dd>If true, print copious details of what is going on.</dd>
</dl> <h3>parse_file</h3>
<pre>    $parser-&gt;parse_file( $file );
    $parser-&gt;parse_file( $handle );
</pre>
<p>Read and parse the file or file handle specified. Will &quot;die&quot; if it fails, returns true on success. Contents of the file may then be accessed with &quot;changes&quot; and &quot;files&quot;.</p> <h3>parse</h3>
<pre>    $parser-&gt;parse( $string );
</pre>
<p>Parses the diff present in $string. Will &quot;die&quot; if it fails, returns true on success. Contents of the file may then be accessed with &quot;changes&quot; and &quot;files&quot;.</p> <h3>files</h3>
<pre>    %files = $parser-&gt;files;
</pre>
<p>Fetch a list of all the files that were referenced in the patch. The keys are original files (&quot;from-file&quot;) and the values are the modified files (&quot;to-file&quot;).</p> <h3>changes</h3>
<pre>    @changes = $parser-&gt;changes;
    $n = $parser-&gt;changes;
    @changes = $parser-&gt;changes( $file );
    $n = $parser-&gt;changes( $file );
</pre>
<p>Return all the operations (array context) or the number of operations in the patch file. If $file is specified, only returns changes to that file (&quot;from-file&quot; or &quot;to-file&quot;).</p>
<p>Elements of the returned array are change objects, as described in &quot;CHANGE METHODS&quot; below.</p> <h2>CHANGE METHODS</h2>
<p>The &quot;changes&quot; method returns an array of objects that describe each operation. You may use the following methods to find out details of the operation.</p> <h3>type</h3>
<p>Returns the type of operation, either 'ADD', 'REMOVE', 'MODIFY' or '' (null operation).</p> <h3>filename1</h3>
<p>Filename of the &quot;from-file&quot;.</p> <h3>filename2</h3>
<p>Filename of the &quot;to-file&quot;.</p> <h3>line1</h3>
<p>Line in the &quot;from-file&quot; the operation starts at.</p> <h3>line2</h3>
<p>Line in the &quot;to-file&quot; the operation starts at.</p> <h3>size</h3>
<p>Number of lines affected by this operation.</p> <h3>text</h3>
<pre>    @lines = $ch-&gt;text;
    $line  = $ch-&gt;text( $N );
</pre>
<p>Fetch the text of the line $N if present or all lines of affected by this operation. For '' (null) and 'REMOVE' operations, these are the lines present before the operation was done ('from-file'. For 'ADD' and 'MODIFY' operations, these are the lines present after the operation was done ('to-file'.</p> <h2>BUGS</h2>
<p>I'm not 100% sure of standard diff handling.</p>
<p>Missing support for context diffs.</p> <h2>SEE ALSO</h2>
<p>Text::Diff, Arch, diff.</p> <h2>AUTHOR</h2>
<p>Philip Gwyn, &lt;gwyn-at-cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Philip Gwyn</p>
<p>Copyright (C) 2012 by Dean Hamstead</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
