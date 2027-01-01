---
title: "Number::Bytes::Human(3)"
name: "number-bytes-human"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-bytes-human/"
description: "Number::Bytes::Human – Convert byte count to human readable format"
---

<p>Number::Bytes::Human – Convert byte count to human readable format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Number::Bytes::Human qw(format_bytes parse_bytes);
  $size = format_bytes(0); # '0'
  $size = format_bytes(2*1024); # '2.0K'
  $size = format_bytes(1_234_890, bs =&gt; 1000); # '1.3M'
  $size = format_bytes(1E9, bs =&gt; 1000); # '1.0G'
  my $bytes = parse_bytes('1.0K');   # 1024
  my $bytes = parse_bytes('1.0KB');  # 1000, SI unit
  my $bytes = parse_bytes('1.0KiB'); # 1024, SI unit
  # the OO way
  $human = Number::Bytes::Human-&gt;new(bs =&gt; 1000, si =&gt; 1);
  $size = $human-&gt;format(1E7); # '10MB'
  $bytes = $human-&gt;parse('10MB');   # 10*1000*1000
  $bytes = $human-&gt;parse('10MiB');  # 10*1024*1024
  $bytes = $human-&gt;parse('10M');    # Error, no SI unit
  $human-&gt;set_options(zero =&gt; '-');
  $size = $human-&gt;format(0);    # '-'
  $bytes = $human-&gt;parse('-');  # 0
  $human = Number::Bytes::Human-&gt;new(bs =&gt; 1000, round_style =&gt; 'round', precision =&gt; 2);
  $size = $human-&gt;format(10240000); # '10.24MB'</code></pre><h2>DESCRIPTION</h2>
<p>THIS IS ALPHA SOFTWARE: THE DOCUMENTATION AND THE CODE WILL SUFFER CHANGES SOME DAY (THANKS, GOD!).</p>
<p>This module provides a formatter which turns byte counts to usual readable format, like '2.0K', '3.1G', '100B'. It was inspired in the &quot;-h&quot; option of Unix utilities like &quot;du&quot;, &quot;df&quot; and &quot;ls&quot; for &quot;human-readable&quot; output.</p>
<p>From the FreeBSD man page of &quot;df&quot;: http://www.freebsd.org/cgi/man.cgi?query=df</p>

<pre>  &quot;Human-readable&quot; output.  Use unit suffixes: Byte, Kilobyte,
  Megabyte, Gigabyte, Terabyte and Petabyte in order to reduce the
  number of digits to four or fewer using base 2 for sizes.
  byte      B
  kilobyte  K = 2**10 B = 1024 B
  megabyte  M = 2**20 B = 1024 * 1024 B
  gigabyte  G = 2**30 B = 1024 * 1024 * 1024 B
  terabyte  T = 2**40 B = 1024 * 1024 * 1024 * 1024 B
  petabyte  P = 2**50 B = 1024 * 1024 * 1024 * 1024 * 1024 B
  exabyte   E = 2**60 B = 1024 * 1024 * 1024 * 1024 * 1024 * 1024 B
  zettabyte Z = 2**70 B = 1024 * 1024 * 1024 * 1024 * 1024 * 1024 * 1024 B
  yottabyte Y = 2**80 B = 1024 * 1024 * 1024 * 1024 * 1024 * 1024 * 1024 * 1024 B
</pre>
<p>I have found this link to be quite useful:</p>

<pre>  http://www.t1shopper.com/tools/calculate/
</pre>
<p>If you feel like a hard-drive manufacturer, you can start counting bytes by powers of 1000 (instead of the generous 1024). Just use &quot;bs =&gt; 1000&quot;.</p>
<p>But if you are a floppy disk manufacturer and want to start counting in units of 1024000 (for your &quot;1.44 MB&quot; disks)? Then use &quot;bs =&gt; 1_024_000&quot;.</p>
<p>If you feel like a purist academic, you can force the use of metric prefixes according to the Dec 1998 standard by the IEC. Never mind the units for base 1000 are &quot;('B', 'kB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB')&quot; and, even worse, the ones for base 1024 are &quot;('B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB', 'EiB', 'ZiB', 'YiB')&quot; with the horrible names: bytes, kibibytes, mebibytes, etc. All you have to do is to use &quot;si =&gt; 1&quot;. Ain't that beautiful the SI system? Read about it:</p>

<pre>  http://physics.nist.gov/cuu/Units/binary.html
</pre>
<p>You can try a pure Perl &quot;ls -lh&quot;-inspired command with the one-liner, er, two-liner:</p>

<pre>  $ perl -MNumber::Bytes::Human=format_bytes \
         -e 'printf &quot;%5s %s\n&quot;, format_bytes(-s), $_ for @ARGV' *
</pre>
<p>Why to write such a module? Because if people can write such things in C, it can be written much easier in Perl and then reused, refactored, abused. And then, when it is much improved, some brave soul can port it back to C (if only for the warm feeling of painful programming).</p>
<p>It is also possible to parse human readable formatted bytes. The automatic format detection recognizes SI units with the blocksizes of 1000 and 1024 respectively and additionally the customary K / M / G etc. with blocksize 1024. When si =&gt; 1 is added to the options only SI units are recognized. Explicitly specifying a blocksize changes it for all detected units.</p> <h3>OBJECTS</h3>
<p>An alternative to the functional style of this module is the OO fashion. This is useful for avoiding the unnecessary parsing of the arguments over and over if you have to format lots of numbers</p>

<pre>  for (@sizes) {
    my $fmt_size = format_bytes($_, @args);
    ...
  }
</pre>
<p>versus</p>

<pre>  my $human = Number::Format::Bytes-&gt;new(@args);
  for (@sizes) {
    my $fmt_size = $human-&gt;format($_);
    ...
  }
