---
title: "ExtUtils::Command(3)"
name: "extutils-command"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-command/"
description: "ExtUtils::Command – utilities to replace common UNIX commands in Makefiles etc."
---

<p>ExtUtils::Command – utilities to replace common UNIX commands in Makefiles etc.</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MExtUtils::Command -e cat files... &gt; destination
  perl -MExtUtils::Command -e mv source... destination
  perl -MExtUtils::Command -e cp source... destination
  perl -MExtUtils::Command -e touch files...
  perl -MExtUtils::Command -e rm_f files...
  perl -MExtUtils::Command -e rm_rf directories...
  perl -MExtUtils::Command -e mkpath directories...
  perl -MExtUtils::Command -e eqtime source destination
  perl -MExtUtils::Command -e test_f file
  perl -MExtUtils::Command -e test_d directory
  perl -MExtUtils::Command -e chmod mode files...
  ...</code></pre><h2>DESCRIPTION</h2>
<p>The module is used to replace common UNIX commands. In all cases the functions work from @ARGV rather than taking arguments. This makes them easier to deal with in Makefiles. Call them like this:</p>

<pre>  perl -MExtUtils::Command -e some_command some files to work on
</pre>
<p>and <i>NOT</i> like this:</p>

<pre>  perl -MExtUtils::Command -e 'some_command qw(some files to work on)'
</pre>
<p>For that use Shell::Command.</p>
<p>Filenames with * and ? will be glob expanded.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>cat</dt> 
<dd> <pre>    cat file ...
    </pre> <p>Concatenates all files mentioned on command line to STDOUT.</p> </dd> 
<dt>eqtime</dt> 
<dd> <pre>    eqtime source destination
    </pre> <p>Sets modified time of destination to that of source.</p> </dd> 
<dt>rm_rf</dt> 
<dd> <pre>    rm_rf files or directories ...
    </pre> <p>Removes files and directories - recursively (even if readonly)</p> </dd> 
<dt>rm_f</dt> 
<dd> <pre>    rm_f file ...
    </pre> <p>Removes files (even if readonly)</p> </dd> 
<dt>touch</dt> 
<dd> <pre>    touch file ...
    </pre> <p>Makes files exist, with current timestamp</p> </dd> 
<dt>mv</dt> 
<dd> <pre>    mv source_file destination_file
    mv source_file source_file destination_dir
    </pre> <p>Moves source to destination. Multiple sources are allowed if destination is an existing directory.</p> <p>Returns true if all moves succeeded, false otherwise.</p> </dd> 
<dt>cp</dt> 
<dd> <pre>    cp source_file destination_file
    cp source_file source_file destination_dir
    </pre> <p>Copies sources to the destination. Multiple sources are allowed if destination is an existing directory.</p> <p>Returns true if all copies succeeded, false otherwise.</p> </dd> 
<dt>chmod</dt> 
<dd> <pre>    chmod mode files ...
    </pre> <p>Sets UNIX like permissions 'mode' on all the files. e.g. 0666</p> </dd> 
<dt>mkpath</dt> 
<dd> <pre>    mkpath directory ...
    </pre> <p>Creates directories, including any parent directories.</p> </dd> 
<dt>test_f</dt> 
<dd> <pre>    test_f file
    </pre> <p>Tests if a file exists. <i>Exits</i> with 0 if it does, 1 if it does not (ie. shell's idea of true and false).</p> </dd> 
<dt>test_d</dt> 
<dd> <pre>    test_d directory
    </pre> <p>Tests if a directory exists. <i>Exits</i> with 0 if it does, 1 if it does not (ie. shell's idea of true and false).</p> </dd> 
<dt>dos2unix</dt> 
<dd> <pre>    dos2unix files or dirs ...
    </pre> <p>Converts DOS and OS/2 linefeeds to Unix style recursively.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Shell::Command which is these same functions but take arguments normally.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &quot;ni-s@cpan.org&quot;</p>
<p>Maintained by Michael G Schwern &quot;schwern@pobox.com&quot; within the ExtUtils-MakeMaker package and, as a separate CPAN package, by Randy Kobes &quot;r.kobes@uwinnipeg.ca&quot;.</p>
