---
title: "APR::PerlIO(3)"
name: "apr-perlio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-perlio/"
description: "APR::PerlIO – Perl IO layer for APR"
---

<p>APR::PerlIO -- Perl IO layer for APR</p> <h2>Synopsis</h2>
<pre><code>  # under mod_perl
  use APR::PerlIO ();
  
  sub handler {
      my $r = shift;
  
      die "This Perl build doesn't support PerlIO layers"
          unless APR::PerlIO::PERLIO_LAYERS_ARE_ENABLED;
  
      open my $fh, "&gt;:APR", $filename, $r-&gt;pool or die $!;
      # work with $fh as normal $fh
      close $fh;
  
      return Apache2::Const::OK;
  }
  # outside mod_perl
  % perl -MAPR -MAPR::PerlIO -MAPR::Pool -le \
  'open my $fh, "&gt;:APR", "/tmp/apr", APR::Pool-&gt;new or die "$!"; \
   print $fh "whoah!"; \
   close $fh;'</code></pre><h2>Description</h2>
<p>&quot;APR::PerlIO&quot; implements a Perl IO layer using APR's file manipulation API internally.</p>
<p>Why do you want to use this? Normally you shouldn't, probably it won't be faster than Perl's default layer. It's only useful when you need to manipulate a filehandle opened at the APR side, while using Perl.</p>
<p>Normally you won't call <b>open()</b> with APR layer attribute, but some mod_perl functions will return a filehandle which is internally hooked to APR. But you can use APR Perl IO directly if you want.</p> <h2>Prerequisites</h2>
<p>Not every Perl will have full &quot;APR::PerlIO&quot; functionality available.</p>
<p>Before using the Perl IO APR layer one has to check whether it's supported by the used APR/Perl build. Perl 5.8.x or higher with perlio enabled is required. You can check whether your Perl fits the bill by running:</p>

<pre>  % perl -V:useperlio
  useperlio='define';
</pre>
<p>It should say <i>define</i>.</p>
<p>If you need to do the checking in the code, there is a special constant provided by &quot;APR::PerlIO&quot;, which can be used as follows:</p>

<pre>  use APR::PerlIO ();
  die &quot;This Perl build doesn't support PerlIO layers&quot;
      unless APR::PerlIO::PERLIO_LAYERS_ARE_ENABLED;
</pre>
<p>Notice that loading &quot;APR::PerlIO&quot; won't fail when Perl IO layers aren't available since &quot;APR::PerlIO&quot; provides functionality for Perl builds not supporting Perl IO layers.</p> <h2>Constants</h2> <h3>&quot;APR::PerlIO::PERLIO_LAYERS_ARE_ENABLED&quot;</h3>
<p>See Prerequisites.</p> <h2>API</h2>
<p>Most of the API is as in normal perl IO with a few nuances listed in the following sections.</p>
<p>META: need to rework the exception mechanism here. Current success in using errno ($!) being set (e.g. on <b>open()</b>) is purely accidental and not guaranteed across all platforms and functions. So don't rely on $!. Will use &quot;APR::Error&quot; for that purpose.</p> <h3>&quot;open&quot;</h3>
<p>Open a file via APR Perl IO layer.</p>

<pre>  open my $fh, &quot;&gt;:APR&quot;, $filename, $r-&gt;pool or die $!;
</pre>
<dl> 
<dt>arg1: $fh ( GLOB filehandle )</dt> 
<dd>The filehandle.</dd> 
<dt>arg2: $mode ( string )</dt> 
<dd>The mode to open the file, constructed from two sections separated by the &quot;:&quot; character: the first section is the mode to open the file under (&gt;, &lt;, etc) and the second section must be a string <i>APR</i>. For more information refer to the <i>open</i> entry in the <i>perlfunc</i> manpage.</dd> 
<dt>arg3: $filename ( string )</dt> 
<dd>The path to the filename to open</dd> 
<dt>arg4: $p ( &quot;APR::Pool&quot; )</dt> 
<dd>The pool object to use to allocate APR::PerlIO layer.</dd> 
<dt>ret: ( integer )</dt> 
<dd>success or failure value (boolean).</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;seek&quot;</h3>
<p>Sets $fh's position, just like the seek() Perl call:</p>

<pre>  seek($fh, $offset, $whence);
</pre>
<p>If $offset is zero, seek() works normally.</p>
<p>However if $offset is non-zero and Perl has been compiled with with large files support (&quot;-Duselargefiles&quot;), whereas APR wasn't, this function will croak. This is because largefile size &quot;Off_t&quot; simply cannot fit into a non-largefile size &quot;apr_off_t&quot;.</p>
<p>To solve the problem, rebuild Perl with &quot;-Uuselargefiles&quot;. Currently there is no way to force APR to build with large files support.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h2>C API</h2>
<p>The C API provides functions to convert between Perl IO and APR Perl IO filehandles.</p>
<p>META: document these</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation. The <b><i>perliol</i></b><i>(1)</i>, <i></i><b><i>perlapio</i></b><i>(1)</i> and <i></i><b><i>perl</i></b><i>(1)</i> manpages.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
