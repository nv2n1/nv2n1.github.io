---
title: "bup-damage(1)"
name: "bup-damage"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-damage/"
description: "bup-damage – randomly destroy blocks of a file"
---

<p>bup-damage – randomly destroy blocks of a file</p> <h2>SYNOPSIS</h2>
<pre><code>bup damage [-n count] [-s maxsize] [--percent pct] [-S seed] [--equal] &lt;filenames...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use bup damage to deliberately destroy blocks in a .pack or .idx file (from .bup/objects/pack) to test the recovery features of bup-fsck(1) or other programs.</p>
<p><i>THIS PROGRAM IS EXTREMELY DANGEROUS AND WILL DESTROY YOUR DATA</i></p>
<p>bup damage is primarily useful for automated or manual tests of data recovery tools, to reassure yourself that the tools actually work.</p>
<p>Note that the details of the current behavior may change (particularly the details not documented here). For example the moment, the damage is strictly probabilistic, and so may or may not actually alter any given block. With a block size of 1, there should be a 1/256 chance that the block won’t actually change. This behavior may change.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-n, --num=<i>numblocks</i></dt> 
<dd>the number of separate blocks to damage in each file (default 10). Note that it’s possible for more than one damaged segment to fall in the same bup-fsck(1) recovery block, so you might not damage as many recovery blocks as you expect. If this is a problem, use --equal.</dd> 
<dt>-s, --size=<i>maxblocksize</i></dt> 
<dd>the maximum size, in bytes, of each damaged block (default 1 unless --percent is specified). Note that because of the way bup-fsck(1) works, a multi-byte block could fall on the boundary between two recovery blocks, and thus damaging two separate recovery blocks. In small files, it’s also possible for a damaged block to be larger than a recovery block. If these issues might be a problem, you should use the default damage size of one byte.</dd> 
<dt>--percent=<i>maxblockpercent</i></dt> 
<dd>the maximum size, in percent of the original file, of each damaged block. If both --size and --percent are given, the maximum block size is the minimum of the two restrictions. You can use this to ensure that a given block will never damage more than one or two <a href="/docs/linux/man/1-git-fsck/">git-fsck</a>(1) recovery blocks.</dd> 
<dt>-S, --seed=<i>randomseed</i></dt> 
<dd>seed the random number generator with the given value. If you use this option, your tests will be repeatable, since the damaged block offsets, sizes, and contents will be the same every time. By default, the random numbers are different every time (so you can run tests in a loop and repeatedly test with different damage each time).</dd> 
<dt>--equal</dt> 
<dd>instead of choosing random offsets for each damaged block, space the blocks equally throughout the file, starting at offset 0. If you also choose a correct maximum block size, this can guarantee that any given damage block never damages more than one <a href="/docs/linux/man/1-git-fsck/">git-fsck</a>(1) recovery block. (This is also guaranteed if you use -s 1.)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># make a backup in case things go horribly wrong
cp -pPR ~/.bup/objects/pack ~/bup-packs.bak
# generate recovery blocks for all packs
bup fsck -g
# deliberately damage the packs
bup damage -n 10 -s 1 -S 0 ~/.bup/objects/pack/*.{pack,idx}
# recover from the damage
bup fsck -r
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-fsck(1), par2(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
