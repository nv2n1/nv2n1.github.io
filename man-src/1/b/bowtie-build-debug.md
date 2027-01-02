---
title: "bowtie-build-debug(1)"
name: "bowtie-build-debug"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bowtie-build-debug/"
description: "bowtie-build – building a colorspace index for bowtie"
---

<p>bowtie-build – building a colorspace index for bowtie</p> <h2>SYNOPSIS</h2>
<pre><code>bowtie-build [options]* &lt;reference_in&gt; &lt;ebwt_outfile_base&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>reference_in</dt> 
<dd>comma-separated list of files with ref sequences</dd> 
<dt>ebwt_outfile_base</dt> 
<dd>write Ebwt data to files with this dir/basename</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>reference files are Fasta (default)</dd> 
<dt><b>-c</b></dt> 
<dd>reference sequences given on cmd line (as &lt;seq_in&gt;)</dd> 
<dt><b>--large-index</b></dt> 
<dd>force generated index to be 'large', even if ref has fewer than 4 billion nucleotides</dd> 
<dt><b>-a</b>/--noauto</dt> 
<dd>disable automatic <b>-p</b>/--bmax/--dcv memory-fitting</dd> 
<dt><b>-p</b>/--packed</dt> 
<dd>use packed strings internally; slower, uses less mem</dd> 
<dt><b>--bmax</b> &lt;int&gt;</dt> 
<dd>max bucket sz for blockwise suffix-array builder</dd> 
<dt><b>--bmaxdivn</b> &lt;int&gt;</dt> 
<dd>max bucket sz as divisor of ref len (default: 4)</dd> 
<dt><b>--dcv</b> &lt;int&gt;</dt> 
<dd>diff-cover period for blockwise (default: 1024)</dd> 
<dt><b>--nodc</b></dt> 
<dd>disable diff-cover (algorithm becomes quadratic)</dd> 
<dt><b>-r</b>/--noref</dt> 
<dd>don't build .3/.4.ebwt (packed reference) portion</dd> 
<dt><b>-3</b>/--justref</dt> 
<dd>just build .3/.4.ebwt (packed reference) portion</dd> 
<dt><b>-o</b>/--offrate &lt;int&gt;</dt> 
<dd>SA is sampled every 2^offRate BWT chars (default: 5)</dd> 
<dt><b>-t</b>/--ftabchars &lt;int&gt;</dt> 
<dd># of chars consumed in initial lookup (default: 10)</dd> 
<dt><b>--threads</b> &lt;int&gt;</dt> 
<dd># of threads</dd> 
<dt><b>--ntoa</b></dt> 
<dd>convert Ns in reference to As</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator</dd> 
<dt><b>-q</b>/--quiet</dt> 
<dd>verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--usage</b></dt> 
<dd>print this usage message</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd>
</dl>
<p>64-bit Built on Debian-reproducible Tue, 09 Dec 2025 23:19:38 +0000 Compiler: gcc version 15.2.0 Options: <b>-O3</b> <b>-Wl</b>,--hash-style=both <b>-Wdate-time</b> <b>-D_FORTIFY_SOURCE</b>=<i>3</i> <b>-g</b> <b>-O2</b> <b>-Werror</b>=<i>implicit-function-declaration</i> <b>-fno-omit-frame-pointer</b> <b>-mno-omit-leaf-frame-pointer</b> <b>-ffile-prefix-map=</b>.=. <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-fstack-protector-strong</b> <b>-fstack-clash-protection</b> <b>-Wformat</b> <b>-Werror</b>=<i>format-security</i> <b>-mbranch-protection</b>=<i>standard</i> <b>-fdebug-prefix-map=</b>.=/usr/src/bowtie-1.3.1-3build1 <b>-g</b> <b>-O2</b> <b>-fno-omit-frame-pointer</b> <b>-mno-omit-leaf-frame-pointer</b> <b>-ffile-prefix-map=</b>.=. <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-fstack-protector-strong</b> <b>-fstack-clash-protection</b> <b>-Wformat</b> <b>-Werror</b>=<i>format-security</i> <b>-mbranch-protection</b>=<i>standard</i> <b>-fdebug-prefix-map=</b>.=/usr/src/bowtie-1.3.1-3build1 <b>-std</b>=<i>c</i>++03 <b>-Wl</b>,-Bsymbolic-functions <b>-Wl</b>,--package-metadata={%22type%22:%22deb%22%2C%22os%22:%22ubuntu%22%2C%22name%22:%22bowtie%22%2C%22version%22:%221.3.1-3build1%22%2C%22architecture%22:%22arm64%22} <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-Wl</b>,-z,relro <b>-Wl</b>,-z,now Sizeof {int, long, long long, void*, size_t, off_t}: {4, 8, 8, 8, 8, 8}</p>
