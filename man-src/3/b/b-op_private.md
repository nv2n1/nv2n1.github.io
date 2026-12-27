---
title: "B::Op_private(3)"
name: "b-op_private"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-op_private/"
description: "B::Op_private – OP op_private flag definitions"
---

<p>B::Op_private – OP op_private flag definitions</p> <h2>SYNOPSIS</h2>
<pre><code>    use B::Op_private;
    # flag details for bit 7 of OP_AELEM's op_private:
    my $name  = $B::Op_private::bits{aelem}{7}; # OPpLVAL_INTRO
    my $value = $B::Op_private::defines{$name}; # 128
    my $label = $B::Op_private::labels{$name};  # LVINTRO
    # the bit field at bits 5..6 of OP_AELEM's op_private:
    my $bf  = $B::Op_private::bits{aelem}{6};
    my $mask = $bf-&gt;{bitmask}; # etc</code></pre><h2>DESCRIPTION</h2>
<p>This module provides four global hashes:</p>

<pre>    %B::Op_private::bits
    %B::Op_private::defines
    %B::Op_private::labels
    %B::Op_private::ops_using
</pre>
<p>which contain information about the per-op meanings of the bits in the op_private field.</p> <h3>%bits</h3>
<p>This is indexed by op name and then bit number (0..7). For single bit flags, it returns the name of the define (if any) for that bit:</p>

<pre>   $B::Op_private::bits{aelem}{7} eq 'OPpLVAL_INTRO';
</pre>
<p>For bit fields, it returns a hash ref containing details about the field. The same reference will be returned for all bit positions that make up the bit field; so for example these both return the same hash ref:</p>

<pre>    $bitfield = $B::Op_private::bits{aelem}{5};
    $bitfield = $B::Op_private::bits{aelem}{6};
</pre>
<p>The general format of this hash ref is</p>

<pre>    {
        # The bit range and mask; these are always present.
        bitmin        =&gt; 5,
        bitmax        =&gt; 6,
        bitmask       =&gt; 0x60,
        # (The remaining keys are optional)
        # The names of any defines that were requested:
        mask_def      =&gt; 'OPpFOO_MASK',
        baseshift_def =&gt; 'OPpFOO_SHIFT',
        bitcount_def  =&gt; 'OPpFOO_BITS',
        # If present, Concise etc will display the value with a 'FOO='
        # prefix. If it equals '-', then Concise will treat the bit
        # field as raw bits and not try to interpret it.
        label         =&gt; 'FOO',
        # If present, specifies the names of some defines and the
        # display labels that are used to assign meaning to particu-
        # lar integer values within the bit field; e.g. 3 is dis-
        # played as 'C'.
        enum          =&gt; [ qw(
                             1   OPpFOO_A  A
                             2   OPpFOO_B  B
                             3   OPpFOO_C  C
                         )],
    };
</pre> <h3>%defines</h3>
<p>This gives the value of every &quot;OPp&quot; define, e.g.</p>

<pre>    $B::Op_private::defines{OPpLVAL_INTRO} == 128;
</pre> <h3>%labels</h3>
<p>This gives the short display label for each define, as used by &quot;B::Concise&quot; and &quot;perl -Dx&quot;, e.g.</p>

<pre>    $B::Op_private::labels{OPpLVAL_INTRO} eq 'LVINTRO';
</pre>
<p>If the label equals '-', then Concise will treat the bit as a raw bit and not try to display it symbolically.</p> <h3>%ops_using</h3>
<p>For each define, this gives a reference to an array of op names that use the flag.</p>

<pre>    @ops_using_lvintro = @{ $B::Op_private::ops_using{OPp_LVAL_INTRO} };
</pre>
