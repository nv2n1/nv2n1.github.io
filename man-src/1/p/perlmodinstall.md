---

title: "perlmodinstall(1)"
name: "perlmodinstall"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlmodinstall/"
description: "perlmodinstall – Installing CPAN Modules"
---

<p>perlmodinstall – Installing CPAN Modules</p> <h2>DESCRIPTION</h2>
<p>You can think of a module as the fundamental unit of reusable Perl code; see perlmod for details. Whenever anyone creates a chunk of Perl code that they think will be useful to the world, they register as a Perl developer at &lt;https://www.cpan.org/modules/04pause.html&gt; so that they can then upload their code to the CPAN. The CPAN is the Comprehensive Perl Archive Network and can be accessed at &lt;https://www.cpan.org/&gt; , and searched at &lt;https://metacpan.org/&gt; .</p>
<p>This documentation is for people who want to download CPAN modules and install them on their own computer.</p> <h3>PREAMBLE</h3>
<p>First, are you sure that the module isn't already on your system? Try &quot;perl -MFoo -e 1&quot;. (Replace &quot;Foo&quot; with the name of the module; for instance, &quot;perl -MCGI::Carp -e 1&quot;.)</p>
<p>If you don't see an error message, you have the module. (If you do see an error message, it's still possible you have the module, but that it's not in your path, which you can display with perl -e &quot;print qq(@INC)&quot;.) For the remainder of this document, we'll assume that you really honestly truly lack an installed module, but have found it on the CPAN.</p>
<p>So now you have a file ending in .tar.gz (or, less often, .zip). You know there's a tasty module inside. There are four steps you must now take:</p>
<dl> 
<dt><b>DECOMPRESS</b> the file</dt> 
 
<dt><b>UNPACK</b> the file into a directory</dt> 
 
<dt><b>BUILD</b> the module (sometimes unnecessary)</dt> 
 
<dt><b>INSTALL</b> the module.</dt> 

