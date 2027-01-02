---
title: "FFI::Platypus::Bundle(3)"
name: "ffi-platypus-bundle"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-bundle/"
description: "FFI::Platypus::Bundle – Bundle foreign code with your Perl module"
---

<p>FFI::Platypus::Bundle – Bundle foreign code with your Perl module</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>"ffi/foo.c":</p><pre><code> #include &lt;ffi_platypus_bundle.h&gt;
 #include &lt;string.h&gt;
 
 typedef struct {
   char *name;
   int value;
 } foo_t;
 
 foo_t*
 foo__new(const char *class_name, const char *name, int value) {
   (void)class_name;
   foo_t *self = malloc( sizeof( foo_t ) );
   self-&gt;name = strdup(name);
   self-&gt;value = value;
   return self;
 }
 
 const char *
 foo__name(foo_t *self) {
   return self-&gt;name;
 }
 
 int
 foo__value(foo_t *self) {
   return self-&gt;value;
 }
 
 void
 foo__DESTROY(foo_t *self) {
   free(self-&gt;name);
   free(self);
 }</code></pre><p>"lib/Foo.pm":</p><pre><code> package Foo;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 
 $ffi-&gt;type('object(Foo)' =&gt; 'foo_t');
 $ffi-&gt;mangler(sub {
   my $name = shift;
   $name =~ s/^/foo__/;
   $name;
 });
 
 $ffi-&gt;bundle;
 
 $ffi-&gt;attach( new =&gt;     [ 'string', 'string', 'int' ] =&gt; 'foo_t'  );
 $ffi-&gt;attach( name =&gt;    [ 'foo_t' ]                   =&gt; 'string' );
 $ffi-&gt;attach( value =&gt;   [ 'foo_t' ]                   =&gt; 'int'    );
 $ffi-&gt;attach( DESTROY =&gt; [ 'foo_t' ]                   =&gt; 'void'   );
 
 1;</code></pre><p>"t/foo.t"</p><pre><code> use Test2::V0;
 use Foo;
 
 my $foo = Foo-&gt;new("platypus", 10);
 isa_ok $foo, 'Foo';
 is $foo-&gt;name, "platypus";
 is $foo-&gt;value, 10;
 
 done_testing;</code></pre><p>"Makefile.PL":</p><pre><code> use ExtUtils::MakeMaker;
 use FFI::Build::MM;
 my $fbmm = FFI::Build::MM-&gt;new;
 WriteMakefile(
   $fbmm-&gt;mm_args(
     NAME     =&gt; 'Foo',
     DISTNAME =&gt; 'Foo',
     VERSION  =&gt; '1.00',
     # ...
   )
 );
 
 sub MY::postamble
 {
   $fbmm-&gt;mm_postamble;
 }</code></pre><p>or "dist.ini":</p><pre><code> name    = Foo
 version = 0.01
 ...
 
 [FFI::Build]
 version = 1.04</code></pre><h2>DESCRIPTION</h2>
<p>This document serves as a tutorial for using the new bundling interface provided by FFI::Platypus as of api version 1. It requires FFI::Platypus of at least 1.00.</p>
<p>Sometimes when writing FFI bindings you need to include a little C code (or your favorite compiled language) to finish things off. Alternatively, you might just want to write some C code (or your favorite compiled language) to include with your Perl module to make a tight loop faster. The bundling interface has you covered.</p> <h3>Basic example</h3>
<p>To illustrate we will go through the files in the synopsis and explain how and why they work. To start with we have some C code which emulates object oriented code using &quot;foo__&quot; as a prefix. We use a C struct that we call &quot;foo_t&quot; to store our object data. On the C level the struct acts as a class, when combined with its functions that act as methods. The constructor just allocates the memory it needs for the &quot;foo_t&quot; instance, fills in the appropriate fields and returns the pointer:</p>

<pre> foo_t*
 foo__new(const char *class_name, const char *name, int value)
 {
   (void) class_name;
   foo_t *self = malloc( sizeof( foo_t ) );
   self-&gt;name = strdup(name);
   self-&gt;value = value;
   return self;
 }
