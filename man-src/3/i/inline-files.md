---
title: "Inline::Files(3)"
name: "inline-files"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-files/"
description: "Inline::Files – Multiple virtual files at the end of your code"
---

<p>Inline::Files – Multiple virtual files at the end of your code</p> <h2>VERSION</h2>
<p>This document describes version 0.69 of Inline::Files, released June 24, 2015.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Inline::Files;
    my Code $here;
    # etc.
    # etc.
    # etc.
    __FOO__
    This is a virtual file at the end
    of the data
    
    __BAR__
    This is another
    virtual
    file
    __FOO__
    This is yet another 
    such file</code></pre><h2>WARNING</h2>
<p>It is possible that this module may overwrite the source code in files that use it. To protect yourself against this possibility, you are <i>strongly</i> advised to use the &quot;-backup&quot; option described in &quot;Safety first&quot;.</p>
<p>This module is still experimental. Regardless of whether you use &quot;-backup&quot; or not, by using this module you agree that the authors will b&lt;under no circumstances&gt; be responsible for any loss of data, code, time, money, or limbs, or for any other disadvantage incurred as a result of using Inline::Files.</p> <h2>DESCRIPTION</h2>
<p>Inline::Files generalizes the notion of the &quot;__DATA__&quot; marker and the associated &quot;&lt;DATA&gt;&quot; filehandle, to an arbitrary number of markers and associated filehandles.</p>
<p>When you add the line:</p>

<pre>    use Inline::Files;
</pre>
<p>to a source file you can then specify an arbitrary number of distinct virtual files at the end of the code. Each such virtual file is marked by a line of the form:</p>

<pre>    __SOME_SYMBOL_NAME_IN_UPPER_CASE__
</pre>
<p>The following text -- up to the next such marker -- is treated as a file, whose (pseudo-)name is available as an element of the package array @SOME_SYMBOL_NAME_IN_UPPER_CASE. The name of the first virtual file with this marker is also available as the package scalar $SOME_SYMBOL_NAME_IN_UPPER_CASE.</p>
<p>The filehandle of the same name is magical -- just like &quot;ARGV&quot; -- in that it automatically opens itself when first read. Furthermore -- just like &quot;ARGV&quot; -- the filehandle re-opens itself to the next appropriate virtual file (by &quot;shift&quot;-ing the first element of @SOME_SYMBOL_NAME_IN_UPPER_CASE into $SOME_SYMBOL_NAME_IN_UPPER_CASE) whenever it reaches EOF.</p>
<p>So, just as with &quot;ARGV&quot;, you can treat all the virtual files associated with a single symbol either as a single, multi-part file:</p>

<pre>    use Inline::Files;
    while (&lt;FILE&gt;) {
        print &quot;$FILE: $_&quot;;
    }
    __FILE__
    File 1
    here
    __FILE__
    File 2
    here
    __OTHER_FILE__
    Other file 1
    __FILE__
    File 3
    here
</pre>
<p>or as a series of individual files:</p>

<pre>    use Inline::Files;
    foreach $filename (@FILE) {
        open HANDLE, $filename;
        print &quot;&lt;&lt;$filename&gt;&gt;\n&quot;;
        while (&lt;HANDLE&gt;) {
            print;
        }
    }
    __FILE__
    File 1
    here
    __FILE__
    File 2
    here
    __OTHER_FILE__
    Other file 1
    __FILE__
    File 3
    here
</pre>
<p>Note that these two examples completely ignore the lines:</p>

<pre>    __OTHER_FILE__
    Other file 1
