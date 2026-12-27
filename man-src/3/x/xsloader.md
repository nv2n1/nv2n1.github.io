---
title: "XSLoader(3)"
name: "xsloader"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsloader/"
description: "XSLoader – Dynamically load C libraries into Perl code"
---

<p>XSLoader – Dynamically load C libraries into Perl code</p> <h2>VERSION</h2>
<p>Version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>    package YourPackage;
    require XSLoader;
    XSLoader::load(__PACKAGE__, $VERSION);</code></pre><h2>DESCRIPTION</h2>
<p>This module defines a standard <i>simplified</i> interface to the dynamic linking mechanisms available on many platforms. Its primary purpose is to implement cheap automatic dynamic loading of Perl modules.</p>
<p>For a more complicated interface, see DynaLoader. Many (most) features of &quot;DynaLoader&quot; are not implemented in &quot;XSLoader&quot;, like for example the &quot;dl_load_flags&quot;, not honored by &quot;XSLoader&quot;.</p> <h3>Migration from &quot;DynaLoader&quot;</h3>
<p>A typical module using DynaLoader starts like this:</p>

<pre>    package YourPackage;
    require DynaLoader;
    our @ISA = qw( OnePackage OtherPackage DynaLoader );
    our $VERSION = '0.01';
    __PACKAGE__-&gt;bootstrap($VERSION);
</pre>
<p>Change this to</p>

<pre>    package YourPackage;
    use XSLoader;
    our @ISA = qw( OnePackage OtherPackage );
    our $VERSION = '0.01';
    XSLoader::load(__PACKAGE__, $VERSION);
</pre>
<p>In other words: replace &quot;require DynaLoader&quot; by &quot;use XSLoader&quot;, remove &quot;DynaLoader&quot; from @ISA, change &quot;bootstrap&quot; by &quot;XSLoader::load&quot;. Do not forget to quote the name of your package on the &quot;XSLoader::load&quot; line, and add comma (&quot;,&quot;) before the arguments ($VERSION above).</p>
<p>Of course, if @ISA contained only &quot;DynaLoader&quot;, there is no need to have the @ISA assignment at all; moreover, if instead of &quot;our&quot; one uses the more backward-compatible</p>

<pre>    use vars qw($VERSION @ISA);
</pre>
<p>one can remove this reference to @ISA together with the @ISA assignment.</p>
<p>If no $VERSION was specified on the &quot;bootstrap&quot; line, the last line becomes</p>

<pre>    XSLoader::load(__PACKAGE__);
</pre>
<p>in which case it can be further simplified to</p>

<pre>    XSLoader::load();
</pre>
<p>as &quot;load&quot; will use &quot;caller&quot; to determine the package.</p> <h3>Backward compatible boilerplate</h3>
<p>If you want to have your cake and eat it too, you need a more complicated boilerplate.</p>

<pre>    package YourPackage;
    our @ISA = qw( OnePackage OtherPackage );
    our $VERSION = '0.01';
    eval {
       require XSLoader;
        XSLoader::load(__PACKAGE__, $VERSION);
       1;
    } or do {
       require DynaLoader;
       push @ISA, 'DynaLoader';
       __PACKAGE__-&gt;bootstrap($VERSION);
    };