</pre>
<p>We include a class name as the first argument, because Perl will include that when calling the constructor, but we do not use it here. An exercise for the reader would be to add hierarchical inheritance.</p>
<p>There are also some methods which return member values. This class has only read only members, but you could have read/write or other methods depending on your needs.</p>

<pre> const char *
 foo__name(foo_t *self)
 {
   return self-&gt;name;
 }
</pre>
<p>We also include a destructor so that the memory owned by the object can be freed when it is no longer needed.</p>

<pre> void
 foo__DESTROY(foo_t *self)
 {
   free(self-&gt;name);
   free(self);
 }
</pre>
<p>This might start to look a little like a Perl module, and when we look at the Perl code that binds to this code, you will see why. First lets prepare the FFI::Platypus instance and specify the correct api version:</p>

<pre> my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
</pre>
<p>The bundle interface is only supported with api version 1, so if you try to use version 0 it will not work. Next we define an object type for &quot;foo_t&quot; which will associate it with the Perl class &quot;Foo&quot;.</p>

<pre> $ffi-&gt;type('object(Foo)' =&gt; 'foo_t');
</pre>
<p>As object type is a blessed reference to an opaque (default) or integer type which can be used as a Perl object. Platypus does the translating of Perl object to and from the foo_t pointers that the C code understands. For more details on Platypus types see FFI::Platypus::Type.</p>
<p>Next we set the mangler on the Platypus instance so that we can refer to function names without the &quot;foo__&quot; prefix. You could just not use the prefix in your C code and skip this step, or you could refer to the function names in their full in your Perl code, however, this saves extra typing and allows you to bundle more than one class with your Perl code without having to worry about name conflicts.</p>

<pre> $ffi-&gt;mangler(sub {
   my $name = shift;
   $name =~ s/^/foo__/;
   $name;
 });
</pre>
<p>Finally we let Platypus know that we will be bundling code.</p>

<pre> $ffi-&gt;bundle;
</pre>
<p>By default, this searches for the appropriate place for your dynamic libraries using the current package. In some cases you may need to override this, for example if your dist is named &quot;Foo-Bar&quot; but your specific class is named &quot;Foo::Bar::Baz&quot;, you'd want something like this:</p>

<pre> package Foo::Bar::Baz;
 use FFI::Platypus 2.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;bundle('Foo::Bar');
 ...
</pre>
<p>Now, finally we can attach the methods for our class:</p>

<pre> $ffi-&gt;attach( new =&gt;     [ 'string', 'int' ] =&gt; 'foo_t'  );
 $ffi-&gt;attach( name =&gt;    [ 'foo_t' ]         =&gt; 'string' );
 $ffi-&gt;attach( value =&gt;   [ 'foo_t' ]         =&gt; 'int'    );
 $ffi-&gt;attach( DESTROY =&gt; [ 'foo_t' ]         =&gt; 'void'   );
</pre>
<p>Note that we do not have to include the &quot;foo__&quot; prefix because of the way we set up the mangler. If we hadn't done that then we could instead attach with the full names:</p>

<pre> $ffi-&gt;attach( [ 'foo__new'  =&gt; 'new' ]  =&gt; [ 'string', 'int' ] =&gt; 'foo_t'  );
 $ffi-&gt;attach( [ 'foo__name' =&gt; 'name' ] =&gt; [ 'foo_t' ]         =&gt; 'string' );
 ...
</pre>
<p>You're done! You can now use this class. Lets write a test to make sure it works,</p>

<pre> use Test2::V0;
 use Foo;
 
 my $foo = Foo-&gt;new(&quot;platypus&quot;, 10);
 isa_ok $foo, 'Foo';
 is $foo-&gt;name, &quot;platypus&quot;;
 is $foo-&gt;value, 10;
 
 done_testing;
</pre>
<p>and use &quot;prove&quot; to check that it works:</p>

<pre> % prove -lvm
 t/foo.t ..
 ok 1 - An object of class 'Foo' isa 'Foo'
 ok 2
 ok 3
 1..3
 ok
 All tests successful.
 Files=1, Tests=3,  0 wallclock secs ( 0.02 usr  0.00 sys +  0.14 cusr  0.03 csys =  0.19 CPU)
 Result: PASS
</pre>
<p>Platypus automatically compiles and links the dynamic library for you:</p>

