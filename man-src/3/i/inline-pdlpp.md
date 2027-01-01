---
title: "Inline::Pdlpp(3)"
name: "inline-pdlpp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-pdlpp/"
description: "Inline::Pdlpp – Write PDL Subroutines inline with PDL::PP"
---

<p>Inline::Pdlpp – Write PDL Subroutines inline with PDL::PP</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict; use warnings;
  use PDL;
  use Inline Pdlpp =&gt; 'DATA';
  # make data with: echo -n 'ATCGZATCG' &gt;input.data
  # use it with aa_to_int.pl input.data
  my $file; ($file = shift, -f $file) || die "Usage: $0 filename";
  my $size = -s $file;
  my $pdl = zeroes(byte, $size);
  ${$pdl-&gt;get_dataref} = do { open my $fh, $file or die "$file: $!"; local $/; &lt;$fh&gt; };
  $pdl-&gt;upd_data;
  $pdl-&gt;inplace-&gt;aa_to_int;
  print $pdl, "\n";
  __DATA__
  __Pdlpp__
  pp_def('aa_to_int',
   Pars =&gt; 'i();[o] o()',
   GenericTypes =&gt; ['B'],
   Inplace =&gt; 1,
   Code =&gt; &lt;&lt;'EOF',
  switch($i()) {
   case 'A': $o() = 0; break;
   case 'T': $o() = 1; break;
   case 'C': $o() = 2; break;
   case 'G': $o() = 3; break;
   default: $o() = 255; break;
  }
  EOF
   Doc =&gt; "=for ref\n\nConvert amino acid names to integers.\n",
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Inline::Pdlpp&quot; is a module that allows you to write PDL subroutines in the PDL::PP style. The big benefit compared to plain &quot;PDL::PP&quot; is that you can write these definitions inline in any old perl script (without the normal hassle of creating Makefiles, building, etc). Since version 0.30 the Inline module supports multiple programming languages and each language has its own support module. This document describes how to use Inline with PDL::PP (or rather, it will once these docs are complete &quot;;)&quot;.</p>
<p>For more information on Inline in general, see Inline.</p>
<p>Some example scripts demonstrating &quot;Inline::Pdlpp&quot; usage can be found in the <i>Example/InlinePdlpp</i> directory.</p>
<p>&quot;Inline::Pdlpp&quot; is a subclass of Inline::C. Most Kudos goes to Brian I.</p> <h2>USAGE</h2>
<p>You never actually use &quot;Inline::Pdlpp&quot; directly. It is just a support module for using &quot;Inline.pm&quot; with &quot;PDL::PP&quot;. So the usage is always:</p>

<pre>    use Inline Pdlpp =&gt; ...;
</pre>
<p>or</p>

<pre>    bind Inline Pdlpp =&gt; ...;
</pre> <h2>EXAMPLES</h2>
<p>Pending availability of full docs a few quick examples that illustrate typical usage.</p> <h3>A simple example</h3>
<pre>   # example script inlpp.pl
   use PDL; # must be called before (!) 'use Inline Pdlpp' calls
   use Inline Pdlpp; # the actual code is in the __Pdlpp__ block below
   $x = sequence 10;
   print $x-&gt;inc,&quot;\n&quot;;
   print $x-&gt;inc-&gt;dummy(1,10)-&gt;tcumul,&quot;\n&quot;;
   __DATA__
   __Pdlpp__
   pp_def('inc',
          Pars =&gt; 'i();[o] o()',
          Code =&gt; '$o() = $i() + 1;',
         );
   pp_def('tcumul',
          Pars =&gt; 'in(n);[o] mul()',
          Code =&gt; '$mul() = 1;
                   loop(n) %{
                     $mul() *= $in();
                   %}',
   );
   # end example script
</pre>
<p>If you call this script it should generate output similar to this:</p>

<pre>   prompt&gt; perl inlpp.pl
   Inline running PDL::PP version 2.2...
   [1 2 3 4 5 6 7 8 9 10]
   [3628800 3628800 3628800 3628800 3628800 3628800 3628800 3628800 3628800 3628800]
</pre>
<p>Usage of &quot;Inline::Pdlpp&quot; in general is similar to &quot;Inline::C&quot;. In the absence of full docs for &quot;Inline::Pdlpp&quot; you might want to compare Inline::C.</p> <h3>Use of PMCode</h3>
<p>If you need to pre/post-process data around your new PDL operation, a quirk of this module is that it makes a dynamic library that can be loaded in, but does not load in the PDL-generated Perl code. You can work around that as follows:</p>

<pre>  use Inline Pdlpp =&gt; &lt;&lt;'EOF';
  pp_def('collatz_pdl',
  Pars =&gt; 'beg(); end(); [o]number();  [o]highest()',
  GenericTypes =&gt; ['Q'],
  PMCode =&gt; '', # trigger the _int but keep the Perl code in main body
  Code =&gt; '
    /*...*/
  '
  );
  EOF
  sub PDL::collatz_pdl {
    PDL::_collatz_pdl_int(@_, my $n = PDL-&gt;null, my $h = PDL-&gt;null);
    # Perl scalars because is across forked processes in MCE
    map $_-&gt;sclr, $n, $h;
  }
</pre>
<p>See &lt;https://www.perlmonks.org/?node_id=11115392&gt; for context.</p> <h3>Code that uses external libraries, etc</h3>
<p>The script below is somewhat more complicated in that it uses code from an external library (here from Numerical Recipes). All the relevant information regarding include files, libraries and boot code is specified in a config call to &quot;Inline&quot;. For more experienced Perl hackers it might be helpful to know that the format is similar to that used with ExtUtils::MakeMaker. The keywords are largely equivalent to those used with &quot;Inline::C&quot;. Please see below for further details on the usage of &quot;INC&quot;, &quot;LIBS&quot;, &quot;AUTO_INCLUDE&quot; and &quot;BOOT&quot;.</p>

<pre>   use PDL; # this must be called before (!) 'use Inline Pdlpp' calls
   use Inline Pdlpp =&gt; Config =&gt;
     INC =&gt; &quot;-I$ENV{HOME}/include&quot;,
     LIBS =&gt; &quot;-L$ENV{HOME}/lib -lnr -lm&quot;,
     # code to be included in the generated XS
     AUTO_INCLUDE =&gt; &lt;&lt;'EOINC',
   #include &lt;math.h&gt;
   #include &quot;nr.h&quot;    /* for poidev */
   #include &quot;nrutil.h&quot;  /* for err_handler */
   static void nr_barf(char *err_txt)
   {
     fprintf(stderr,&quot;Now calling croak...\n&quot;);
     croak(&quot;NR runtime error: %s&quot;,err_txt);
   }
   EOINC
   # install our error handler when loading the Inline::Pdlpp code
   BOOT =&gt; 'set_nr_err_handler(nr_barf);';
   use Inline Pdlpp; # the actual code is in the __Pdlpp__ block below
   $x = zeroes(10) + 30;;
   print $x-&gt;poidev(5),&quot;\n&quot;;
   __DATA__
   __Pdlpp__
   pp_def('poidev',
           Pars =&gt; 'xm(); [o] pd()',
           GenericTypes =&gt; [L,F,D],
           OtherPars =&gt; 'long idum',
           Code =&gt; '$pd() = poidev((float) $xm(), &amp;$COMP(idum));',
   );
</pre> <h2>MAKING AN INSTALLABLE MODULE</h2>
<p>It is possible, using Inline::Module, to create an installable <i>.pm</i> file with inline PDL code. PDLA::IO::HDF is a working example. Here's how. You make a Perl module as usual, with a package declaration in the normal way. Then (assume your package is &quot;PDLA::IO::HDF::SD&quot;):</p>

<pre>  package PDLA::IO::HDF::SD;
  # ...
  use FindBin;
  use Alien::HDF4::Install::Files;
  use PDLA::IO::HDF::SD::Inline Pdlapp =&gt; 'DATA',
    package =&gt; __PACKAGE__, # if you have any pp_addxs - else don't bother
    %{ Alien::HDF4::Install::Files-&gt;Inline('C') }, # EUD returns empty if !&quot;C&quot;
    typemaps =&gt; &quot;$FindBin::Bin/lib/PDLA/IO/HDF/typemap.hdf&quot;,
    ;
  # ...
  1;
  __DATA__
  __Pdlapp__
  pp_addhdr(&lt;&lt;'EOH');
  /* ... */
  EOH
  use FindBin;
  use lib &quot;$FindBin::Bin/../../../../../../..&quot;;
  require 'buildfunc.noinst';
  # etc
</pre>
<p>Note that for any files that you need to access for build purposes (they won't be touched during post-install runtime), FindBin is useful, albeit slightly complicated.</p>
<p>In the main <i>.pm</i> body, FindBin will find the build directory, as illustrated above. However, in the &quot;inline&quot; parts, &quot;FindBin&quot; will be within the Inline::Module build directory. At the time of writing, this is under <i>.inline</i> within the build directory, in a subdirectory named after the package. The example shown above has seven <i>..</i>: two for <i>.inline/build</i>, and five more for <i>PDLA/IO/HDF/SD/Inline</i>.</p>
<p>The rest of the requirements are given in the Inline::Module documentation.</p>
<p>This technique avoids having to use PDL::Core::Dev, create a <i>Makefile.PL</i>, have one directory per <i>.pd</i>, etc. It will even build / install faster, since unlike a build of an ExtUtils::MakeMaker distribution with multiple directories, it can be built in parallel. This is because the EUMM build changes into each directory, and waits for each one to complete. This technique can run concurrently without problems.</p> <h2>PDLPP CONFIGURATION OPTIONS</h2>
<p>For information on how to specify Inline configuration options, see Inline. This section describes each of the configuration options available for Pdlpp. Most of the options correspond either to MakeMaker or XS options of the same name. See ExtUtils::MakeMaker and perlxs.</p> <h3>AUTO_INCLUDE</h3>
<p>Specifies extra statements to automatically included. They will be added onto the defaults. A newline char will be automatically added. Does essentially the same as a call to &quot;pp_addhdr&quot;. For short bits of code &quot;AUTO_INCLUDE&quot; is probably syntactically nicer.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; AUTO_INCLUDE =&gt; '#include &quot;yourheader.h&quot;';
</pre> <h3>BLESS</h3>
<p>Same as &quot;pp_bless&quot; command. Specifies the package (i.e. class) to which your new <i>pp_def</i>ed methods will be added. Defaults to &quot;PDL&quot; if omitted.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; BLESS =&gt; 'PDL::MyPackage';
</pre>
<p>cf &quot;PACKAGE&quot;, equivalent for &quot;pp_addxs&quot; in PDL::PP.</p> <h3>BOOT</h3>
<p>Specifies C code to be executed in the XS BOOT section. Corresponds to the XS parameter. Does the same as the &quot;pp_add_boot&quot; command. Often used to execute code only once at load time of the module, e.g. a library initialization call.</p> <h3>CC</h3>
<p>Specify which compiler to use.</p> <h3>CCFLAGS</h3>
<p>Specify extra compiler flags.</p> <h3>INC</h3>
<p>Specifies an include path to use. Corresponds to the MakeMaker parameter.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; INC =&gt; '-I/inc/path';
</pre> <h3>LD</h3>
<p>Specify which linker to use.</p> <h3>LDDLFLAGS</h3>
<p>Specify which linker flags to use.</p>
<p>NOTE: These flags will completely override the existing flags, instead of just adding to them. So if you need to use those too, you must respecify them here.</p> <h3>LIBS</h3>
<p>Specifies external libraries that should be linked into your code. Corresponds to the MakeMaker parameter.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; LIBS =&gt; '-lyourlib';
</pre>
<p>or</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; LIBS =&gt; '-L/your/path -lyourlib';
</pre> <h3>MAKE</h3>
<p>Specify the name of the 'make' utility to use.</p> <h3>MYEXTLIB</h3>
<p>Specifies a user compiled object that should be linked in. Corresponds to the MakeMaker parameter.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; MYEXTLIB =&gt; '/your/path/yourmodule.so';
</pre> <h3>OPTIMIZE</h3>
<p>This controls the MakeMaker OPTIMIZE setting. By setting this value to '-g', you can turn on debugging support for your Inline extensions. This will allow you to be able to set breakpoints in your C code using a debugger like gdb.</p> <h3>PACKAGE</h3>
<p>Controls into which package the created XSUBs from &quot;pp_addxs&quot; in PDL::PP go. E.g.:</p>

<pre>    use Inline Pdlpp =&gt; 'DATA', =&gt; PACKAGE =&gt; 'Other::Place';
</pre>
<p>will put the created routines into &quot;Other::Place&quot;, not the calling package (which is the default). Note this differs from &quot;BLESS&quot;, which is where &quot;pp_def&quot; in PDL::PPs go.</p> <h3>TYPEMAPS</h3>
<p>Specifies extra typemap files to use. Corresponds to the MakeMaker parameter.</p>

<pre>    use Inline Pdlpp =&gt; Config =&gt; TYPEMAPS =&gt; '/your/path/typemap';
</pre> <h3>NOISY</h3>
<p>Show the output of any compilations going on behind the scenes. Turns on &quot;BUILD_NOISY&quot; in Inline::C.</p> <h2>BUGS</h2> <h3>&quot;do&quot;ing inline scripts</h3>
<p>Beware that there is a problem when you use the __DATA__ keyword style of Inline definition and want to &quot;do&quot; your script containing inlined code. For example</p>

<pre>   # myscript.pl contains inlined code
   # in the __DATA__ section
   perl -e 'do &quot;myscript.pl&quot;;'
 One or more DATA sections were not processed by Inline.
</pre>
<p>According to Brian Ingerson (of Inline fame) the workaround is to include an &quot;Inline-&gt;init&quot; call in your script, e.g.</p>

<pre>  use PDL;
  use Inline Pdlpp;
  Inline-&gt;init;
  # perl code
  __DATA__
  __Pdlpp__
  # pp code
</pre> <h3>&quot;PDL::NiceSlice&quot; and &quot;Inline::Pdlpp&quot;</h3>
<p>There is currently an undesired interaction between PDL::NiceSlice and &quot;Inline::Pdlpp&quot;. Since PP code generally contains expressions of the type $var() (to access ndarrays, etc) PDL::NiceSlice recognizes those incorrectly as slice expressions and does its substitutions. For the moment (until hopefully the parser can deal with that) it is best to explicitly switch PDL::NiceSlice off before the section of inlined Pdlpp code. For example:</p>

<pre>  use PDL::NiceSlice;
  use Inline::Pdlpp;
  $x = sequence 10;
  $x(0:3)++;
  $x-&gt;inc;
  no PDL::NiceSlice;
  __DATA__
  __C__
  ppdef (...); # your full pp definition here
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Brian Ingerson for creating the Inline infrastructure.</p> <h2>AUTHOR</h2>
<p>Christian Soeller &lt;soellermail@excite.com&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>PDL</dt> 
 
<dt>PDL::PP</dt> 
 
<dt>Inline</dt> 
 
<dt>Inline::C</dt> 
 
<dt>Inline::Module</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001. Christian Soeller. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as PDL itself.</p>
<p>See http://pdl.perl.org</p>
