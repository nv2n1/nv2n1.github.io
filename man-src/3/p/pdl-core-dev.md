---
title: "PDL::Core::Dev(3)"
name: "pdl-core-dev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-core-dev/"
description: "PDL::Core::Dev – PDL development module"
---

<p>PDL::Core::Dev – PDL development module</p> <h2>SYNOPSIS</h2>
<pre><code>   use PDL::Core::Dev;</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates most of the stuff useful for PDL development and is often used from within Makefile.PL's.</p> <h2>BUILD MODES</h2> <h3>Old Skool</h3>
<p>The original scheme, which still works, was one PDL module per ExtUtils::MakeMaker (EUMM) &quot;module&quot;, i.e. directory. There has been work with Module::Build, but as that is now deprecated, it will not be further discussed. That module would generate a &quot;.xs&quot; and &quot;.pm&quot; file in its directory, according to its <i>Makefile.PL</i>, such as linking extra objects, or other libraries.</p>
<p>To have several distinct PDL modules in a CPAN distribution, you made several directories, each with a <i>Makefile.PL</i>. Parallel building was not normally possible between modules, though see PDL's top-level <i>Makefile.PL</i> as of about 2015, which gained a &quot;coretest&quot; target that did build in parallel despite subdirectories and &quot;recursive make&quot;. Any change to any C code caused a rebuild of the whole &quot;.xs&quot; file (for Slices this was upwards of 40,000 lines), and being one compilation unit, it could not be parallelised.</p> <h3>Multi-C files</h3>
<p>As of 2.058, a new &quot;multi-C&quot; mode was added for all internal PDL modules, and external ones that opted in (by adding a 5th, true, element to the array-ref describing the package). This creates one C file per operation, so parallel building is possible. This makes for quicker builds, both for those installing the package, and those developing it.</p>
<p>It can also avoid unnecessary rebuilds if only one operation got changed - it only recompiles that C file. This is possible due to some trickiness by PDL::PP, which detects if each C file that it <i>would</i> output is the same as the one already on disk, first removing any &quot;#line&quot; directives so that line renumbering will not force a rebuild, and not writing anything unless a real change happened.</p>
<p>It is opt-in because if the module adds C functions with &quot;pp_addhdr&quot; without scoping them appropriately, they get incorporated in each generated C file, which causes linking problems. Moving those to separate C files solves that.</p>
<p>But parallel building (without the &quot;cleverness&quot; of the &quot;coretest&quot; work) is only possible within each module.</p> <h3>Deep mode</h3>
<p>EUMM pure-Perl distributions in the modern era have a <i>lib</i> directory, whose structure matches the hierarchy of modules. Until 2.096, PDL used this in its <i>Basic</i> subdirectory, so there was e.g. <i>lib/PDL/Core.pm</i> under that. As of EUMM 7.12 (shipped with Perl 5.26), it's also possible to put &quot;.xs&quot; files next to their respective &quot;.pm&quot; files, by giving a true value for &quot;XSMULTI&quot;.</p>
<p>As of 2.096, another new mode was added, which automatically engages &quot;multi-C&quot; mode. This allows you to place your &quot;.pd&quot; file under a <i>lib</i> directory, whose location tells the build system its package name, which means the previous schemes' need to communicate that in each <i>Makefile.PL</i> is no more. Now, the configuration is communicated by each &quot;.pd&quot; file by setting values in a hash, e.g.:</p>

<pre>  { no warnings 'once'; # pass info back to Makefile.PL
  $PDL::Core::Dev::EXTRAS{$::PDLMOD}{OBJECT} .= join '', map &quot; $::PDLBASE/$_\$(OBJ_EXT)&quot;, qw(fftn);
  $PDL::Core::Dev::EXTRAS{$::PDLMOD}{DEFINE} .= qq{ -DFFT_FLOAT -DFFT_DOUBLE -DFFT_LDOUBLE};
  $PDL::Core::Dev::EXTRAS{$::PDLMOD}{INC} .= qq{ &quot;-I$::PDLBASE&quot;};
  }
</pre>
<p>This works because PDL needs to make an entry in the Makefile for each operation defined, which it does by loading the &quot;.pd&quot; file, and making its version of &quot;pp_def&quot; just record the operation name. As a side effect, the setting of the &quot;EXTRAS&quot; value can be seen by the build process.</p>
<p>To have the only <i>Makefile.PL</i> work in this new scheme, converting it from the previous one(s), you need to add this key to the &quot;WriteMakefile&quot; call:</p>