<pre> % ls ffi/_build
 foo.c.o  libFoo.so
</pre>
<p>The C code will be rebuilt next time if the source code is newer than the object or dynamic libraries files. If the source files are not changed, then it won't be rebuilt to save time. If you are using the code without MakeMaker, or another build system you are responsible for cleaning up these files. This is intended as a convenience to allow you to test your code without having to invoke MakeMaker, or &quot;dzil&quot; or whatever build system you are using.</p>
<p>When you distribute your module though, you will want the dynamic library built just once at build-time and installed correctly so that it can be found at run-time. You don't need to make any changes to your C or Perl code, but you do need to tell MakeMaker to build and install the appropriate files using FFI::Build::MM:</p>

<pre> use ExtUtils::MakeMaker;
 use FFI::Build::MM;
 my $fbmm = FFI::Build::MM-&gt;new;
 WriteMakefile(
   $fbmm-&gt;mm_args(
     NAME     =&gt; 'Foo',
     DISTNAME =&gt; 'Foo',
     VERSION  =&gt; '1.00',
     # ...
   )
 );
 
 sub MY::postamble
 {
   $fbmm-&gt;mm_postamble;
 }
</pre>
<p>And we can invoke all the normal MakeMaker style stuff and our C code will be compiled, linked and installed at the appropriate steps.</p>