</pre>
<p>The parentheses about XSLoader::load() arguments are needed since we replaced &quot;use XSLoader&quot; by &quot;require&quot;, so the compiler does not know that a function XSLoader::load() is present.</p>
<p>This boilerplate uses the low-overhead &quot;XSLoader&quot; if present; if used with an antique Perl which has no &quot;XSLoader&quot;, it falls back to using &quot;DynaLoader&quot;.</p> <h2>Order of initialization: early <b>load()</b></h2>
<p><i>Skip this section if the XSUB functions are supposed to be called from other</i> <i>modules only; read it only if you call your XSUBs from the code in your module,</i> <i>or have a </i><i>&quot;BOOT:&quot;</i><i> section in your XS file (see &quot;The BOOT: Keyword&quot; in perlxs).</i> <i>What is described here is equally applicable to the DynaLoader</i> <i>interface.</i></p>
<p>A sufficiently complicated module using XS would have both Perl code (defined in <i>YourPackage.pm</i>) and XS code (defined in <i>YourPackage.xs</i>). If this Perl code makes calls into this XS code, and/or this XS code makes calls to the Perl code, one should be careful with the order of initialization.</p>
<p>The call to XSLoader::load() (or bootstrap()) calls the module's bootstrap code. For modules build by <i>xsubpp</i> (nearly all modules) this has three side effects:</p>
<ul> <li>A sanity check is done to ensure that the versions of the <i>.pm</i> and the (compiled) <i>.xs</i> parts are compatible. If $VERSION was specified, this is used for the check. If not specified, it defaults to &quot;$XS_VERSION // $VERSION&quot; (in the module's namespace)</li> <li>the XSUBs are made accessible from Perl</li> <li>if a &quot;BOOT:&quot; section was present in the <i>.xs</i> file, the code there is called.</li>
</ul>
<p>Consequently, if the code in the <i>.pm</i> file makes calls to these XSUBs, it is convenient to have XSUBs installed before the Perl code is defined; for example, this makes prototypes for XSUBs visible to this Perl code. Alternatively, if the &quot;BOOT:&quot; section makes calls to Perl functions (or uses Perl variables) defined in the <i>.pm</i> file, they must be defined prior to the call to XSLoader::load() (or bootstrap()).</p>
<p>The first situation being much more frequent, it makes sense to rewrite the boilerplate as</p>

<pre>    package YourPackage;
    use XSLoader;
    our ($VERSION, @ISA);
    BEGIN {
       @ISA = qw( OnePackage OtherPackage );
       $VERSION = '0.01';
       # Put Perl code used in the BOOT: section here
       XSLoader::load(__PACKAGE__, $VERSION);
    }
    # Put Perl code making calls into XSUBs here
</pre> <h3>The most hairy case</h3>
<p>If the interdependence of your &quot;BOOT:&quot; section and Perl code is more complicated than this (e.g., the &quot;BOOT:&quot; section makes calls to Perl functions which make calls to XSUBs with prototypes), get rid of the &quot;BOOT:&quot; section altogether. Replace it with a function onBOOT(), and call it like this:</p>

<pre>    package YourPackage;
    use XSLoader;
    our ($VERSION, @ISA);
    BEGIN {
       @ISA = qw( OnePackage OtherPackage );
       $VERSION = '0.01';
       XSLoader::load(__PACKAGE__, $VERSION);
    }
    # Put Perl code used in onBOOT() function here; calls to XSUBs are
    # prototype-checked.
    onBOOT;
    # Put Perl initialization code assuming that XS is initialized here
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't find '%s' symbol in %s&quot;</dt> 
<dd><b>(F)</b> The bootstrap symbol could not be found in the extension module.</dd> 
<dt>&quot;Can't load '%s' for module %s: %s&quot;</dt> 
<dd><b>(F)</b> The loading or initialisation of the extension module failed. The detailed error follows.</dd> 
<dt>&quot;Undefined symbols present after loading %s: %s&quot;</dt> 
<dd><b>(W)</b> As the message says, some symbols stay undefined although the extension module was correctly loaded and initialised. The list of undefined symbols follows.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>To reduce the overhead as much as possible, only one possible location is checked to find the extension DLL (this location is where &quot;make install&quot; would put the DLL). If not found, the search for the DLL is transparently delegated to &quot;DynaLoader&quot;, which looks for the DLL along the @INC list.</p>
<p>In particular, this is applicable to the structure of @INC used for testing not-yet-installed extensions. This means that running uninstalled extensions may have much more overhead than running the same extensions after &quot;make install&quot;.</p> <h2>KNOWN BUGS</h2>
<p>The new simpler way to call XSLoader::load() with no arguments at all does not work on Perl 5.8.4 and 5.8.5.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests via the <b><a href="/docs/linux/man/1-perlbug/">perlbug</a></b>(1) utility.</p> <h2>SEE ALSO</h2>
<p>DynaLoader</p> <h2>AUTHORS</h2>
<p>Ilya Zakharevich originally extracted &quot;XSLoader&quot; from &quot;DynaLoader&quot;.</p>
<p>CPAN version is currently maintained by Sébastien Aperghis-Tramoni &lt;sebastien@aperghis.net&gt;.</p>
<p>Previous maintainer was Michael G Schwern &lt;schwern@pobox.com&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 1990-2011 by Larry Wall and others.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
