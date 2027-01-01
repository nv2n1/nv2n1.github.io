---
title: "File::Next(3)"
name: "file-next"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-next/"
description: "File::Next – File-finding iterator"
---

<p>File::Next – File-finding iterator</p> <h2>VERSION</h2>
<p>Version 1.18</p> <h2>SYNOPSIS</h2>
<p>File::Next is a lightweight, taint-safe file-finding module. It has no non-core prerequisites.</p><pre><code>    use File::Next;
    my $files = File::Next::files( '/tmp' );
    while ( defined ( my $file = $files-&gt;() ) ) {
        # do something...
    }</code></pre><h2>OPERATIONAL THEORY</h2>
<p>The two major functions, <b><i>files()</i></b><i></i> and <i></i><b><i>dirs()</i></b><i></i>, return an iterator that will walk through a directory tree. The simplest use case is:</p>

<pre>    use File::Next;
    my $iter = File::Next::files( '/tmp' );
    while ( defined ( my $file = $iter-&gt;() ) ) {
        print $file, &quot;\n&quot;;
    }
    # Prints...
    /tmp/foo.txt
    /tmp/bar.pl
    /tmp/baz/1
    /tmp/baz/2.txt
    /tmp/baz/wango/tango/purple.txt
</pre>
<p>Note that only files are returned by files()'s iterator. Directories are ignored.</p>
<p>In list context, the iterator returns a list containing <i>$dir</i><i></i>, <i></i><i>$file</i><i></i> and <i></i><i>$fullpath</i><i></i>, where <i></i><i>$fullpath</i><i></i> is what would get returned in scalar context.</p>
<p>The first parameter to any of the iterator factory functions may be a hashref of options.</p> <h2>ITERATORS</h2>
<p>For the three iterators, the \%options are optional.</p> <h3>files( [ \%options, ] @starting_points )</h3>
<p>Returns an iterator that walks directories starting with the items in <i>@starting_points</i><i></i>. Each call to the iterator returns another regular file.</p> <h3>dirs( [ \%options, ] @starting_points )</h3>
<p>Returns an iterator that walks directories starting with the items in <i>@starting_points</i><i></i>. Each call to the iterator returns another directory.</p> <h3>everything( [ \%options, ] @starting_points )</h3>
<p>Returns an iterator that walks directories starting with the items in <i>@starting_points</i><i></i>. Each call to the iterator returns another file, whether it's a regular file, directory, symlink, socket, or whatever.</p> <h3>from_file( [ \%options, ] $filename )</h3>
<p>Returns an iterator that iterates over each of the files specified in <i>$filename</i><i></i>. If <i></i><i>$filename</i><i></i> is &quot;-&quot;, then the files are read from STDIN.</p>
<p>The files are assumed to be in the file one filename per line. If <i>$nul_separated</i><i></i> is passed, then the files are assumed to be NUL-separated, as by &quot;find -print0&quot;.</p>
<p>If there are blank lines or empty filenames in the input stream, they are ignored.</p>
<p>Each filename is checked to see that it is a regular file or a named pipe. If the file does not exists or is a directory, then a warning is thrown to <i>warning_handler</i>, and the file is skipped.</p>
<p>The following options have no effect in &quot;from_files&quot;: <i>descend_filter</i>, <i>sort_files</i>, <i>follow_symlinks</i>.</p> <h2>SUPPORT FUNCTIONS</h2> <h3>sort_standard( $a, $b )</h3>
<p>A sort function for passing as a &quot;sort_files&quot; option:</p>

<pre>    my $iter = File::Next::files( {
        sort_files =&gt; \&amp;File::Next::sort_standard,
    }, 't/swamp' );
</pre>
<p>This function is the default, so the code above is identical to:</p>

<pre>    my $iter = File::Next::files( {
        sort_files =&gt; 1,
    }, 't/swamp' );
</pre> <h3>sort_reverse( $a, $b )</h3>
<p>Same as &quot;sort_standard&quot;, but in reverse.</p> <h3>reslash( $path )</h3>
<p>Takes a path with all forward slashes and rebuilds it with whatever is appropriate for the platform. For example 'foo/bar/bat' will become 'foo\bar\bat' on Windows.</p>
<p>This is really just a convenience function. I'd make it private, but <i>ack</i> wants it, too.</p> <h2>CONSTRUCTOR PARAMETERS</h2> <h3>file_filter -&gt; \&amp;file_filter</h3>
<p>The file_filter lets you check to see if it's really a file you want to get back. If the file_filter returns a true value, the file will be returned; if false, it will be skipped.</p>
<p>The file_filter function takes no arguments but rather does its work through a collection of variables.</p>
<ul> <li>$_ is the current filename within that directory</li> <li>$File::Next::dir is the current directory name</li> <li>$File::Next::name is the complete pathname to the file</li>
</ul>
<p>These are analogous to the same variables in File::Find.</p>

<pre>    my $iter = File::Next::files( { file_filter =&gt; sub { /\.txt$/ } }, '/tmp' );
</pre>
<p>By default, the <i>file_filter</i> is &quot;sub {1}&quot;, or &quot;all files&quot;.</p>
<p>This filter has no effect if your iterator is only returning directories.</p> <h3>descend_filter =&gt; \&amp;descend_filter</h3>
<p>The descend_filter lets you check to see if the iterator should descend into a given directory. Maybe you want to skip <i>CVS</i> and <i>.svn</i> directories.</p>

