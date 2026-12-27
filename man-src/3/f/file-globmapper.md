---
title: "File::GlobMapper(3)"
name: "file-globmapper"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-globmapper/"
description: "File::GlobMapper – Extend File Glob to Allow Input and Output Files"
---

<p>File::GlobMapper – Extend File Glob to Allow Input and Output Files</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::GlobMapper qw( globmap );
    my $aref = globmap $input =&gt; $output
        or die $File::GlobMapper::Error ;
    my $gm = File::GlobMapper-&gt;new( $input =&gt; $output )
        or die $File::GlobMapper::Error ;</code></pre><h2>DESCRIPTION</h2>
<p>This module needs Perl5.005 or better.</p>
<p>This module takes the existing &quot;File::Glob&quot; module as a starting point and extends it to allow new filenames to be derived from the files matched by &quot;File::Glob&quot;.</p>
<p>This can be useful when carrying out batch operations on multiple files that have both an input filename and output filename and the output file can be derived from the input filename. Examples of operations where this can be useful include, file renaming, file copying and file compression.</p> <h3>Behind The Scenes</h3>
<p>To help explain what &quot;File::GlobMapper&quot; does, consider what code you would write if you wanted to rename all files in the current directory that ended in &quot;.tar.gz&quot; to &quot;.tgz&quot;. So say these files are in the current directory</p>

<pre>    alpha.tar.gz
    beta.tar.gz
    gamma.tar.gz
</pre>
<p>and they need renamed to this</p>

<pre>    alpha.tgz
    beta.tgz
    gamma.tgz
</pre>
<p>Below is a possible implementation of a script to carry out the rename (error cases have been omitted)</p>

<pre>    foreach my $old ( glob &quot;*.tar.gz&quot; )
    {
        my $new = $old;
        $new =~ s#(.*)\.tar\.gz$#$1.tgz# ;
        rename $old =&gt; $new
            or die &quot;Cannot rename '$old' to '$new': $!\n;
    }
</pre>
<p>Notice that a file glob pattern &quot;*.tar.gz&quot; was used to match the &quot;.tar.gz&quot; files, then a fairly similar regular expression was used in the substitute to allow the new filename to be created.</p>
<p>Given that the file glob is just a cut-down regular expression and that it has already done a lot of the hard work in pattern matching the filenames, wouldn't it be handy to be able to use the patterns in the fileglob to drive the new filename?</p>
<p>Well, that's <i>exactly</i> what &quot;File::GlobMapper&quot; does.</p>
<p>Here is same snippet of code rewritten using &quot;globmap&quot;</p>

<pre>    for my $pair (globmap '&lt;*.tar.gz&gt;' =&gt; '&lt;#1.tgz&gt;' )
    {
        my ($from, $to) = @$pair;
        rename $from =&gt; $to
            or die &quot;Cannot rename '$old' to '$new': $!\n;
    }
</pre>
<p>So how does it work?</p>
<p>Behind the scenes the &quot;globmap&quot; function does a combination of a file glob to match existing filenames followed by a substitute to create the new filenames.</p>
<p>Notice how both parameters to &quot;globmap&quot; are strings that are delimited by &lt;&gt;. This is done to make them look more like file globs - it is just syntactic sugar, but it can be handy when you want the strings to be visually distinctive. The enclosing &lt;&gt; are optional, so you don't have to use them - in fact the first thing globmap will do is remove these delimiters if they are present.</p>
<p>The first parameter to &quot;globmap&quot;, &quot;*.tar.gz&quot;, is an <i>Input File Glob</i>. Once the enclosing &quot;&lt; ... &gt;&quot; is removed, this is passed (more or less) unchanged to &quot;File::Glob&quot; to carry out a file match.</p>
<p>Next the fileglob &quot;*.tar.gz&quot; is transformed behind the scenes into a full Perl regular expression, with the additional step of wrapping each transformed wildcard metacharacter sequence in parenthesis.</p>
<p>In this case the input fileglob &quot;*.tar.gz&quot; will be transformed into this Perl regular expression</p>

<pre>    ([^/]*)\.tar\.gz
</pre>
<p>Wrapping with parenthesis allows the wildcard parts of the Input File Glob to be referenced by the second parameter to &quot;globmap&quot;, &quot;#1.tgz&quot;, the <i>Output File Glob</i>. This parameter operates just like the replacement part of a substitute command. The difference is that the &quot;#1&quot; syntax is used to reference sub-patterns matched in the input fileglob, rather than the $1 syntax that is used with perl regular expressions. In this case &quot;#1&quot; is used to refer to the text matched by the &quot;*&quot; in the Input File Glob. This makes it easier to use this module where the parameters to &quot;globmap&quot; are typed at the command line.</p>
<p>The final step involves passing each filename matched by the &quot;*.tar.gz&quot; file glob through the derived Perl regular expression in turn and expanding the output fileglob using it.</p>
<p>The end result of all this is a list of pairs of filenames. By default that is what is returned by &quot;globmap&quot;. In this example the data structure returned will look like this</p>

