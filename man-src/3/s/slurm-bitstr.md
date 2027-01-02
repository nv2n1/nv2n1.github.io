---
title: "Slurm::Bitstr(3)"
name: "slurm-bitstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-slurm-bitstr/"
description: "Slurm::Bitstr – Bitstring functions in libslurm"
---

<p>Slurm::Bitstr – Bitstring functions in libslurm</p> <h2>SYNOPSIS</h2>
<pre><code> use Slurm;
 $bitmap = Slurm::Bitstr::alloc(32);
 if ($bitmap-&gt;test(10)) {
        print "bit 10 is set\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>The Slurm::Bitstr class is a wrapper of the bit string functions in libslurm. This package is loaded and bootstrapped with package Slurm.</p> <h2>METHODS</h2>
<p><i>$bitmap</i><i> = Slurm::Bitstr::alloc($nbits);</i></p>
<p>Allocate a bitstring object with $nbits bits. An opaque bitstr object is returned. This is a <b>CLASS METHOD</b>.</p>
<p><i>$bitmap</i><i>-&gt;realloc($nbits);</i></p>
<p>Reallocate a bitstring(expand or contract size). $nbits is the number of bits in the new bitstring.</p>
<p><i>$len</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>size()</i></b><i>;</i></p>
<p>Return the number of possible bits in a bitstring.</p>
<p><i>$cond</i><i> = </i><i>$bitmap</i><i>-&gt;test($n);</i></p>
<p>Check if bit $n of $bitmap is set.</p>
<p><i>$bitmap</i><i>-&gt;set($n);</i></p>
<p>Set bit $n of $bitmap.</p>
<p><i>$bitmap</i><i>-&gt;clear($n);</i></p>
<p>Clear bit $n of $bitmap.</p>
<p><i>$bitmap</i><i>-&gt;nset($start, </i><i>$stop</i><i>);</i></p>
<p>Set bits $start .. $stop in $bitmap.</p>
<p><i>$bitmap</i><i>-&gt;nclear($start, </i><i>$stop</i><i>);</i></p>
<p>Clear bits $start .. $stop in $bitmap.</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>ffc()</i></b><i>;</i></p>
<p>Find first bit clear in $bitmap.</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;nffc($n)</i></p>
<p>Find the first $n contiguous bits clear in $bitmap.</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;noc($n, </i><i>$seed</i><i>);</i></p>
<p>Find $n contiguous bits clear in $bitmap starting at offset $seed.</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;nffs($n);</i></p>
<p>Find the first $n contiguous bits set in $bitmap.</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>ffs()</i></b><i>;</i></p>
<p>Find first bit set in $bitmap;</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>fls()</i></b><i>;</i></p>
<p>Find last bit set in $bitmap;</p>
<p><i>$bitmap</i><i>-&gt;</i><b><i>fill_gaps()</i></b><i>;</i></p>
<p>Set all bits of $bitmap between the first and last bits set(i.e. fill in the gaps to make set bits contiguous).</p>
<p><i>$cond</i><i> = </i><i>$bitmap1</i><i>-&gt;super_set($bitmap2);</i></p>
<p>Return 1 if all bits set in $bitmap1 are also set in $bitmap2, 0 otherwise.</p>
<p><i>$cond</i><i> = </i><i>$bitmap1</i><i>-&gt;equal($bitmap2);</i></p>
<p>Return 1 if $bitmap1 and $bitmap2 are identical, 0 otherwise.</p>
<p><i>$bitmap1</i><i>-&gt;and($bitmap2);</i></p>
<p>$bitmap1 &amp;= $bitmap2.</p>
<p><i>$bitmap</i><i>-&gt;</i><b><i>not()</i></b><i>;</i></p>
<p>$bitmap = ~$bitmap.</p>
<p><i>$bitmap1</i><i>-&gt;or($bitmap2);</i></p>
<p>$bitmap1 |= $bitmap2.</p>
<p><i>$new</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>copy()</i></b><i>;</i></p>
<p>Return a copy of the supplied bitmap.</p>
<p><i>$dest_bitmap</i><i>-&gt;copybits($src_bitmap);</i></p>
<p>Copy all bits of $src_bitmap to $dest_bitmap.</p>
<p><i>$n</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>set_count()</i></b><i>;</i></p>
<p>Count the number of bits set in bitstring.</p>
<p><i>$n</i><i> = </i><i>$bitmap1</i><i>-&gt;overlap($bitmap2);</i></p>
<p>Return number of bits set in $bitmap1 that are also set in $bitmap2, 0 if no overlap.</p>
<p><i>$n</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>clear_count()</i></b><i>;</i></p>
<p>Count the number of bits clear in bitstring.</p>
<p><i>$n</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>nset_max_count()</i></b><i>;</i></p>
<p>Return the count of the largest number of contiguous bits set in $bitmap.</p>
<p><i>$sum</i><i> = </i><i>$bitmap</i><i>-&gt;inst_and_set_count($int_array);</i></p>
<p>And $int_array and $bitmap and sum the elements corresponding to set entries in $bitmap.</p>
<p><i>$new</i><i> = </i><i>$bitmap</i><i>-&gt;rotate_copy($n, </i><i>$nbits</i><i>);</i></p>
<p>Return a copy of $bitmap rotated by $n bits. Number of bit in the new bitmap is $nbits.</p>
<p><i>$bitmap</i><i>-&gt;rotate($n);</i></p>
<p>Rotate $bitmap by $n bits.</p>
<p><i>$new</i><i> = </i><i>$bitmap</i><i>-&gt;pick_cnt($nbits);</i></p>
<p>Build a bitmap containing the first $nbits of $bitmap which are set.</p>
<p><i>$str</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>fmt()</i></b><i>;</i></p>
<p>Convert $bitmap to range string format, e.g. 0-5,42</p>
<p><i>$rc</i><i> = </i><i>$bitmap</i><i>-&gt;unfmt($str);</i></p>
<p>Convert range string format to bitmap.</p>
<p><i>$array</i><i> = Slurm::Bitstr::bitfmt2int($str);</i></p>
<p>Convert $str describing bitmap (output from <b>fmt()</b>, e.g. &quot;0-30,45,50-60&quot;) into an array of integer (start/end) pairs terminated by -1 (e.g. &quot;0, 30, 45, 45, 50, 60, -1&quot;).</p>
<p><i>$str</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>fmt_hexmask()</i></b><i>;</i></p>
<p>Given a bit string, allocate and return a string in the form of: <br/> &quot;0x0123ABC\0&quot; <br/> ^ ^ <br/> | | <br/> MSB LSB</p>
<p><i>$rc</i><i> = </i><i>$bitmap</i><i>-&gt;unfmt_hexmask($str);</i></p>
<p>Give a hex mask string &quot;0x0123ABC\0&quot;, convert to a bit string. <br/> ^ ^ <br/> | | <br/> MSB LSB</p>
<p><i>$str</i><i> = </i><i>$bitmap</i><i>-&gt;</i><b><i>fmt_binmask()</i></b><i>;</i></p>
<p>Given a bit string, allocate and return a binary string in the form of: <br/> &quot;0001010\0&quot; <br/> ^ ^ <br/> | | <br/> MSB LSB</p>
<p><i>$rc</i><i> = </i><i>$bitmap</i><i>-&gt;unfmt_binmask($str);</i></p>
<p>Give a bin mask string &quot;0001010\0&quot;, convert to a bit string. <br/> ^ ^ <br/> | | <br/> MSB LSB</p>
<p><i>$pos</i><i> = </i><i>$bitmap</i><i>-&gt;get_bit_num($n);</i></p>
<p>Find position of the $n-th set bit(0 based, i.e., the first set bit is the 0-th) in $bitmap. Returns -1 if there are less than $n bits set.</p>
<p><i>$n</i><i> = </i><i>$bitmap</i><i>-&gt;get_pos_num($pos);</i></p>
<p>Find the number of bits set minus one in $bitmap between bit position [0 .. $pos]. Returns -1 if no bits are set between [0 .. $pos].</p> <h2>SEE ALSO</h2>
<p>Slurm</p> <h2>AUTHOR</h2>
<p>This library is created by Hongjia Cao, &lt;hjcao(AT)nudt.edu.cn&gt; and Danny Auble, &lt;da(AT)llnl.gov&gt;. It is distributed with Slurm.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
