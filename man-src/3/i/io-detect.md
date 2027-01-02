---
title: "IO::Detect(3)"
name: "io-detect"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-detect/"
description: "IO::Detect – is this a frickin' filehandle or what?!"
---

<p>IO::Detect – is this a frickin' filehandle or what?!</p> <h2>SYNOPSIS</h2>
<pre><code>        use IO::Detect;
        
        if (is_filehandle $fh)
        {
                my $line = &lt;$fh&gt;;
        }</code></pre><h2>DESCRIPTION</h2>
<p>It is stupidly complicated to detect whether a given scalar is a filehandle (or something filehandle like) in Perl. This module attempts to do so, but probably falls short in some cases. The primary advantage of using this module is that it gives you somebody to blame (me) if your code can't detect a filehandle.</p>
<p>The main use case for IO::Detect is for when you are writing functions and you want to allow the caller to pass a file as an argument without being fussy as to whether they pass a file name or a file handle.</p> <h3>Functions</h3>
<p>Each function takes a single argument, or if called with no argument, operates on $_.</p>
<dl> 
<dt>&quot;is_filehandle $thing&quot;</dt> 
<dd>Theoretically returns true if and only if $thing is a file handle, or may be treated as a filehandle. That includes blessed references to filehandles, things that inherit from IO::Handle, etc. <p>It's never going to work 100%. What Perl allows you to use as a filehandle is mysterious and somewhat context-dependent, as the following code illustrates.</p>  <pre>        my $fh = &quot;STD&quot; . &quot;OUT&quot;;
        print $fh &quot;Hello World!\n&quot;;
    </pre> </dd> 
<dt>&quot;is_filename $thing&quot;</dt> 
<dd>Returns true if $thing is a IO::All object or Path::Class::Entity or &quot;any non-reference, non-zero-length string with no line breaks&quot;. That's because depending on your operating system, virtually anything can be used as a filename. (In fact, on many systems, including Linux, filenames can contain line breaks. However, this is unlikely to be intentional.) <p>This function doesn't tell you whether $thing is an existing file on your system. It attempts to tell you whether $thing could possibly be a filename on some system somewhere.</p> </dd> 
<dt>&quot;is_fileuri $thing&quot;</dt> 
<dd>Returns true if $thing is a URI beginning with &quot;file://&quot;. It allows for URI objects, RDF::Trine::Node::Resource objects, strings and objects that overload stringification. <p>This function actually returns an &quot;interesting value of true&quot;. The value returned is a URI::file object.</p> </dd> 
<dt>&quot;as_filehandle $thing, $mode&quot;</dt> 
<dd>Returns $thing if it is a filehandle; otherwise opens it with mode $mode (croaking if it cannot be opened). $mode defaults to &quot;&lt;&quot; (read access). <p>This function is not exported by default, but needs to be requested explicitly:</p>  <pre>        use IO::Detect qw(as_filehandle);
    </pre> <p>You may even specify a different default mode, or import it several times with different names:</p>  <pre>        use IO::Detect 
          as_filehandle =&gt; { -as =&gt; 'as_filehandle_read',  mode =&gt; '&lt;' },
          as_filehandle =&gt; { -as =&gt; 'as_filehandle_write', mode =&gt; '&gt;' };
    </pre> </dd>
</dl> <h3>Smart Matching</h3>
<p>You can import three constants for use in smart matching:</p>

<pre>        use IO::Detect -smartmatch;
</pre>
<p>These constants are:</p>
<dl> 
<dt>&quot;FileHandle&quot;</dt> 
 
<dt>&quot;FileName&quot;</dt> 
 
<dt>&quot;FileUri&quot;</dt> 

</dl>
<p>They can be used like this:</p>

<pre>        if ($file ~~ FileHandle)
        {
                ...
        }
</pre>
<p>Note that there does exist a FileHandle package in Perl core. This module attempts to do the right thing so that &quot;FileHandle-&gt;new&quot; still works, but there are conceivably places this could go wrong, or be plain old confusing.</p>
<p>Although &quot;is_filehandle&quot; and its friends support Perl 5.8 and above, smart match is only available in Perl 5.10 onwards.</p> <h3>Use with Scalar::Does</h3>
<p>The smart match constants can also be used with Scalar::Does:</p>

<pre>        if (does $file, FileHandle)
        {
                ...;
        }
        elsif (does $file, FileName)
        {
                ...;
        }
</pre> <h3>Precedence</h3>
<p>Because there is some overlap/ambiguity between what is a filehandle and what is a filename, etc, if you need to detect between them, I recommend checking &quot;is_filehandle&quot; first, then &quot;is_fileuri&quot; and falling back to &quot;is_filename&quot;.</p>

<pre>        for ($file)
        {
                when (FileHandle)  { ... }
                when (FileUri)     { ... }
                when (FileName)    { ... }
                default            { die &quot;$file is not a file!&quot; }
        }
</pre> <h3>Export</h3>
<p>Like Scalar::Does, IO::Detect plays some tricks with namespace::clean to ensure that any functions it exports to your namespace are cleaned up when you're finished with them.</p>
<p><i>Duck Typing</i></p>
<p>In some cases you might be happy to accept something less than a complete file handle. In this case you can import a customised &quot;duck type&quot; test...</p>

<pre>        use IO::Detect
                -default,
                ducktype =&gt; {
                        -as     =&gt; 'is_slurpable',
                        methods =&gt; [qw(getlines close)],
                };
        
        sub do_something_with_a_file
        {
                my $f = shift;
                if ( is_filehandle $f or is_slurpable $f )
                        { ... }
                elsif ( is_filename $f )
                        { ... }
        }
</pre>
<p>Duck type test functions only test that the argument is blessed and can do all of the specified methods. They don't test any other aspect of &quot;filehandliness&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=IO-Detect&gt;.</p> <h2>SEE ALSO</h2>
<p>This module is an attempt to capture some of the wisdom from this PerlMonks thread &lt;http://www.perlmonks.org/?node_id=980665&gt; into executable code.</p>
<p>Various other modules that may be of interest, in no particular order... Scalar::Does, Scalar::Util, FileHandle, IO::Handle, IO::Handle::Util, IO::All, Path::Class, URI::file.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2014, 2017 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