<pre>     ( ['alpha.tar.gz' =&gt; 'alpha.tgz'],
       ['beta.tar.gz'  =&gt; 'beta.tgz' ],
       ['gamma.tar.gz' =&gt; 'gamma.tgz']
     )
</pre>
<p>Each pair is an array reference with two elements - namely the <i>from</i> filename, that &quot;File::Glob&quot; has matched, and a <i>to</i> filename that is derived from the <i>from</i> filename.</p> <h3>Limitations</h3>
<p>&quot;File::GlobMapper&quot; has been kept simple deliberately, so it isn't intended to solve all filename mapping operations. Under the hood &quot;File::Glob&quot; (or for older versions of Perl, &quot;File::BSDGlob&quot;) is used to match the files, so you will never have the flexibility of full Perl regular expression.</p> <h3>Input File Glob</h3>
<p>The syntax for an Input FileGlob is identical to &quot;File::Glob&quot;, except for the following</p>
<dl> 
<dt>1.</dt> 
<dd>No nested {}</dd> 
<dt>2.</dt> 
<dd>Whitespace does not delimit fileglobs.</dd> 
<dt>3.</dt> 
<dd>The use of parenthesis can be used to capture parts of the input filename.</dd> 
<dt>4.</dt> 
<dd>If an Input glob matches the same file more than once, only the first will be used.</dd>
</dl>
<p>The syntax</p>
<dl> 
<dt><b>~</b></dt> 
 
<dt><b>~user</b></dt> 
 
<dt><b>.</b></dt> 
<dd>Matches a literal '.'. Equivalent to the Perl regular expression  <pre>    \.
    </pre> </dd> 
<dt><b>*</b></dt> 
<dd>Matches zero or more characters, except '/'. Equivalent to the Perl regular expression  <pre>    [^/]*
    </pre> </dd> 
<dt><b>?</b></dt> 
<dd>Matches zero or one character, except '/'. Equivalent to the Perl regular expression  <pre>    [^/]?
    </pre> </dd> 
<dt><b>\</b></dt> 
<dd>Backslash is used, as usual, to escape the next character.</dd> 
<dt><b>[]</b></dt> 
<dd>Character class.</dd> 
<dt><b>{,}</b></dt> 
<dd>Alternation</dd> 
<dt><b>()</b></dt> 
<dd>Capturing parenthesis that work just like perl</dd>
</dl>
<p>Any other character it taken literally.</p> <h3>Output File Glob</h3>
<p>The Output File Glob is a normal string, with 2 glob-like features.</p>
<p>The first is the '*' metacharacter. This will be replaced by the complete filename matched by the input file glob. So</p>

<pre>    *.c *.Z
</pre>
<p>The second is</p>
<p>Output FileGlobs take the</p>
<dl> 
<dt>&quot;*&quot;</dt> 
<dd>The &quot;*&quot; character will be replaced with the complete input filename.</dd> 
<dt>#1</dt> 
<dd>Patterns of the form /#\d/ will be replaced with the</dd>
</dl> <h3>Returned Data</h3> <h2>EXAMPLES</h2> <h3>A Rename script</h3>
<p>Below is a simple &quot;rename&quot; script that uses &quot;globmap&quot; to determine the source and destination filenames.</p>

<pre>    use File::GlobMapper qw(globmap) ;
    use File::Copy;
    die &quot;rename: Usage rename 'from' 'to'\n&quot;
        unless @ARGV == 2 ;
    my $fromGlob = shift @ARGV;
    my $toGlob   = shift @ARGV;
    my $pairs = globmap($fromGlob, $toGlob)
        or die $File::GlobMapper::Error;
    for my $pair (@$pairs)
    {
        my ($from, $to) = @$pair;
        move $from =&gt; $to ;
    }
</pre>
<p>Here is an example that renames all c files to cpp.</p>

<pre>    $ rename '*.c' '#1.cpp'
</pre> <h3>A few example globmaps</h3>
<p>Below are a few examples of globmaps</p>
<p>To copy all your .c file to a backup directory</p>

<pre>    '&lt;/my/home/*.c&gt;'    '&lt;/my/backup/#1.c&gt;'
</pre>
<p>If you want to compress all</p>

<pre>    '&lt;/my/home/*.[ch]&gt;'    '&lt;*.gz&gt;'
</pre>
<p>To uncompress</p>

<pre>    '&lt;/my/home/*.[ch].gz&gt;'    '&lt;/my/home/#1.#2&gt;'
</pre> <h2>SEE ALSO</h2>
<p>File::Glob</p> <h2>AUTHOR</h2>
<p>The <i>File::GlobMapper</i> module was written by Paul Marquess, <i>pmqs@cpan.org</i>.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005 Paul Marquess. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
