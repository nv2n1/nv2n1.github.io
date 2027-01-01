---
title: "Devel::CheckLib(3)"
name: "devel-checklib"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-checklib/"
description: "Devel::CheckLib – check that a library is available"
---

<p>Devel::CheckLib – check that a library is available</p> <h2>DESCRIPTION</h2>
<p>Devel::CheckLib is a perl module that checks whether a particular C library and its headers are available.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::CheckLib;
    check_lib_or_exit( lib =&gt; 'jpeg', header =&gt; 'jpeglib.h' );
    check_lib_or_exit( lib =&gt; [ 'iconv', 'jpeg' ] );
  
    # or prompt for path to library and then do this:
    check_lib_or_exit( lib =&gt; 'jpeg', libpath =&gt; $additional_path );</code></pre><h2>USING IT IN Makefile.PL or Build.PL</h2>
<p>If you want to use this from Makefile.PL or Build.PL, do not simply copy the module into your distribution as this may cause problems when PAUSE and search.cpan.org index the distro. Instead, use the use-devel-checklib script.</p> <h2>HOW IT WORKS</h2>
<p>You pass named parameters to a function, describing to it how to build and link to the libraries.</p>
<p>It works by trying to compile some code - which defaults to this:</p>

<pre>    int main(int argc, char *argv[]) { return 0; }
</pre>
<p>and linking it to the specified libraries. If something pops out the end which looks executable, it gets executed, and if <b>main()</b> returns 0 we know that it worked. That tiny program is built once for each library that you specify, and (without linking) once for each header file.</p>
<p>If you want to check for the presence of particular functions in a library, or even that those functions return particular results, then you can pass your own function body for <b>main()</b> thus:</p>

<pre>    check_lib_or_exit(
        function =&gt; 'foo();if(libversion() &gt; 5) return 0; else return 1;'
        incpath  =&gt; ...
        libpath  =&gt; ...
        lib      =&gt; ...
        header   =&gt; ...
    );
</pre>
<p>In that case, it will fail to build if either <b>foo()</b> or <b>libversion()</b> don't exist, and <b>main()</b> will return the wrong value if <b>libversion()</b>'s return value isn't what you want.</p> <h2>FUNCTIONS</h2>
<p>All of these take the same named parameters and are exported by default. To avoid exporting them, &quot;use Devel::CheckLib ()&quot;.</p> <h3>assert_lib</h3>
<p>This takes several named parameters, all of which are optional, and dies with an error message if any of the libraries listed can not be found. <b>Note</b>: dying in a Makefile.PL or Build.PL may provoke a 'FAIL' report from CPAN Testers' automated smoke testers. Use &quot;check_lib_or_exit&quot; instead.</p>
<p>The named parameters are:</p>
<dl> 
<dt>lib</dt> 
<dd>Must be either a string with the name of a single library or a reference to an array of strings of library names. Depending on the compiler found, library names will be fed to the compiler either as &quot;-l&quot; arguments or as &quot;.lib&quot; file names. (E.g. &quot;-ljpeg&quot; or &quot;jpeg.lib&quot;)</dd> 
<dt>libpath</dt> 
<dd>a string or an array of strings representing additional paths to search for libraries.</dd> 
<dt>LIBS</dt> 
<dd>a &quot;ExtUtils::MakeMaker&quot;-style space-separated list of libraries (each preceded by '-l') and directories (preceded by '-L'). <p>This can also be supplied on the command-line.</p> </dd> 
<dt>debug</dt> 
<dd>If true - emit information during processing that can be used for debugging.</dd>
</dl>
<p>And libraries are no use without header files, so ...</p>
<dl> 
<dt>header</dt> 
<dd>Must be either a string with the name of a single header file or a reference to an array of strings of header file names.</dd> 
<dt>incpath</dt> 
<dd>a string or an array of strings representing additional paths to search for headers.</dd> 
<dt>INC</dt> 
<dd>a &quot;ExtUtils::MakeMaker&quot;-style space-separated list of incpaths, each preceded by '-I'. <p>This can also be supplied on the command-line.</p> </dd> 
<dt>ccflags</dt> 
<dd>Extra flags to pass to the compiler.</dd> 
<dt>ldflags</dt> 
<dd>Extra flags to pass to the linker.</dd> 
<dt>analyze_binary</dt> 
<dd>a callback function that will be invoked in order to perform custom analysis of the generated binary. The callback arguments are the library name and the path to the binary just compiled. <p>It is possible to use this callback, for instance, to inspect the binary for further dependencies.</p> </dd> 
<dt>not_execute</dt> 
<dd>Do not try to execute generated binary. Only check that compilation has not failed.</dd>
</dl> <h3>check_lib_or_exit</h3>
<p>This behaves exactly the same as &quot;assert_lib()&quot; except that instead of dieing, it warns (with exactly the same error message) and exits. This is intended for use in Makefile.PL / Build.PL when you might want to prompt the user for various paths and things before checking that what they've told you is sane.</p>
<p>If any library or header is missing, it exits with an exit value of 0 to avoid causing a CPAN Testers 'FAIL' report. CPAN Testers should ignore this result -- which is what you want if an external library dependency is not available.</p> <h3>check_lib</h3>
<p>This behaves exactly the same as &quot;assert_lib()&quot; except that it is silent, returning false instead of dieing, or true otherwise.</p> <h2>PLATFORMS SUPPORTED</h2>
<p>You must have a C compiler installed. We check for $Config{cc}, both literally as it is in Config.pm and also in the $PATH.</p>
<p>It has been tested with varying degrees of rigorousness on:</p>
<dl> 
<dt>gcc (on Linux, *BSD, Mac OS X, Solaris, Cygwin)</dt> 
 
<dt>Sun's compiler tools on Solaris</dt> 
 
<dt>IBM's tools on AIX</dt> 
 
<dt>SGI's tools on Irix 6.5</dt> 
 
<dt>Microsoft's tools on Windows</dt> 
 
<dt>MinGW on Windows (with Strawberry Perl)</dt> 
 
<dt>Borland's tools on Windows</dt> 
 
<dt>QNX</dt> 

</dl> <h2>WARNINGS, BUGS and FEEDBACK</h2>
<p>This is a very early release intended primarily for feedback from people who have discussed it. The interface may change and it has not been adequately tested.</p>
<p>Feedback is most welcome, including constructive criticism. Bug reports should be made using &lt;http://rt.cpan.org/&gt; or by email.</p>
<p>When submitting a bug report, please include the output from running:</p>

<pre>    perl -V
    perl -MDevel::CheckLib -e0
</pre> <h2>SEE ALSO</h2>
<p>Devel::CheckOS</p>
<p>Probe::Perl</p> <h2>AUTHORS</h2>
<p>David Cantrell &lt;david@cantrell.org.uk&gt;</p>
<p>David Golden &lt;dagolden@cpan.org&gt;</p>
<p>Yasuhiro Matsumoto &lt;mattn@cpan.org&gt;</p>
<p>Thanks to the cpan-testers-discuss mailing list for prompting us to write it in the first place;</p>
<p>to Chris Williams for help with Borland support;</p>
<p>to Tony Cook for help with Microsoft compiler command-line options</p> <h2>COPYRIGHT and LICENCE</h2>
<p>Copyright 2007 David Cantrell. Portions copyright 2007 David Golden.</p>
<p>This module is free-as-in-speech software, and may be used, distributed, and modified under the same conditions as perl itself.</p> <h2>CONSPIRACY</h2>
<p>This module is also free-as-in-mason software.</p>
