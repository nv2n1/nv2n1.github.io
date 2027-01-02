---
title: "bup-bloom(1)"
name: "bup-bloom"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-bloom/"
description: "bup-bloom – generates, regenerates, updates bloom filters"
---

<p>bup-bloom – generates, regenerates, updates bloom filters</p> <h2>SYNOPSIS</h2>
<pre><code>bup bloom [-d dir] [-o outfile] [-k hashes] [-c idxfile] [-f] [--ruin]</code></pre><h2>DESCRIPTION</h2>
<p>bup bloom builds a bloom filter file for a bup repository. If one already exists, it checks the filter and updates or regenerates it as needed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--ruin</dt> 
<dd>destroy bloom filters by setting the whole bitmask to zeros. you really want to know what you are doing if run this and you want to delete the resulting bloom when you are done with it.</dd> 
<dt>-f, --force</dt> 
<dd>don’t update the existing bloom file; generate a new one from scratch.</dd> 
<dt>-d, --dir=<i>directory</i></dt> 
<dd>the directory, containing .idx files, to process. Defaults to $BUP_DIR/objects/pack</dd> 
<dt>-o, --outfile=<i>outfile</i></dt> 
<dd>the file to write the bloom filter to. defaults to $dir/bup.bloom</dd> 
<dt>-k, --hashes=<i>hashes</i></dt> 
<dd>number of hash functions to use only 4 and 5 are valid. defaults to 5 for repositories &lt; 2 TiB, or 4 otherwise. See comments in git.py for more on this value.</dd> 
<dt>-c, --check=<i>idxfile</i></dt> 
<dd>checks the bloom file (counterintuitively outfile) against the specified .idx file, first checks that the bloom filter is claiming to contain the .idx, then checks that it does actually contain all of the objects in the .idx. Does not write anything and ignores the -k option.</dd>
</dl> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Brandon Low <a href="mailto:lostlogic@lostlogicx.com">lostlogic@lostlogicx.com</a>.</p>
