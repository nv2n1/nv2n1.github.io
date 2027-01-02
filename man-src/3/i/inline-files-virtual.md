---
title: "Inline::Files::Virtual(3)"
name: "inline-files-virtual"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-files-virtual/"
description: "Inline::Files::Virtual – Multiple virtual files in a single file"
---

<p>Inline::Files::Virtual – Multiple virtual files in a single file</p> <h2>VERSION</h2>
<p>This document describes version 0.53 of Inline::Files::Virtual, released May 25, 2001.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Inline::Files::Virtual;
    # Load actual file, extracting virtual files that start with "^&lt;VF&gt;\n"
    @virtual_filenames = vf_load($actual_file, "^&lt;VF&gt;\n");
    
    # Open one of the virtual files for reading
    open(FILE, $virtual_filenames[0]) or die;
    
    print while &lt;FILE&gt;;
    
    close(FILE);
    # Open one of the virtual files for appending
    open(FILE, "&gt;&gt; $virtual_filenames[1]") or die;
    
    print FILE "extra text";
    printf FILE "%6.2", $number;
    
    close(FILE);
    
    # Actual file will be updated at this point</code></pre><h2>WARNING</h2>
<p>This module is still experimental. Careless use of it will almost certainly cause the source code in files that use it to be overwritten. You are <i>strongly</i> advised to use the Inline::Files module instead.</p>
<p>If you chose to use this module anyway, you thereby agree that the authors will b&lt;under no circumstances&gt; be responsible for any loss of data, code, time, money, or limbs, or for any other disadvantage incurred as a result of using Inline::Files.</p> <h2>DESCRIPTION</h2>
<p>This module allows you to treat a single disk file as a collection of virtual files, which may then be individually opened for reading or writing. Virtual files which have been modified are written back to their actual disk at the end of the program's execution (or earlier if the &quot;vf_save&quot; subroutine is explicitly called).</p>
<p>Each such virtual file is introduced by a start-of-virtual-file marker (SOVFM). This may be any sequence (or pattern) of characters that marks the beginning of the content of a virtual file. For example, the string &quot;--&quot; might be used:</p>

<pre>        --
        Contents of virtual
        file number 1
        --
        Contents of virtual
        file number 2
        --
        Contents of virtual
        file number 3
</pre>
<p>or the pattern &quot;/##### \w+ #####/&quot;:</p>

<pre>        ##### VF1 #####
        Contents of virtual
        file number 1
        ##### VF2 #####
        Contents of virtual
        file number 2
        ##### VF3 #####
        Contents of virtual
        file number 3
</pre>
<p>Note that the SOVFM is not considered to be part of the file contents.</p> <h3>Interface</h3>
<p>The module exports the following methods:</p>
<dl> 
<dt>&quot;vf_load $file, $SOVFM_pattern&quot;</dt> 
<dd>This subroutine is called to load an actual disk file containing one or more virtual files. The first argument specifies the name of the file to be loaded as a string. The second argument specifies a pattern (as either a string or &quot;qr&quot; regex) that matches each start-of-virtual-file marker within the file. For example, if the file &quot;/usr/local/details.dat&quot; contains:  <pre>        =info names
        
        Damian
        Nathan
        Mephistopheles  
        
        =info numbers
        
        555-1212
        555-6874
        555-3452
        
        =info comment
        
        Mad
        Bad
        Dangerous to know
    </pre> <p>then you could load it as three virtual files with:</p>  <pre>        @virtual_filenames =
                vf_load(&quot;/usr/local/details.dat&quot;, qr/^=info\s+\S+\s*?\n/);
    </pre> <p>Note that, because the actual file is decomposed into virtual files using a &quot;split&quot;, it is vital that the pattern does not contain any capturing parentheses.</p> <p>On success, &quot;vf_load&quot; returns a list of <i>virtual filenames</i> for the virtual files. Each virtual filename consists of the actual name of the file containing the virtual file, concatenated with the offset of the virtual file's SOVFM within the actual file. For example, the above call to &quot;vf_load&quot; would return three virtual filenames:</p>  <pre>        /usr/local/details.dat(00000000000000000000)
        /usr/local/details.dat(00000000000000000048)
        /usr/local/details.dat(00000000000000000097)
    </pre> <p>When any of these virtual filenames is subsequently used in an &quot;open&quot;, the corresponding virtual file is opened.</p> </dd> 
