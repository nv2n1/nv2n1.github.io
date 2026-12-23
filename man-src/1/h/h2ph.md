---

title: "h2ph(1)"
name: "h2ph"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h2ph/"
description: "h2ph – convert .h C header files to .ph Perl header files"
---

<p>h2ph – convert .h C header files to .ph Perl header files</p> <h2>SYNOPSIS</h2>
<pre><code>h2ph [-d destination directory] [-r | -a] [-l] [-h] [-e] [-D]
    [-Q] [headerfiles]</code></pre><h2>DESCRIPTION</h2>
<p><i>h2ph</i> converts any C header files specified to the corresponding Perl header file format. It is most easily run while in /usr/include:</p>

<pre>        cd /usr/include; h2ph * sys/*
</pre>
<p>or</p>

<pre>        cd /usr/include; h2ph * sys/* arpa/* netinet/*
</pre>
<p>or</p>

<pre>        cd /usr/include; h2ph -r -l .
</pre>
<p>The output files are placed in the hierarchy rooted at Perl's architecture dependent library directory. You can specify a different hierarchy with a <b>-d</b> switch.</p>
<p>If run with no arguments, filters standard input to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d destination_dir</dt> 
<dd>Put the resulting <b>.ph</b> files beneath <b>destination_dir</b>, instead of beneath the default Perl library location ($Config{'installsitearch'}).</dd> 
<dt>-r</dt> 
<dd>Run recursively; if any of <b>headerfiles</b> are directories, then run <i>h2ph</i> on all files in those directories (and their subdirectories, etc.). <b>-r</b> and <b>-a</b> are mutually exclusive.</dd> 
<dt>-a</dt> 
<dd>Run automagically; convert <b>headerfiles</b>, as well as any <b>.h</b> files which they include. This option will search for <b>.h</b> files in all directories which your C compiler ordinarily uses. <b>-a</b> and <b>-r</b> are mutually exclusive.</dd> 
<dt>-l</dt> 
<dd>Symbolic links will be replicated in the destination directory. If <b>-l</b> is not specified, then links are skipped over.</dd> 
<dt>-h</dt> 
<dd>Put 'hints' in the .ph files which will help in locating problems with <i>h2ph</i>. In those cases when you <b>require</b> a <b>.ph</b> file containing syntax errors, instead of the cryptic  <pre>        [ some error condition ] at (eval mmm) line nnn
    </pre> <p>you will see the slightly more helpful</p>  <pre>        [ some error condition ] at filename.ph line nnn
    </pre> <p>However, the <b>.ph</b> files almost double in size when built using <b>-h</b>.</p> </dd> 
<dt>-e</dt> 
<dd>If an error is encountered during conversion, output file will be removed and a warning emitted instead of terminating the conversion immediately.</dd> 
<dt>-D</dt> 
<dd>Include the code from the <b>.h</b> file as a comment in the <b>.ph</b> file. This is primarily used for debugging <i>h2ph</i>.</dd> 
<dt>-Q</dt> 
<dd>'Quiet' mode; don't print out the names of the files being converted.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>FILES</h2>
<pre> /usr/include/*.h
 /usr/include/sys/*.h
</pre>
<p>etc.</p> <h2>AUTHOR</h2>
<p>Larry Wall</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<p>The usual warnings if it can't read or write the files involved.</p> <h2>BUGS</h2>
<p>Doesn't construct the %sizeof array for you.</p>
<p>It doesn't handle all C constructs, but it does attempt to isolate definitions inside evals so that you can get at the definitions that it can translate.</p>
<p>It's only intended as a rough tool. You may need to dicker with the files produced.</p>
<p>You have to run this program by hand; it's not run as part of the Perl installation.</p>
<p>Doesn't handle complicated expressions built piecemeal, a la:</p>

<pre>    enum {
        FIRST_VALUE,
        SECOND_VALUE,
    #ifdef ABC
        THIRD_VALUE
    #endif
    };
</pre>
<p>Doesn't necessarily locate all of your C compiler's internally-defined symbols.</p>