<pre> % perl Makefile.PL
 Generating a Unix-style Makefile
 Writing Makefile for Foo
 Writing MYMETA.yml and MYMETA.json
 % make
 cp lib/Foo.pm blib/lib/Foo.pm
 &quot;/Users/ollisg/perl5/perlbrew/perls/perl-5.30.0/bin/perl&quot; -MFFI::Build::MM=cmd -e fbx_build
 CC ffi/foo.c
 LD blib/lib/auto/share/dist/Foo/lib/libFoo.dylib
 % make test
 &quot;/Users/ollisg/perl5/perlbrew/perls/perl-5.30.0/bin/perl&quot; -MFFI::Build::MM=cmd -e fbx_build
 &quot;/Users/ollisg/perl5/perlbrew/perls/perl-5.30.0/bin/perl&quot; -MFFI::Build::MM=cmd -e fbx_test
 PERL_DL_NONLAZY=1 &quot;/Users/ollisg/perl5/perlbrew/perls/perl-5.30.0/bin/perl&quot; &quot;-MExtUtils::Command::MM&quot; &quot;-MTest::Harness&quot; &quot;-e&quot; &quot;undef *Test::Harness::Switches; test_harness(0, 'blib/lib', 'blib/arch')&quot; t/*.t
 t/foo.t .. ok
 All tests successful.
 Files=1, Tests=3,  0 wallclock secs ( 0.01 usr  0.00 sys +  0.06 cusr  0.01 csys =  0.08 CPU)
 Result: PASS
</pre>
<p>If the &quot;Makefile.PL&quot; file above looks overly complicated, you can use the Dist::Zilla::Plugin::FFI::Build plugin to simplify your life if you are using Dist::Zilla:</p>

<pre> [FFI::Build]
 version = 1.04
</pre>
<p>Specifying version 1.04 will ensure that any &quot;.o&quot; or &quot;.so&quot; files are pruned from your build tree and not distributed by mistake.</p> <h3>Initialization example</h3>
<p>The bundle interface also gives you entry points which will be called automatically when your code is loaded and unloaded if they are found.</p>
<dl> 
<dt>&quot;ffi_pl_bundle_init&quot;</dt> 
<dd> <pre> void ffi_pl_bundle_init(const char *package, int argc, void *argv[]);
    </pre> <p>Called when the dynamic library is loaded. &quot;package&quot; is the Perl package that called &quot;bundle&quot; from Perl space. &quot;argc&quot; and &quot;argv&quot; represents an array of opaque pointers that can be passed as an array to bundle as the last argument. (the count &quot;argc&quot; is a little redundant because &quot;argv&quot; is also NULL terminated).</p> </dd> 
<dt>&quot;ffi_pl_bundle_constant&quot;</dt> 
<dd> <pre> void ffi_pl_bundle_constant(const char *package, ffi_platypus_constant_t *c);
    </pre> <p>Called immediately after &quot;ffi_pl_bundle_init&quot;, and is intended to allow you to set Perl constants from C space. For details on how this works and what methods you can call on the &quot;ffi_platypus_constant_t&quot; instance, see FFI::Platypus::Constant.</p> </dd> 
<dt>&quot;ffi_pl_bundle_fini&quot;</dt> 
<dd> <pre> void ffi_pl_bundle_fini(const char *package);
    </pre> <p>Called when the dynamic library is unloaded. &quot;package&quot; is the Perl package that called &quot;bundle&quot; from Perl space when the library was loaded. <b>CAVEAT</b>: if you attach any functions then this will never be called, because attaching functions locks the Platypus instance into memory along with the libraries which it is using.</p> </dd>
</dl>
<p>Here is an example that passes the version and a callback back into Perl space that emulates the Perl 5.10 &quot;say&quot; feature.</p>
<p>&quot;ffi/init.c&quot;:</p>

<pre> #include &lt;ffi_platypus_bundle.h&gt;
 
 char buffer[512];
 const char *version;
 void (*say)(const char *);
 
 void
 ffi_pl_bundle_init(const char *package, int argc, void *argv[])
 {
   version = argv[0];
   say     = argv[1];
 
   say(&quot;in init!&quot;);
 
   snprintf(buffer, 512, &quot;package = %s, version = %s&quot;, package, version);
   say(buffer);
 
   snprintf(buffer, 512, &quot;args = %d&quot;, argc);
   say(buffer);
 }
 
 void
 ffi_pl_bundle_fini(const char *package)
 {
   say(&quot;in fini!&quot;);
 }
</pre>
<p>&quot;lib/Init.pm&quot;:</p>

<pre> package Init;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 
 our $VERSION = '1.00';
 
 {
   my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 
   my $say = $ffi-&gt;closure(sub {
     my $string = shift;
     print &quot;$string\n&quot;;
   });
 
   $ffi-&gt;bundle([
     $ffi-&gt;cast( 'string' =&gt; 'opaque', $VERSION ),
     $ffi-&gt;cast( '(string)-&gt;void' =&gt; 'opaque', $say ),
   ]);
 
   undef $ffi;
   undef $say;
 }
 
 1;
</pre>
<p>The deinitialization order for the $say callback and the $ffi instance is essential here, so we do it manually with &quot;undef&quot;:</p>

<pre> undef $ffi;
 undef $say;
</pre>
<p>First we deallocate $ffi which calls &quot;ffi_pl_bundle_fini&quot;, which calls $say, so we want to make sure the latter is still allocated. Once &quot;ffi_pl_bundle_fini&quot; is done, we can safely deallocate $say.</p>
<p>If &quot;ffi_pl_bundle_fini&quot; didn't call back into Perl space like this then we don't have to be as careful about deallocating things in Perl space.</p> <h3>Compiler or linker flags example</h3>
<p>There are times when you will want to specify your own compiler and linker flags for the C code that you are bundling. The &quot;TL;DR&quot; is that you can put a &quot;.fbx&quot; file in your &quot;ffi&quot; directory. This is a Perl script that returns a hash reference that is passed into the FFI::Build constructor. This allows you to set a number of options, including compiler and linker flags. A more detailed example follows:</p>
<p>You may want or need to set compiler and linker flags for your bundled C code. For example, say we have a header file, but instead of putting it in the &quot;ffi&quot; directory we want to put it in a separate directory called &quot;include&quot;.</p>
<p>&quot;include/answer.h&quot;:</p>

<pre> #ifndef ANSWER_H
 #define ANSWER_H
 
 int answer(void);
 
 #endif
</pre>
<p>&quot;ffi/answer.c&quot;:</p>

<pre> int
 answer(void)
 {
   /* the answer to life the universe and everything */
   return 42;
 }
</pre>
<p>&quot;lib/Answer.pm&quot;:</p>

<pre> package Answer;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 use Exporter qw( import );
 
 our @EXPORT = qw( answer );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;bundle;
 $ffi-&gt;attach( answer =&gt; [] =&gt; 'int' );
 
 1;
</pre>
<p>If you try to use this module just as-is you will get an error, about not being able to find the header file. Probably something like this:</p>