</pre>
<p>which would be accessed via the &quot;OTHER_FILE&quot; filehandle.</p>
<p>Unlike &quot;&lt;ARGV&gt;&quot;/@ARGV/$ARGV, Inline::Files also makes use of the hash associated with an inline file's symbol. That is, when you create an inline file with a marker &quot;__WHATEVER__&quot;, the hash %WHATEVER will contain information about that file. That information is:</p>
<dl> 
<dt>$WHATEVER{file}</dt> 
<dd>The name of the disk file in which the inlined &quot;__WHATEVER__&quot; files were defined;</dd> 
<dt>$WHATEVER{line}</dt> 
<dd>The line (starting from 1) at which the current inline &quot;__WHATEVER__&quot; file being accessed by &quot;&lt;WHATEVER&gt;&quot; started.</dd> 
<dt>$WHATEVER{offset}</dt> 
<dd>The byte offset (starting from 0) at which the current inline &quot;__WHATEVER__&quot; file being accessed by &quot;&lt;WHATEVER&gt;&quot; started.</dd> 
<dt>$WHATEVER{writable}</dt> 
<dd>Whether the the current inline file being accessed by &quot;&lt;WHATEVER&gt;&quot; is opened for output.</dd>
</dl>
<p>The hash and its elements are read-only and the entry values are only meaningful when the corresponding filehandle is open.</p> <h3>Writable virtual files</h3>
<p>If the source file that uses Inline::Files is itself writable, then the virtual files it contains may also be opened for write access. For example, here is a very simple persistence mechanism:</p>

<pre>    use Inline::Files;
    use Data::Dumper;
    open CACHE or die $!;   # read access (uses $CACHE to locate file)
    eval join &quot;&quot;, &lt;CACHE&gt;;
    close CACHE or die $!;
    print &quot;\$var was '$var'\n&quot;;
    while (&lt;&gt;) {
        chomp;
        $var = $_;
        print &quot;\$var now '$var'\n&quot;;
    }
    open CACHE, &quot;&gt;$CACHE&quot; or die $!;    # write access
    print CACHE Data::Dumper-&gt;Dump([$var],['var']);
    close CACHE or die $!;
    __CACHE__
    $var = 'Original value';
</pre>
<p><i>Unlike</i> &quot;ARGV&quot;, if a virtual file is part of a writable file and is automagically opened, it is opened for full read/write access. So the above example, could be even simpler:</p>

<pre>    use Inline::Files;
    use Data::Dumper;
    eval join &quot;&quot;, &lt;CACHE&gt;;      # Automagically opened
    print &quot;\$var was '$var'\n&quot;;
    while (&lt;&gt;) {
        chomp;
        $var = $_;
        print &quot;\$var now '$var'\n&quot;;
    }
    seek CACHE, 0, 0;
    print CACHE Data::Dumper-&gt;Dump([$var],['var']);
    __CACHE__
    $var = 'Original value';
</pre>
<p>In either case, the original file is updated only at the end of execution, on an explicit &quot;close&quot; of the virtual file's handle, or when &quot;Inline::Files::Virtual::vf_save&quot; is explicitly called.</p> <h3>Creating new Inline files on the fly.</h3>
<p>You can also open up new Inline output files at run time. Simply use the open function with a valid new Inline file handle name and <b>no</b> file name. Like this:</p>

<pre>    use Inline::Files;
    open IFILE, '&gt;';
    print IFILE &quot;This line will be placed into a new Inline file\n&quot;;
    print IFILE &quot;which is marked by '__IFILE__'\n&quot;;
</pre> <h3>Safety first</h3>
<p>Because Inline::Files handles are often read-write, it's possible to accidentally nuke your hard-won data. But Inline::Files can save you from yourself.</p>
<p>If Inline::Files is loaded with the &quot;-backup&quot; option:</p>

<pre>    use Inline::Files -backup;
</pre>
<p>then the source file that uses it is backed up before the inline files are extracted. The backup file is the name of the source file with the suffix &quot;.bak&quot; appended.</p>
<p>You can also specify a different name for the backup file, by associating that name with the &quot;-backup&quot; flag:</p>

<pre>    use Inline::Files -backup =&gt; '/tmp/sauve_qui_peut';
</pre> <h2>SEE ALSO</h2>
<p>The Inline::Files::Virtual module</p>
<p>The Filter::Util::Call module</p> <h3>BUGS ADDED BY</h3>
<p>Alberto Simoes (ambs@cpan.org)</p> <h2>UNWITTING PAWN OF AN AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>EVIL MASTERMIND BEHIND IT ALL</h2>
<p>Brian Ingerson (INGY@cpan.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2009. Damian Conway. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