<pre>  VERSION_FROM =&gt; 'lib/PDL/GSL/CDF.pd',
</pre>
<p>Note that the ones supplied by &quot;pdlpp_stdargs&quot; are added for you. You <i>do</i> need to provide overrides for &quot;postamble&quot; as before, and also &quot;init_PM&quot;:</p>

<pre>  {
  my @pd_srcs;
  package MY; # so that &quot;SUPER&quot; works right
  sub init_PM {
    my ($self) = @_;
    $self-&gt;SUPER::init_PM;
    @pd_srcs = ::pdlpp_eumm_update_deep($self);
  }
  sub postamble { ::pdlpp_postamble(@pd_srcs) }
  }
</pre>
<p><b>As of 2.106</b> please note that if you have a pure-Perl top-level driving module, like PDL::Graphics::TriD or PDL::LinearAlgebra, that top-level module's &quot;FUNCTIONS&quot; will be added to the &quot;pdldoc&quot; documentation, by the above incantation, without further addition by you. If it has a &quot;pdldoc_add&quot; call, that will be silently and correctly handled.</p>
<p>If you have a <b>pure Perl</b> distribution, you will need:</p>

<pre>  sub postamble { ::pdldoc_add() }
</pre> <h2>FUNCTIONS</h2> <h3>isbigendian</h3>
<p>Is the machine big or little endian?</p>

<pre>  print &quot;Your machins is big endian.\n&quot; if isbigendian();
</pre>
<p>returns 1 if the machine is big endian, 0 if little endian, or dies if neither. It uses the &quot;byteorder&quot; element of perl's %Config array.</p>

<pre>   my $retval = isbigendian();
</pre> <h3>trylink</h3>
<p>a perl configure clone</p>

<pre>  if (trylink 'libGL', '', 'char glBegin(); glBegin();', '-lGL') {
    $libs = '-lGLU -lGL';
    $have_GL = 1;
  } else {
    $have_GL = 0;
  }
  $maybe =
    trylink 'libwhatever', '', $body, $libs, $cflags,
        {MakeMaker=&gt;1, Hide=&gt;0, Clean=&gt;1};
</pre>
<p>Try to link some C-code making up the body of a function with a given set of library specifiers</p>
<p>return 1 if successful, 0 otherwise</p>

<pre>   trylink $infomsg, $include, $progbody, $libs [,$cflags,{OPTIONS}];
</pre>
<p>Takes 4 + 2 optional arguments.</p>
<ul> <li>an informational message to print (can be empty)</li> <li>any commands to be included at the top of the generated C program (typically something like &quot;#include &quot;mylib.h&quot;&quot;)</li> <li>the body of the program (in function main)</li> <li>library flags to use for linking. Preprocessing by MakeMaker should be performed as needed (see options and example).</li> <li>compilation flags. For example, something like &quot;-I/usr/local/lib&quot;. Optional argument. Empty if omitted.</li> <li>OPTIONS</li>
</ul> <dl> 
<dt>MakeMaker</dt> 
<dd>Preprocess library strings in the way MakeMaker does things. This is advisable to ensure that your code will actually work after the link specs have been processed by MakeMaker.</dd> 
<dt>Hide</dt> 
<dd>Controls if linking output etc is hidden from the user or not. On by default but overridable with environment variable &quot;HIDE_TRYLINK&quot; if set.</dd> 
<dt>Clean</dt> 
<dd>Remove temporary files. Enabled by default. You might want to switch it off during debugging.</dd>
</dl>  <h3>generate_core_flags</h3>
<p>prints on &quot;STDOUT&quot; XS text with core flags, for <i>Core.xs</i>.</p> <h3>got_complex_version</h3>
<pre>  PDL::Core::Dev::got_complex_version($func_name, $num_params)
</pre>
<p>For a given function appearing in C99's &quot;complex.h&quot;, will return a boolean of whether the system being compiled on has the complex version of that. E.g. for &quot;sin&quot;, will test whether &quot;csinl&quot; exists (before 2.069, would only check for &quot;csin&quot;, causing build failures on non-C99 compliant &quot;libc&quot; which mandates long-double versions).</p>
