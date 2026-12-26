---

title: "perlutil(1)"
name: "perlutil"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlutil/"
description: "perlutil – utilities packaged with the Perl distribution"
---

<p>perlutil – utilities packaged with the Perl distribution</p> <h2>DESCRIPTION</h2>
<p>Along with the Perl interpreter itself, the Perl distribution installs a range of utilities on your system. There are also several utilities which are used by the Perl distribution itself as part of the install process. This document exists to list all of these utilities, explain what they are for and provide pointers to each module's documentation, if appropriate.</p> <h2>LIST OF UTILITIES</h2> <h3>Documentation</h3>
<dl> 
<dt>perldoc</dt> 
<dd>The main interface to Perl's documentation is <i>perldoc</i>, although if you're reading this, it's more than likely that you've already found it. <i>perldoc</i> will extract and format the documentation from any file in the current directory, any Perl module installed on the system, or any of the standard documentation pages, such as this one. Use &quot;perldoc &lt;name&gt;&quot; to get information on any of the utilities described in this document.</dd> 
<dt>pod2man</dt> 
 
<dt>pod2text</dt> 
<dd>If it's run from a terminal, <i>perldoc</i> will usually call <i>pod2man</i> to translate POD (Plain Old Documentation - see perlpod for an explanation) into a manpage, and then run <i>man</i> to display it; if <i>man</i> isn't available, <i>pod2text</i> will be used instead and the output piped through your favourite pager.</dd> 
<dt>pod2html</dt> 
<dd>As well as these two, there is another converter: <i>pod2html</i> will produce HTML pages from POD.</dd> 
<dt>pod2usage</dt> 
<dd>If you just want to know how to use the utilities described here, <i>pod2usage</i> will just extract the &quot;USAGE&quot; section; some of the utilities will automatically call <i>pod2usage</i> on themselves when you call them with &quot;-help&quot;.</dd> 
<dt>podchecker</dt> 
<dd>If you're writing your own documentation in POD, the <i>podchecker</i> utility will look for errors in your markup.</dd> 
<dt>splain</dt> 
<dd><i>splain</i> is an interface to perldiag - paste in your error message to it, and it'll explain it for you.</dd> 
<dt><i>roffitall</i></dt> 
<dd>The <i>roffitall</i> utility is not installed on your system but lives in the <i>pod/</i> directory of your Perl source kit; it converts all the documentation from the distribution to <i>*roff</i> format, and produces a typeset PostScript or text file of the whole lot.</dd>
</dl> <h3>Converters</h3>
<dl> 
<dt>pl2pm</dt> 
<dd>To help you convert legacy programs to more modern Perl, the <i>pl2pm</i> utility will help you convert old-style Perl 4 libraries to new-style Perl5 modules.</dd>
</dl> <h3>Administration</h3>
<dl> 
<dt>libnetcfg</dt> 
<dd>To display and change the libnet configuration run the libnetcfg command.</dd> 
<dt>perlivp</dt> 
<dd>The <i>perlivp</i> program is set up at Perl source code build time to test the Perl version it was built under. It can be used after running &quot;make install&quot; (or your platform's equivalent procedure) to verify that perl and its libraries have been installed correctly.</dd>
</dl> <h3>Development</h3>
<p>There are a set of utilities which help you in developing Perl programs, and in particular, extending Perl with C.</p>
<dl> 
<dt>perlbug</dt> 
<dd><i>perlbug</i> used to be the recommended way to report bugs in the perl interpreter itself or any of the standard library modules back to the developers; bug reports and patches should now be submitted to &lt;https://github.com/Perl/perl5/issues&gt;.</dd> 
<dt>perlthanks</dt> 
<dd>This program provides an easy way to send a thank-you message back to the authors and maintainers of perl. It's just <i>perlbug</i> installed under another name.</dd> 
<dt>h2ph</dt> 
<dd>Back before Perl had the XS system for connecting with C libraries, programmers used to get library constants by reading through the C header files. You may still see &quot;require 'syscall.ph'&quot; or similar around - the <i>.ph</i> file should be created by running <i>h2ph</i> on the corresponding <i>.h</i> file. See the h2ph documentation for more on how to convert a whole bunch of header files at once.</dd> 
<dt>h2xs</dt> 
<dd><i>h2xs</i> converts C header files into XS modules, and will try and write as much glue between C libraries and Perl modules as it can. It's also very useful for creating skeletons of pure Perl modules.</dd> 
<dt>enc2xs</dt> 
<dd><i>enc2xs</i> builds a Perl extension for use by Encode from either Unicode Character Mapping files (.ucm) or Tcl Encoding Files (.enc). Besides being used internally during the build process of the Encode module, you can use <i>enc2xs</i> to add your own encoding to perl. No knowledge of XS is necessary.</dd> 
<dt>xsubpp</dt> 
<dd><i>xsubpp</i> is a compiler to convert Perl XS code into C code. It is typically run by the makefiles created by ExtUtils::MakeMaker. <p><i>xsubpp</i> will compile XS code into C code by embedding the constructs necessary to let C functions manipulate Perl values and creates the glue necessary to let Perl access those functions.</p> </dd> 
<dt>prove</dt> 
<dd><i>prove</i> is a command-line interface to the test-running functionality of Test::Harness. It's an alternative to &quot;make test&quot;.</dd> 
<dt>corelist</dt> 
<dd>A command-line front-end to Module::CoreList, to query what modules were shipped with given versions of perl.</dd>
</dl> <h3>General tools</h3>
<p>A few general-purpose tools are shipped with perl, mostly because they came along modules included in the perl distribution.</p>
<dl> 
<dt>encguess</dt> 
<dd><i>encguess</i> will attempt to guess the character encoding of files.</dd> 
<dt>json_pp</dt> 
<dd><i>json_pp</i> is a pure Perl JSON converter and formatter.</dd> 
<dt>piconv</dt> 
<dd><i>piconv</i> is a Perl version of <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), a character encoding converter widely available for various Unixen today. This script was primarily a technology demonstrator for Perl v5.8.0, but you can use piconv in the place of iconv for virtually any case.</dd> 
<dt>ptar</dt> 
<dd><i>ptar</i> is a tar-like program, written in pure Perl.</dd> 
<dt>ptardiff</dt> 
<dd><i>ptardiff</i> is a small utility that produces a diff between an extracted archive and an unextracted one. (Note that this utility requires the Text::Diff module to function properly; this module isn't distributed with perl, but is available from the CPAN.)</dd> 
<dt>ptargrep</dt> 
<dd><i>ptargrep</i> is a utility to apply pattern matching to the contents of files in a tar archive.</dd> 
<dt>shasum</dt> 
<dd>This utility, that comes with the Digest::SHA module, is used to print or verify SHA checksums.</dd> 
<dt>streamzip</dt> 
<dd><i>streamzip</i> compresses data streamed to STDIN into a streamed zip container.</dd> 
<dt>zipdetails</dt> 
<dd><i>zipdetails</i> displays information about the internal record structure of the zip file. It is not concerned with displaying any details of the compressed data stored in the zip file.</dd>
</dl> <h3>Installation</h3>
<p>These utilities help manage extra Perl modules that don't come with the perl distribution.</p>
<dl> 
<dt>cpan</dt> 
<dd><i>cpan</i> is a command-line interface to CPAN.pm. It allows you to install modules or distributions from CPAN, or just get information about them, and a lot more. It is similar to the command line mode of the CPAN module,  <pre>    perl -MCPAN -e shell
    </pre> </dd> 
<dt>instmodsh</dt> 
<dd>A little interface to ExtUtils::Installed to examine installed modules, validate your packlists and even create a tarball from an installed module.</dd>
</dl> <h2>SEE ALSO</h2>
<p>perldoc, pod2man, pod2text, pod2html, pod2usage, podchecker, splain, pl2pm, perlbug, h2ph, h2xs, enc2xs, xsubpp, cpan, encguess, instmodsh, json_pp, piconv, prove, corelist, ptar, ptardiff, shasum, streamzip, zipdetails</p>
