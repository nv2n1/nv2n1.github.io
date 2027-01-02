---
title: "FFI::Platypus::Record::TieArray(3)"
name: "ffi-platypus-record-tiearray"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-record-tiearray/"
description: "FFI::Platypus::Record::TieArray – Tied array interface for record array members"
---

<p>FFI::Platypus::Record::TieArray – Tied array interface for record array members</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> package Foo;
 
 use FFI::Platypus::Record;
 use FFI::Platypus::Record::TieArray;
 
 record_layout(qw(
   int[20]  _bar
 ));
 
 sub bar
 {
   my($self, $arg) = @_;
   $self-&gt;_bar($arg) if ref($arg) eq ' ARRAY';
   tie my @list, 'FFI::Platypus::Record::TieArray',
     $self, '_bar', 20;
 }
 
 package main;
 
 my $foo = Foo-&gt;new;
 
 my $bar5 = $foo-&gt;bar-&gt;[5];  # get the 5th element of the bar array
 $foo-&gt;bar-&gt;[5] = 10;        # set the 5th element of the bar array
 @{ $foo-&gt;bar } = ();        # set all elements in bar to 0
 @{ $foo-&gt;bar } = (1..5);    # set the first five elements of the bar array</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: This module is considered EXPERIMENTAL. It may go away or be changed in incompatible ways, possibly without notice, but not without a good reason.</p>
<p>This class provides a tie interface for record array members.</p>
<p>In the future a short cut for using this with FFI::Platypus::Record directly may be provided.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The main Platypus documentation.</dd> 
<dt>FFI::Platypus::Record</dt> 
<dd>Documentation on Platypus records.</dd>
</dl> <h2>AUTHOR</h2>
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
