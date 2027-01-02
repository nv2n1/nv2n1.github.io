---
title: "Test::Alien::Synthetic(3)"
name: "test-alien-synthetic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-alien-synthetic/"
description: "Test::Alien::Synthetic – A mock alien object for testing"
---

<p>Test::Alien::Synthetic – A mock alien object for testing</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use Test2::V0;
 use Test::Alien;
 
 my $alien = synthetic {
   cflags =&gt; '-I/foo/bar/include',
   libs   =&gt; '-L/foo/bar/lib -lbaz',
 };
 
 alien_ok $alien;
 
 done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to model a synthetic Alien class that implements the minimum Alien::Base interface needed by Test::Alien.</p>
<p>It can be useful if you have a non-Alien::Base based Alien distribution that you need to test.</p>
<p><b>NOTE</b>: The name of this class may move in the future, so do not refer to this class name directly. Instead create instances of this class using the Test::Alien#synthetic function.</p> <h2>ATTRIBUTES</h2> <h3>cflags</h3>
<p>String containing the compiler flags</p> <h3>cflags_static</h3>
<p>String containing the static compiler flags</p> <h3>libs</h3>
<p>String containing the linker and library flags</p> <h3>libs_static</h3>
<p>String containing the static linker and library flags</p> <h3>dynamic_libs</h3>
<p>List reference containing the dynamic libraries.</p> <h3>bin_dir</h3>
<p>Tool binary directory.</p> <h3>runtime_prop</h3>
<p>Runtime properties.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example using Alien::Libarchive which is a non-Alien::Base based Alien distribution.</p>

<pre> use strict;
 use warnings;
 use Test2::V0;
 use Test::Alien;
 use Alien::Libarchive;
 
 my $real = Alien::Libarchive-&gt;new;
 my $alien = synthetic {
   cflags       =&gt; scalar $real-&gt;cflags,
   libs         =&gt; scalar $real-&gt;libs,
   dynamic_libs =&gt; [$real-&gt;dlls],
 };
 
 alien_ok $alien;
 
 xs_ok do { local $/; &lt;DATA&gt; }, with_subtest {
   my($module) = @_;
   my $ptr = $module-&gt;archive_read_new;
   like $ptr, qr{^[0-9]+$};
   $module-&gt;archive_read_free($ptr);
 };
 
 ffi_ok { symbols =&gt; [qw( archive_read_new )] }, with_subtest {
   my($ffi) = @_;
   my $new  = $ffi-&gt;function(archive_read_new =&gt; [] =&gt; 'opaque');
   my $free = $ffi-&gt;function(archive_read_close =&gt; ['opaque'] =&gt; 'void');
   my $ptr = $new-&gt;();
   like $ptr, qr{^[0-9]+$};
   $free-&gt;($ptr);
 };
 
 done_testing;
 
 __DATA__
 
 #include &quot;EXTERN.h&quot;
 #include &quot;perl.h&quot;
 #include &quot;XSUB.h&quot;
 #include &lt;archive.h&gt;
 
 MODULE = TA_MODULE PACKAGE = TA_MODULE
 
 void *archive_read_new(class);
     const char *class;
   CODE:
     RETVAL = (void*) archive_read_new();
   OUTPUT:
     RETVAL
 
 void archive_read_free(class, ptr);
     const char *class;
     void *ptr;
   CODE:
     archive_read_free(ptr);
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Test::Alien</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