<pre> ffi/answer.c:1:10: fatal error: 'answer.h' file not found
</pre>
<p>So we put a &quot;answer.fbx&quot; file in the &quot;ffi&quot; directory. (In case you are wondering FBX stands for &quot;Ffi Build and file eXtensions should whenever possible be three characters long&quot;). The name of the file can be anything so long as it ends in &quot;.fbx&quot;, we just choose &quot;answer&quot; here because that is the name of the project.</p>
<p>&quot;ffi/answer.fbx&quot;:</p>

<pre> our $DIR;
 
 return {
   cflags =&gt; &quot;-I/include&quot;,
   source =&gt; &quot;$DIR/*.c&quot;,
 }
</pre>
<p>The $DIR variable is provided by the builder code. It is the root of the distribution, and is helpful if you need a fully qualified path. In this case you could have also used &quot;ffi/*.c&quot;.</p>
<p>The script returns a hash reference which is passed into the FFI::Build constructor, so you can use any of the options supported by that class. Now we should be able to use our bundled module:</p>

<pre> % perl -Ilib -MAnswer=answer -E 'say answer'
 42
</pre> <h3>Using bundled code with Alien.</h3>
<p>A useful technique is to use Platypus with Alien technology. The Alien namespace is reserved for providing external non-Perl dependencies for CPAN modules. The nominal Alien module when installed looks for the library locally, and if it can't be found it fetches it from the internet, builds it, and installs it in a private directory so that it can be used by other CPAN modules. For Aliens that provide shared libraries, and that have simple interfaces that do not require additional C code you can easily just pass the shared libraries to Platypus directly. For modules that require some bundled C code and an Alien you have to link the Alien library with your bundled code. If the Alien uses the Alien::Base interface then all you have to do is give the name of the Alien to FFI::Build.</p>
<p>For example, the &quot;bzip2&quot; library provides an interface that requires the caller to allocate a C &quot;struct&quot; and then pass it to its various functions. The &quot;struct&quot; is actually pretty simple and you could use FFI::C or FFI::Platypus::Record, but here is an example of how you would connect bundled C code with an Alien.</p>
<p>&quot;ffi/compress.c&quot;:</p>

<pre> #include &lt;bzlib.h&gt;
 #include &lt;stdlib.h&gt;
 
 int
 bzip2__new(bz_stream **stream, int blockSize100k, int verbosity, int workFactor )
 {
   *stream = malloc(sizeof(bz_stream));
   (*stream)-&gt;bzalloc = NULL;
   (*stream)-&gt;bzfree  = NULL;
   (*stream)-&gt;opaque  = NULL;
 
   return BZ2_bzCompressInit(*stream, blockSize100k, verbosity, workFactor );
 }
</pre>
<p>&quot;lib/Bzip2.pm&quot;:</p>

<pre> package Bzip2;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 use FFI::Platypus::Memory qw( free );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;bundle;
 
 $ffi-&gt;mangler(sub {
   my $name = shift;
   $name =~ s/^/bzip2__/ unless $name =~ /^BZ2_/;
   $name;
 });
 
 =head2 new
 
  my $bzip2 = Bzip2-&gt;new($block_size_100k, $verbosity, $work_flow);
 
 =cut
 
 $ffi-&gt;attach( new =&gt; ['opaque*', 'int', 'int', 'int'] =&gt; 'int' =&gt; sub {
   my $xsub = shift;
   my $class = shift;
   my $ptr;
   my $ret = $xsub-&gt;(\$ptr, @_);
   return bless \$ptr, $class;
 });
 
 $ffi-&gt;attach( [ BZ2_bzCompressEnd =&gt; 'DESTROY' ] =&gt; ['opaque'] =&gt; 'int' =&gt; sub {
   my $xsub = shift;
   my $self = shift;
   my $ret = $xsub-&gt;($$self);
   free $$self;
 });
 
 1;
</pre>
<p>The &quot;.fbx&quot; file that goes with this to make it work with Alien::Libbz2 is now pretty trivial:</p>
<p>&quot;ffi/bz2.fbx&quot;:</p>

<pre> {
   alien =&gt; ['Alien::Libbz2'],
   source =&gt; ['ffi/*.c'],
 };
</pre> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
