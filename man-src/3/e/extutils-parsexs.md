---
title: "ExtUtils::ParseXS(3)"
name: "extutils-parsexs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-parsexs/"
description: "ExtUtils::ParseXS – converts Perl XS code into C code"
---

<p>ExtUtils::ParseXS – converts Perl XS code into C code</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::ParseXS;
  my $pxs = ExtUtils::ParseXS-&gt;new;
  $pxs-&gt;process_file( filename =&gt; 'foo.xs' );
  $pxs-&gt;process_file( filename =&gt; 'foo.xs',
                      output =&gt; 'bar.c',
                      'C++' =&gt; 1,
                      typemap =&gt; 'path/to/typemap',
                      hiertype =&gt; 1,
                      except =&gt; 1,
                      versioncheck =&gt; 1,
                      linenumbers =&gt; 1,
                      optimize =&gt; 1,
                      prototypes =&gt; 1,
                      die_on_error =&gt; 0,
                    );
  # Legacy non-OO interface using a singleton:
  use ExtUtils::ParseXS qw(process_file);
  process_file( filename =&gt; 'foo.xs' );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::ParseXS&quot; will compile XS code into C code by embedding the constructs necessary to let C functions manipulate Perl values and creates the glue necessary to let Perl access those functions. The compiler uses typemaps to determine how to map C function parameters and variables to Perl values.</p>
<p>The compiler will search for typemap files called <i>typemap</i>. It will use the following search path to find default typemaps, with the rightmost typemap taking precedence.</p>

<pre>    ../../../typemap:../../typemap:../typemap:typemap
</pre> <h2>EXPORT</h2>
<p>None by default. process_file() and/or report_error_count() may be exported upon request. Using the functional interface is discouraged.</p> <h2>METHODS</h2>
<dl> 
<dt>$pxs-&gt;<b>new()</b></dt> 
<dd>Returns a new, empty XS parser/compiler object.</dd> 
<dt>$pxs-&gt;<b>process_file()</b></dt> 
<dd>This method processes an XS file and sends output to a C file. The method may be called as a function (this is the legacy interface) and will then use a singleton as invocant. <p>Named parameters control how the processing is done. The following parameters are accepted:</p> </dd>
</dl> <dl> 
<dt>filename</dt> 
<dd>This is the full pathname of the XS file to open and process. <b>process_file()</b> will normally <b>chdir()</b> to the basename of the file. <p>The filename may be a reference to a string, in which case the lines of the string form the contents of the &quot;input&quot; file, using the standard &quot;open $fh, '&lt;', \$string&quot; mechanism.</p> </dd> 
<dt><b>C++</b></dt> 
<dd>Adds &quot;extern &quot;C&quot;&quot; to the C code. Default is false.</dd> 
<dt><b>hiertype</b></dt> 
<dd>Retains &quot;::&quot; in type names so that C++ hierarchical types can be mapped. Default is false.</dd> 
<dt><b>except</b></dt> 
<dd>Adds exception handling stubs to the C code. Default is false.</dd> 
<dt><b>typemap</b></dt> 
<dd>Indicates that a user-supplied typemap should take precedence over the default typemaps. A single typemap may be specified as a string, or multiple typemaps can be specified in an array reference, with the last typemap having the highest precedence.</dd> 
<dt><b>prototypes</b></dt> 
<dd>Generates prototype code for all xsubs. Default is false.</dd> 
<dt><b>versioncheck</b></dt> 
<dd>Makes sure at run time that the object file (derived from the &quot;.xs&quot; file) and the &quot;.pm&quot; files have the same version number. Default is true.</dd> 
<dt><b>linenumbers</b></dt> 
<dd>Adds &quot;#line&quot; directives to the C output so error messages will look like they came from the original XS file. Default is true.</dd> 
<dt><b>optimize</b></dt> 
<dd>Enables certain optimizations. The only optimization that is currently affected is the use of <i>target</i>s by the output C code (see perlguts). Not optimizing may significantly slow down the generated code, but this is the way <b>xsubpp</b> of 5.005 and earlier operated. Default is to optimize.</dd> 
<dt><b>inout</b></dt> 
<dd>Enable recognition of &quot;IN&quot;, &quot;OUT_LIST&quot; and &quot;INOUT_LIST&quot; declarations. Default is true.</dd> 
<dt><b>argtypes</b></dt> 
<dd>Enable recognition of ANSI-like descriptions of function signature. Default is true.</dd> 
<dt><b>s</b></dt> 
<dd><i>Maintainer note:</i> I have no clue what this does. Strips function prefixes?</dd> 
<dt><b>die_on_error</b></dt> 
<dd>Normally ExtUtils::ParseXS will terminate the program with an <a href="/docs/linux/man/1-exit/">exit</a>(1) after printing the details of the exception to STDERR via (warn). This can be awkward when it is used programmatically and not via xsubpp, so this option can be used to cause it to die instead by providing a true value. When not provided this defaults to the value of $ExtUtils::ParseXS::DIE_ON_ERROR which in turn defaults to false.</dd>
</dl> 
<dl> 
<dt>$pxs-&gt;<b>report_error_count()</b></dt> 
<dd>This method returns the number of [a certain kind of] errors encountered during processing of the XS file. <p>The method may be called as a function (this is the legacy interface) and will then use a singleton as invocant.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Based on xsubpp code, written by Larry Wall.</p>
<p>Maintained by:</p>
<ul> <li>Ken Williams, &lt;ken@mathforum.org&gt;</li> <li>David Golden, &lt;dagolden@cpan.org&gt;</li> <li>James Keenan, &lt;jkeenan@cpan.org&gt;</li> <li>Steffen Mueller, &lt;smueller@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2014 by Ken Williams, David Golden and other contributors. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Based on the &quot;ExtUtils::xsubpp&quot; code by Larry Wall and the Perl 5 Porters, which was released under the same license terms.</p> <h2>SEE ALSO</h2>
<p>perl, ExtUtils::xsubpp, ExtUtils::MakeMaker, perlxs, perlxstut.</p>
