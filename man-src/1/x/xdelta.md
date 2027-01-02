---
title: "xdelta(1)"
name: "xdelta"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdelta/"
description: "xdelta – Invoke Xdelta"
---

<p>xdelta – Invoke Xdelta</p> <h2>SYNOPSIS</h2>
<pre><code>xdelta subcommand [ option... ] [ operand... ]</code></pre><h2>DESCRIPTION</h2>
<p>Xdelta provides the ability to generate deltas between a pair of files and later apply those deltas. It operates similar to the <b>diff</b> and <b>patch</b> commands, but works on binary files and does not produce a human readable output.</p>
<p>Xdelta has three subcommands, delta, patch, and info. Delta accepts two file versions and produces a delta, while patch accepts the original file version and delta and produces the second version. The info command prints useful information about a delta. Each subcommand will be detailed seperately.</p>
 <h3>Gzip processing</h3>
<p>Attempting to compute a delta between compressed input files usually results in poor compression. This is because small differences between the original contents causes changes in the compression of whole blocks of data. To simplify things, Xdelta implements a special case for <i><a href="/docs/linux/man/1-gzip/">gzip</a></i>(1) compressed files. If any version input to the delta command is recognized as having gzip compression, it will be automatically decompressed into a temporary location prior to comparison. This temporary location is either the value of the <i>TMPDIR</i> environment variable, if set, otherwise &quot;/tmp&quot;.</p>
<p>The Xdelta patch header contains a flag indicating that the reconstructed version should be recompressed after applying the patch. In general, this allows Xdelta to operate transparently on gzip compressed inputs.</p>
<p>There is one potential problem when automatically processing gzip compressed files, which is that the recompressed content does not always match byte-for-byte with the original compressed content. The uncompressed content still matches, but if there is an external integrity check such as cryptographic signature verification, it may fail. To prevent this from happening, the --pristine option disables automatic gzip processing.</p>
 <h3>MD5 integrity check</h3>
<p>By default, Xdelta always verifies the MD5 checksum of the files it reconstructs. This prevents you from supplying an incorrect input during patch, which would result in corrupt output. Because of this feature, you can feel confident that patch has produced valid results. The --noverify option disables MD5 verification, but this is only recommended for performance testing.</p>
 <h3>Compressed patch format</h3>
<p>Xdelta uses a fairly simple encoding for its delta, then applies zlib compression to the result. You should not have to post-compress an Xdelta delta.</p>
 <h3>Delta</h3>
<p>The delta subcommand has the following synopsis:</p>
<p><b>xdelta</b> <i>delta</i> [ <i>option</i>... ] <i>fromfile</i> <i>tofile</i> <i>patchout</i></p>
<p>Computes a delta from <i>fromfile</i> to <i>tofile</i> and writes it to <i>patchout</i></p>
 <h3>Patch</h3>
<p>The patch subcommand has the following synopsis:</p>
<p><b>xdelta</b> <i>patch</i> [ <i>option</i>... ] <i>patchin</i> [ <i>fromfile</i> [ <i>tofile</i> ]]</p>
<p>Applies <i>patchin</i> to <i>fromfile</i> and produces a reconstructed version of <i>tofile.</i></p>
<p>If fromfile was omitted, Xdelta attempts to use the original fromfile name, which is stored in the delta. The from file must be identical to the one used to create the delta. If its length or MD5 checksum differs, patch will abort with an error message.</p>
<p>If tofile was omitted, Xdelta attempts to use the original tofile name, which is also stored in the delta. If the original tofile name already exists, a unique filename extension will be added to avoid destroying any existing data.</p>
 <h3>Info</h3>
<p>The info subcommand has the following synopsis:</p>
<p><b>xdelta</b> <i>info</i> <i>patchinfo</i></p>
<p>Prints information about <i>patchinfo</i> and the version it reconstructs, including file names, lengths, and MD5 checksums.</p>
 <h3>Options</h3>
<dl> 
<dt>-0..9</dt> 
<dd>Set the zlib compression level. Zero indicates no compression. Nine indicates maximum compression.  </dd> 
<dt>-h, --help</dt> 
<dd>Print a short help message and exit.  </dd> 
<dt>-q, --quiet</dt> 
<dd>Quiet. Surpresses several warning messages.  </dd> 
<dt>-v, --version</dt> 
<dd>Print the Xdelta version number and exit.  </dd> 
<dt>-V, --verbose</dt> 
<dd>Verbose. Prints a bit of extra information.  </dd> 
<dt>-n, --noverify</dt> 
<dd>No verify. Turns off MD5 checksum verification of the input and output files.  </dd> 
<dt>-mSIZE, --maxmem=SIZE</dt> 
<dd>Set an upper bound on the size of an in-memory page cache. For example, --maxmem=32M will use a 32 megabyte page cache.  </dd> 
<dt>-s=BLOCK_SIZE</dt> 
<dd>Set the block size, unless it was hard coded (20% speed improvement). Should be a power of 2.  </dd> 
<dt>-p, --pristine</dt> 
<dd>Disable the automatic decompression of gzipped inputs, to prevent unexpected differences in the re-compressed content.  </dd>
</dl> <h2>IDENTIFICATION</h2>
<p>Author: Joshua P. MacDonald, jmacd@cs.berkeley.edu <br/> Manual Page Revision: 1.5; Release Date: Fri, 29 Jun 2001 06:01:08 -0700. <br/> Copyright © 1997, 1998, 1999, 2000, 2001</p>
