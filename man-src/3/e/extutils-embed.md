---
title: "ExtUtils::Embed(3)"
name: "extutils-embed"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-embed/"
description: "ExtUtils::Embed – Utilities for embedding Perl in C/C++ applications"
---

<p>ExtUtils::Embed – Utilities for embedding Perl in C/C++ applications</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MExtUtils::Embed -e xsinit 
 perl -MExtUtils::Embed -e ccopts 
 perl -MExtUtils::Embed -e ldopts</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ExtUtils::Embed&quot; provides utility functions for embedding a Perl interpreter and extensions in your C/C++ applications. Typically, an application <i>Makefile</i> will invoke &quot;ExtUtils::Embed&quot; functions while building your application.</p>
<p>Note that on Debian systems the <b>libperl-dev</b> package is required for compiling applications which embed an interpreter.</p> <h2>@EXPORT</h2>
<p>&quot;ExtUtils::Embed&quot; exports the following functions:</p>
<p><b>xsinit()</b>, <b>ldopts()</b>, <b>ccopts()</b>, <b>perl_inc()</b>, <b>ccflags()</b>, <b>ccdlflags()</b>, <b>xsi_header()</b>, <b>xsi_protos()</b>, <b>xsi_body()</b></p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>xsinit()</b></dt> 
<dd>Generate C/C++ code for the XS initializer function. <p>When invoked as `perl -MExtUtils::Embed -e xsinit --` the following options are recognized:</p> <p><b>-o</b> &lt;output filename&gt; (Defaults to <b>perlxsi.c</b>)</p> <p><b>-o STDOUT</b> will print to STDOUT.</p> <p><b>-std</b> (Write code for extensions that are linked with the current Perl.)</p> <p>Any additional arguments are expected to be names of modules to generate code for.</p> <p>When invoked with parameters the following are accepted and optional:</p> <p>&quot;xsinit($filename,$std,[@modules])&quot;</p> <p>Where,</p> <p><b>$filename</b><b></b> is equivalent to the <b>-o</b> option.</p> <p><b>$std</b><b></b> is boolean, equivalent to the <b>-std</b> option.</p> <p><b>[@modules]</b> is an array ref, same as additional arguments mentioned above.</p> </dd> 
<dt>Examples</dt> 
<dd> <pre> perl -MExtUtils::Embed -e xsinit -- -o xsinit.c Socket
    </pre> <p>This will generate code with an &quot;xs_init&quot; function that glues the perl &quot;Socket::bootstrap&quot; function to the C &quot;boot_Socket&quot; function and writes it to a file named <i>xsinit.c</i>.</p> <p>Note that DynaLoader is a special case where it must call &quot;boot_DynaLoader&quot; directly.</p>  <pre> perl -MExtUtils::Embed -e xsinit
    </pre> <p>This will generate code for linking with &quot;DynaLoader&quot; and each static extension found in $Config{static_ext}. The code is written to the default file name <i>perlxsi.c</i>.</p>  <pre> perl -MExtUtils::Embed -e xsinit -- -o xsinit.c \
                            -std DBI DBD::Oracle
    </pre> <p>Here, code is written for all the currently linked extensions along with code for &quot;DBI&quot; and &quot;DBD::Oracle&quot;.</p> <p>If you have a working &quot;DynaLoader&quot; then there is rarely any need to statically link in any other extensions.</p> </dd> 