</pre>
<p>for TODO [TODO] MAKE IT JUST A MATTER OF STYLE: memoize <b>_parse_args()</b> $seed == undef</p> <h3>FUNCTIONS</h3>
<dl> 
<dt><b>format_bytes</b></dt> 
<dd> <pre>  $h_size = format_bytes($size, @options);
    </pre> <p>Turns a byte count (like 1230) to a readable format like '1.3K'. You have a bunch of options to play with. See the section &quot;OPTIONS&quot; to know the details.</p> </dd> 
<dt><b>parse_bytes</b></dt> 
<dd> <pre>  $size = parse_bytes($h_size, @options);
    </pre> <p>Turns a human readable byte count into a number of the equivalent bytes.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  $h = Number::Bytes::Human-&gt;new(@options);
    </pre> <p>The constructor. For details on the arguments, see the section &quot;OPTIONS&quot;.</p> </dd> 
<dt><b>format</b></dt> 
<dd> <pre>  $h_size = $h-&gt;format($size);
    </pre> <p>Turns a byte count (like 1230) to a readable format like '1.3K'. The statements</p>  <pre>  $h = Number::Bytes::Human-&gt;new(@options);
  $h_size = $h-&gt;format($size);
    </pre> <p>are equivalent to &quot;$h_size = format_bytes($size, @options)&quot;, with only one pass for the option arguments.</p> </dd> 
<dt><b>parse</b></dt> 
<dd> <pre>  $size = $h-&gt;parse($h_size)
    </pre> <p>Turns a human readable byte count into the number of bytes. The statements</p>  <pre>  $h = Number::Bytes::Human-&gt;new(@options);
  $size = $h-&gt;format($h_size);
    </pre> <p>are equivalent to &quot;$size = parse_bytes($h_size, @options)&quot;, with only one pass for the option arguments.</p> </dd> 
<dt><b>set_options</b></dt> 
<dd> <pre>  $h-&gt;set_options(@options);
    </pre> <p>To alter the options of a &quot;Number::Bytes::Human&quot; object. See &quot;OPTIONS&quot;.</p> </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt>BASE</dt> 
<dd> <pre>  block | base | block_size | bs =&gt; 1000 | 1024 | 1024000
  base_1024 | block_1024 | 1024 =&gt; 1
  base_1000 | block_1000 | 1000 =&gt; 1
    </pre> <p>The base to be used: 1024 (default), 1000 or 1024000.</p> <p>Any other value throws an exception.</p> </dd> 
<dt>SUFFIXES</dt> 
<dd> <pre>  suffixes =&gt; 1000 | 1024 | 1024000 | si_1000 | si_1024 | $arrayref
    </pre> <p>By default, the used suffixes stand for '', 'K', 'M', ... for base 1024 and '', 'k', 'M', ... for base 1000 (which are indeed the usual metric prefixes with implied unit as bytes, 'B'). For the weird 1024000 base, suffixes are '', 'M', 'T', etc.</p> </dd> 
<dt>ZERO</dt> 
<dd> <pre>  zero =&gt; string | undef
    </pre> <p>The string 0 maps to ('0' by default). If &quot;undef&quot;, the general case is used. The string may contain '%S' in which case the suffix for byte is used.</p>  <pre>  format_bytes(0, zero =&gt; '-') =&gt; '-'
    </pre> </dd> 
<dt>METRIC SYSTEM</dt> 
<dd> <pre>  si =&gt; 1
    </pre> </dd> 
<dt>ROUND</dt> 
<dd> <pre>  round_function =&gt; $coderef
  round_style =&gt; 'ceil' | 'floor' | 'round' | 'trunc'
    </pre> </dd> 
<dt>TO_S</dt> 
 
<dt>QUIET</dt> 
<dd> <pre>  quiet =&gt; 1
    </pre> <p>Suppresses the warnings emitted. Currently, the only case is when the number is large than &quot;$base**(@suffixes+1)&quot;.</p> </dd> 
<dt>PRECISION</dt> 
<dd> <pre>  precision =&gt; &lt;integer&gt;
    </pre> <p>default = 1 sets the precicion of digits, only apropreacte for round_style 'round' or if you want to accept it in as the second parameter to your custome round_function.</p> </dd> 
<dt>PRECISION_CUTOFF</dt> 
<dd> <pre>  precision_cutoff =&gt; &lt;integer&gt;
    </pre> <p>default = 1 when the number of digits exceeds this number causes the precision to be cutoff (was default behaviour in 0.07 and below)</p> </dd>
</dl> <h3>EXPORT</h3>
<p>It is alright to import &quot;format_bytes&quot; and &quot;parse_bytes&quot;, but nothing is exported by default.</p> <h2>DIAGNOSTICS</h2>
<pre>  &quot;unknown round style '$style'&quot;;
  &quot;invalid base: $block (should be 1024, 1000 or 1024000)&quot;;
  &quot;round function ($args{round_function}) should be a code ref&quot;;
  &quot;suffixes ($args{suffixes}) should be 1000, 1024, 1024000 or an array ref&quot;;
  &quot;negative numbers are not allowed&quot; (??)
</pre> <h2>SEE ALSO</h2>
<p><i>lib/human.c</i> and <i>lib/human.h</i> in GNU coreutils.</p>
<p>The &quot;_convert()&quot; solution by COG in Filesys::DiskUsage.</p> <h2>BUGS</h2>
<p>Please report bugs via Github &lt;https://github.com/aferreira/cpan-Number-Bytes-Human/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Adriano R. Ferreira, &lt;ferreira@cpan.org&gt;</p>
<p>Dagobert Michelsen, &lt;dagobert@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2017 by Adriano R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