<pre>    my $descend_filter = sub { $_ ne &quot;CVS&quot; &amp;&amp; $_ ne &quot;.svn&quot; }
</pre>
<p>The descend_filter function takes no arguments but rather does its work through a collection of variables.</p>
<ul> <li>$_ is the current filename of the directory</li> <li>$File::Next::dir is the complete directory name</li>
</ul>
<p>The descend filter is NOT applied to any directory names specified as <i>@starting_points</i><i></i> in the constructor. For example,</p>

<pre>    my $iter = File::Next::files( { descend_filter =&gt; sub{0} }, '/tmp' );
</pre>
<p>always descends into <i>/tmp</i>, as you would expect.</p>
<p>By default, the <i>descend_filter</i> is &quot;sub {1}&quot;, or &quot;always descend&quot;.</p> <h3>error_handler =&gt; \&amp;error_handler</h3>
<p>If <i>error_handler</i> is set, then any errors will be sent through it. If the error is OS-related (ex. file not found, not permissions), the native error code is passed as a second argument. By default, this value is &quot;CORE::die&quot;. This function must NOT return.</p> <h3>warning_handler =&gt; \&amp;warning_handler</h3>
<p>If <i>warning_handler</i> is set, then any errors will be sent through it. By default, this value is &quot;CORE::warn&quot;. Unlike the <i>error_handler</i>, this function must return.</p> <h3>sort_files =&gt; [ 0 | 1 | \&amp;sort_sub]</h3>
<p>If you want files sorted, pass in some true value, as in &quot;sort_files =&gt; 1&quot;.</p>
<p>If you want a special sort order, pass in a sort function like &quot;sort_files =&gt; sub { $a-&gt;[1] cmp $b-&gt;[1] }&quot;. Note that the parms passed in to the sub are arrayrefs, where $a-&gt;[0] is the directory name, $a-&gt;[1] is the file name and $a-&gt;[2] is the full path. Typically you're going to be sorting on $a-&gt;[2].</p> <h3>follow_symlinks =&gt; [ 0 | 1 ]</h3>
<p>If set to false, the iterator will ignore any files and directories that are actually symlinks. This has no effect on non-Unixy systems such as Windows. By default, this is true.</p>
<p>Note that this filter does not apply to any of the <i>@starting_points</i><i></i> passed in to the constructor.</p>
<p>You should not set &quot;follow_symlinks =&gt; 0&quot; unless you specifically need that behavior. Setting &quot;follow_symlinks =&gt; 0&quot; can be a speed hit, because File::Next must check to see if the file or directory you're about to follow is actually a symlink.</p> <h3>nul_separated =&gt; [ 0 | 1 ]</h3>
<p>Used by the &quot;from_file&quot; iterator. Specifies that the files listed in the input file are separated by NUL characters, as from the &quot;find&quot; command with the &quot;-print0&quot; argument.</p> <h2>PRIVATE FUNCTIONS</h2> <h3>_setup( $default_parms, @<b>whatever_was_passed_to_files()</b> )</h3>
<p>Handles all the scut-work for setting up the parms passed in.</p>
<p>Returns a hashref of operational options, combined between <i>$passed_parms</i><i></i> and <i></i><i>$defaults</i><i></i>, plus the queue.</p>
<p>The queue prep stuff takes the strings in <i>@starting_points</i><i></i> and puts them in the format that queue needs.</p>
<p>The @queue that gets passed around is an array, with each entry an arrayref of $dir, $file and $fullpath.</p> <h3>_candidate_files( $parms, $dir )</h3>
<p>Pulls out the files/dirs that might be worth looking into in <i>$dir</i><i></i>. If <i></i><i>$dir</i><i></i> is the empty string, then search the current directory.</p>
<p><i>$parms</i><i></i> is the hashref of parms passed into File::Next constructor.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;File::Next::files must not be invoked as File::Next-&gt;files&quot;</dt> 
 
<dt>&quot;File::Next::dirs must not be invoked as File::Next-&gt;dirs&quot;</dt> 
 
<dt>&quot;File::Next::everything must not be invoked as File::Next-&gt;everything&quot;</dt> 

</dl>
<p>The interface functions do not allow for the method invocation syntax and throw errors with the messages above. You can work around this limitation with &quot;can&quot; in UNIVERSAL.</p>

<pre>    for my $file_system_feature (qw(dirs files)) {
        my $iterator = File::Next-&gt;can($file_system_feature)-&gt;($options, $target_directory);
        while (defined(my $name = $iterator-&gt;())) {
            # ...
        }
    }
</pre> <h2>SPEED TWEAKS</h2>
<dl> 
<dt>•</dt> 
<dd>Don't set &quot;follow_symlinks =&gt; 0&quot; unless you need it.</dd>
</dl> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &lt;http://github.com/petdance/file-next/issues&gt;.</p>
<p>Note that File::Next does NOT use &lt;http://rt.cpan.org&gt; for bug tracking.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc File::Next
</pre>
<p>You can also look for information at:</p>
<ul> <li>File::Next's bug queue <p>&lt;http://github.com/petdance/file-next/issues&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/File-Next&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/File-Next&gt;</p> </li> <li>Source code repository <p>&lt;http://github.com/petdance/file-next/tree/master&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>All file-finding in this module is adapted from Mark Jason Dominus' marvelous <i>Higher Order Perl</i>, page 126.</p>
<p>Thanks to these fine contributors: Varadinsky, Paulo Custodio, Gerhard Poul, Brian Fraser, Todd Rinaldo, Bruce Woodward, Christopher J. Madsen, Bernhard Fisseni and Rob Hoelz.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2017 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