<dt>&quot;vf_save @actual_filenames&quot;</dt> 
 
<dt>&quot;vf_save&quot;</dt> 
<dd>This subroutine causes the virtual files belonging to the nominated actual file (or files) to be written back to disk. If &quot;vf_save&quot; is called without arguments, then <i>all</i> currently loaded virtual files are saved to their respective actual files at that point. <p>&quot;vf_save&quot; is automatically called in an &quot;END&quot; block at the termination of any program using the module.</p> </dd> 
<dt>&quot;vf_marker $virtual_filename&quot;</dt> 
<dd>This subroutine returns the SOVFM that preceded the nominated virtual file.</dd>
</dl>
<p>The module also modifies the &quot;open&quot;, &quot;close&quot;, &quot;print&quot;, &quot;printf&quot;, &quot;read&quot;, &quot;getline&quot;, &quot;getc&quot;, &quot;seek&quot;, &quot;tell&quot;, and &quot;truncate&quot; built-in functions so that they operate correctly on virtual files.</p>
<p>As a special case, it is also possible to use the raw SOVFM as a virtual file name:</p>

<pre>    use Inline::Files::Virtual;
    vf_load $filename, qr/__[A-Z]+__/;
    open FILE, &quot;__MARKER__&quot;;
    # and in the file that was vf_load-ed
    __MARKER__
    file contents here
</pre>
<p>However, this always opens the very first virtual file with that SOVFM, no matter how often it is called, or how many such markers appear in the file.</p> <h3>Handling &quot;implicit&quot; virtual start-of-virtual-file markers</h3>
<p>Sometimes an SOVFM is &quot;implicit&quot;. That is, rather thanb being a separate marker for the start of a virtual file, it is the first part of the actual data of the virtual file. For example, consider the following XML file:</p>

<pre>        &lt;DATA&gt;
                &lt;DESC&gt;This is data set 1&lt;/DESC&gt;
                &lt;DATUM/&gt;datum 1
                &lt;DATUM/&gt;datum 2
                &lt;DATUM/&gt;datum 3
        &lt;/DATA&gt;
        &lt;DATA&gt;
                &lt;DESC&gt;This is data set 2&lt;/DESC&gt;
                &lt;DATUM/&gt;datum 4
                &lt;DATUM/&gt;datum 5
                &lt;DATUM/&gt;datum 6
        &lt;/DATA&gt;
</pre>
<p>Each of the &quot;&lt;DATA&gt;...&lt;/DATA&gt;&quot; blocks could be treated as a separate virtual file by specifying:</p>

<pre>        @datasets = vf_load(&quot;data.xml&quot;, '&lt;DATA&gt;');
</pre>
<p>But this would cause the individual virtual files to contain invalid XML, such as:</p>

<pre>                &lt;DESC&gt;This is data set 1&lt;/DESC&gt;
                &lt;DATUM/&gt;datum 1
                &lt;DATUM/&gt;datum 2
                &lt;DATUM/&gt;datum 3
        &lt;/DATA&gt;
</pre>
<p>One can indicate that the nominated SOVFMs are also part of the virtual files' contents, by specifying the markers as a look-ahead pattern:</p>

<pre>        @datasets = vf_load(&quot;data.xml&quot;, '(?=&lt;DATA&gt;)');
</pre>
<p>This causes &quot;vf_load&quot; to identify the sequence &quot;&lt;DATA&gt;&quot; as a start-of-virtual-file marker but not consume it, thereby leaving it as the initial sequence of the virtual file's content.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Could not vf_load '%s'&quot;</dt> 
<dd>The module could not open the specified disk file and read it in as a set of virtual files.</dd> 
<dt>&quot;Unable to complete vf_save&quot;</dt> 
<dd>The module could not open the specified disk file and write it out as a set of virtual files. A preceding warning may indicate which virtual file caused the problem.</dd> 
<dt>&quot;Virtual file not open for input&quot;</dt> 
<dd>An attempt was made to &quot;getline&quot;, &quot;getc&quot;, or &quot;read&quot; a virtual file that was opened for output only. (Warning only)</dd> 
<dt>&quot;Virtual file not open for output&quot;</dt> 
<dd>An attempt was made to &quot;print&quot; or &quot;printf&quot; a virtual file that was opened for input only. (Warning only)</dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>EVIL GENIUS WHO MADE HIM DO IT</h2>
<p>Brian Ingerson (INGY@cpan.org)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001. Damian Conway. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>