</dl>
<p>Here's how to perform each step for each operating system. This is &lt;not&gt; a substitute for reading the README and INSTALL files that might have come with your module!</p>
<p>Also note that these instructions are tailored for installing the module into your system's repository of Perl modules, but you can install modules into any directory you wish. For instance, where I say &quot;perl Makefile.PL&quot;, you can substitute &quot;perl Makefile.PL PREFIX=/my/perl_directory&quot; to install the modules into <i>/my/perl_directory</i>. Then you can use the modules from your Perl programs with &quot;use lib &quot;/my/perl_directory/lib/site_perl&quot;;&quot; or sometimes just &quot;use &quot;/my/perl_directory&quot;;&quot;. If you're on a system that requires superuser/root access to install modules into the directories you see when you type &quot;perl -e &quot;print qq(@INC)&quot;&quot;, you'll want to install them into a local directory (such as your home directory) and use this approach.</p>
<ul> <li><b>If you're on a Unix or Unix-like system,</b> <p>You can use Andreas Koenig's CPAN module ( &lt;https://metacpan.org/release/CPAN&gt; ) to automate the following steps, from DECOMPRESS through INSTALL.</p> <p>A. DECOMPRESS</p> <p>Decompress the file with &quot;gzip -d yourmodule.tar.gz&quot;</p> <p>You can get gzip from &lt;ftp://prep.ai.mit.edu/pub/gnu/&gt;</p> <p>Or, you can combine this step with the next to save disk space:</p>  <pre>     gzip -dc yourmodule.tar.gz | tar -xof -
    </pre> <p>B. UNPACK</p> <p>Unpack the result with &quot;tar -xof yourmodule.tar&quot;</p> <p>C. BUILD</p> <p>Go into the newly-created directory and type:</p>  <pre>      perl Makefile.PL
      make test
    </pre> <p>or</p>  <pre>      perl Makefile.PL PREFIX=/my/perl_directory
    </pre> <p>to install it locally. (Remember that if you do this, you'll have to put &quot;use lib &quot;/my/perl_directory&quot;;&quot; near the top of the program that is to use this module.</p> <p>D. INSTALL</p> <p>While still in that directory, type:</p>  <pre>      make install
    </pre> <p>Make sure you have the appropriate permissions to install the module in your Perl 5 library directory. Often, you'll need to be root.</p> <p>That's all you need to do on Unix systems with dynamic linking. Most Unix systems have dynamic linking. If yours doesn't, or if for another reason you have a statically-linked perl, <b>and</b> the module requires compilation, you'll need to build a new Perl binary that includes the module. Again, you'll probably need to be root.</p> </li> <li><b>If you're running ActivePerl (Win95/98/2K/NT/XP, Linux, Solaris),</b> <p>First, type &quot;ppm&quot; from a shell and see whether ActiveState's PPM repository has your module. If so, you can install it with &quot;ppm&quot; and you won't have to bother with any of the other steps here. You might be able to use the CPAN instructions from the &quot;Unix or Linux&quot; section above as well; give it a try. Otherwise, you'll have to follow the steps below.</p>  <pre>   A. DECOMPRESS
    </pre> <p>You can use the open source 7-zip ( &lt;https://www.7-zip.org/&gt; ) or the shareware Winzip ( &lt;https://www.winzip.com&gt; ) to decompress and unpack modules.</p>  <pre>   B. UNPACK
    </pre> <p>If you used WinZip, this was already done for you.</p>  <pre>   C. BUILD
    </pre> <p>You'll need either &quot;nmake&quot; or &quot;gmake&quot;.</p> <p>Does the module require compilation (i.e. does it have files that end in .xs, .c, .h, .y, .cc, .cxx, or .C)? If it does, life is now officially tough for you, because you have to compile the module yourself (no easy feat on Windows). You'll need a compiler such as Visual C++. Alternatively, you can download a pre-built PPM package from ActiveState. &lt;http://aspn.activestate.com/ASPN/Downloads/ActivePerl/PPM/&gt;</p> <p>Go into the newly-created directory and type:</p>  <pre>      perl Makefile.PL
      nmake test
   D. INSTALL
    </pre> <p>While still in that directory, type:</p>  <pre>      nmake install
    </pre> </li> <li><b>If you're on OS/2,</b> <p>Get the EMX development suite and gzip/tar from Hobbes ( &lt;http://hobbes.nmsu.edu/h-browse.php?dir=/pub/os2/dev/emx/v0.9d&gt; ), and then follow the instructions for Unix.</p> </li> <li><b>If you're on VMS,</b> <p>When downloading from CPAN, save your file with a &quot;.tgz&quot; extension instead of &quot;.tar.gz&quot;. All other periods in the filename should be replaced with underscores. For example, &quot;Your-Module-1.33.tar.gz&quot; should be downloaded as &quot;Your-Module-1_33.tgz&quot;.</p> <p>A. DECOMPRESS</p> <p>Type</p>  <pre>    gzip -d Your-Module.tgz
    </pre> <p>or, for zipped modules, type</p>  <pre>    unzip Your-Module.zip
    </pre> <p>Executables for gzip, zip, and VMStar:</p>  <pre>    http://www.hp.com/go/openvms/freeware/
    </pre> <p>and their source code:</p>  <pre>    http://www.fsf.org/order/ftp.html
    </pre> <p>Note that GNU's gzip/gunzip is not the same as Info-ZIP's zip/unzip package. The former is a simple compression tool; the latter permits creation of multi-file archives.</p> <p>B. UNPACK</p> <p>If you're using VMStar:</p>  <pre>     VMStar xf Your-Module.tar
    </pre> <p>Or, if you're fond of VMS command syntax:</p>  <pre>     tar/extract/verbose Your_Module.tar
    </pre> <p>C. BUILD</p> <p>Make sure you have MMS (from Digital) or the freeware MMK ( available from MadGoat at &lt;http://www.madgoat.com&gt; ). Then type this to create the DESCRIP.MMS for the module:</p>  <pre>    perl Makefile.PL
    </pre> <p>Now you're ready to build:</p>  <pre>    mms test
    </pre> <p>Substitute &quot;mmk&quot; for &quot;mms&quot; above if you're using MMK.</p> <p>D. INSTALL</p> <p>Type</p>  <pre>    mms install
    </pre> <p>Substitute &quot;mmk&quot; for &quot;mms&quot; above if you're using MMK.</p> </li> <li><b>If you're on MVS</b>, <p>Introduce the <i>.tar.gz</i> file into an HFS as binary; don't translate from ASCII to EBCDIC.</p> <p>A. DECOMPRESS</p> <p>Decompress the file with &quot;gzip -d yourmodule.tar.gz&quot;</p> <p>You can get gzip from &lt;http://www.s390.ibm.com/products/oe/bpxqp1.html&gt;</p> <p>B. UNPACK</p> <p>Unpack the result with</p>  <pre>     pax -o to=IBM-1047,from=ISO8859-1 -r &lt; yourmodule.tar
    </pre> <p>The BUILD and INSTALL steps are identical to those for Unix. Some modules generate Makefiles that work better with GNU make, which is available from &lt;http://www.mks.com/s390/gnu/&gt;</p> </li>
</ul> <h2>PORTABILITY</h2>
<p>Note that not all modules will work with on all platforms. See perlport for more information on portability issues. Read the documentation to see if the module will work on your system. There are basically three categories of modules that will not work &quot;out of the box&quot; with all platforms (with some possibility of overlap):</p>
<ul> <li><b>Those that should, but don't.</b> These need to be fixed; consider contacting the author and possibly writing a patch.</li> <li><b>Those that need to be compiled, where the target platform</b> <b>doesn't have compilers readily available.</b> (These modules contain <i>.xs</i> or <i>.c</i> files, usually.) You might be able to find existing binaries on the CPAN or elsewhere, or you might want to try getting compilers and building it yourself, and then release the binary for other poor souls to use.</li> <li><b>Those that are targeted at a specific platform.</b> (Such as the Win32:: modules.) If the module is targeted specifically at a platform other than yours, you're out of luck, most likely.</li>
</ul>
<p>Check the CPAN Testers if a module should work with your platform but it doesn't behave as you'd expect, or you aren't sure whether or not a module will work under your platform. If the module you want isn't listed there, you can test it yourself and let CPAN Testers know, you can join CPAN Testers, or you can request it be tested.</p>

<pre>    https://cpantesters.org/
</pre> <h2>HEY</h2>
<p>If you have any suggested changes for this page, let me know. Please don't send me mail asking for help on how to install your modules. There are too many modules, and too few Orwants, for me to be able to answer or even acknowledge all your questions. Contact the module author instead, ask someone familiar with Perl on your operating system, or if all else fails, file a ticket at &lt;https://rt.cpan.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Jon Orwant</p>
<p>orwant@medita.mit.edu</p>
<p>with invaluable help from Chris Nandor, and valuable help from Brandon Allbery, Charles Bailey, Graham Barr, Dominic Dunlop, Jarkko Hietaniemi, Ben Holzman, Tom Horsley, Nick Ing-Simmons, Tuomas J. Lukka, Laszlo Molnar, Alan Olsen, Peter Prymmer, Gurusamy Sarathy, Christoph Spalinger, Dan Sugalski, Larry Virden, and Ilya Zakharevich.</p>
<p>First version July 22, 1998; last revised November 21, 2001.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998, 2002, 2003 Jon Orwant. All Rights Reserved.</p>
<p>This document may be distributed under the same terms as Perl itself.</p>