<dt><b>ldopts()</b></dt> 
<dd>Output arguments for linking the Perl library and extensions to your application. <p>When invoked as `perl -MExtUtils::Embed -e ldopts --` the following options are recognized:</p> <p><b>-std</b></p> <p>Output arguments for linking the Perl library and any extensions linked with the current Perl.</p> <p><b>-I</b> &lt;path1:path2&gt;</p> <p>Search path for ModuleName.a archives. Default path is @INC. Library archives are expected to be found as <i>/some/path/auto/ModuleName/ModuleName.a</i> For example, when looking for <i>Socket.a</i> relative to a search path, we should find <i>auto/Socket/Socket.a</i></p> <p>When looking for &quot;DBD::Oracle&quot; relative to a search path, we should find <i>auto/DBD/Oracle/Oracle.a</i></p> <p>Keep in mind that you can always supply <i>/my/own/path/ModuleName.a</i> as an additional linker argument.</p> <p><b>--</b> &lt;list of linker args&gt;</p> <p>Additional linker arguments to be considered.</p> <p>Any additional arguments found before the <b>--</b> token are expected to be names of modules to generate code for.</p> <p>When invoked with parameters the following are accepted and optional:</p> <p>&quot;ldopts($std,[@modules],[@link_args],$path)&quot;</p> <p>Where:</p> <p><b>$std</b><b></b> is boolean, equivalent to the <b>-std</b> option.</p> <p><b>[@modules]</b> is equivalent to additional arguments found before the <b>--</b> token.</p> <p><b>[@link_args]</b> is equivalent to arguments found after the <b>--</b> token.</p> <p><b>$path</b><b></b> is equivalent to the <b>-I</b> option.</p> <p>In addition, when ldopts is called with parameters, it will return the argument string rather than print it to STDOUT.</p> </dd> 
<dt>Examples</dt> 
<dd> <pre> perl -MExtUtils::Embed -e ldopts
    </pre> <p>This will print arguments for linking with &quot;libperl&quot; and extensions found in $Config{static_ext}. This includes libraries found in $Config{libs} and the first ModuleName.a library for each extension that is found by searching @INC or the path specified by the <b>-I</b> option. In addition, when ModuleName.a is found, additional linker arguments are picked up from the <i>extralibs.ld</i> file in the same directory.</p>  <pre> perl -MExtUtils::Embed -e ldopts -- -std Socket
    </pre> <p>This will do the same as the above example, along with printing additional arguments for linking with the &quot;Socket&quot; extension.</p>  <pre> perl -MExtUtils::Embed -e ldopts -- -std Msql -- \
                        -L/usr/msql/lib -lmsql
    </pre> <p>Any arguments after the second '--' token are additional linker arguments that will be examined for potential conflict. If there is no conflict, the additional arguments will be part of the output.</p> </dd> 
<dt><b>perl_inc()</b></dt> 
<dd>For including perl header files this function simply prints:  <pre> -I$Config{archlibexp}/CORE
    </pre> <p>So, rather than having to say:</p>  <pre> perl -MConfig -e 'print &quot;-I$Config{archlibexp}/CORE&quot;'
    </pre> <p>Just say:</p>  <pre> perl -MExtUtils::Embed -e perl_inc
    </pre> </dd> 
<dt><b>ccflags()</b>, <b>ccdlflags()</b></dt> 
<dd>These functions simply print $Config{ccflags} and $Config{ccdlflags}</dd> 
<dt><b>ccopts()</b></dt> 
<dd>This function combines perl_inc(), ccflags() and ccdlflags() into one.</dd> 
<dt><b>xsi_header()</b></dt> 
<dd>This function simply returns a string defining the same &quot;EXTERN_C&quot; macro as <i>perlmain.c</i> along with #including <i>perl.h</i> and <i>EXTERN.h</i>.</dd> 
<dt>xsi_protos(@modules)</dt> 
<dd>This function returns a string of &quot;boot_$ModuleName&quot; prototypes for each @modules.</dd> 
<dt>xsi_body(@modules)</dt> 
<dd>This function returns a string of calls to newXS() that glue the module <i>bootstrap</i> function to <i>boot_ModuleName</i> for each @modules. <p>xsinit() uses the xsi_* functions to generate most of its code.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>For examples on how to use &quot;ExtUtils::Embed&quot; for building C/C++ applications with embedded perl, see perlembed.</p> <h2>SEE ALSO</h2>
<p>perlembed</p> <h2>AUTHOR</h2>
<p>Doug MacEachern &lt;&quot;dougm@osf.org&quot;&gt;</p>
<p>Based on ideas from Tim Bunce &lt;&quot;Tim.Bunce@ig.co.uk&quot;&gt; and <i>minimod.pl</i> by Andreas Koenig &lt;&quot;k@anna.in-berlin.de&quot;&gt; and Tim Bunce.</p>
