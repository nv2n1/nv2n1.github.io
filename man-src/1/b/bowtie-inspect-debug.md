---
title: "bowtie-inspect-debug(1)"
name: "bowtie-inspect-debug"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bowtie-inspect-debug/"
description: "bowtie-inspect – extracts information from a bowtie index"
---

<p>bowtie-inspect – extracts information from a bowtie index</p> <h2>SYNOPSIS</h2>
<pre><code>bowtie-inspect [options]* &lt;ebwt_base&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>&lt;ebwt_base&gt;</dt> 
<dd>ebwt filename minus trailing .1.ebwt/.2.ebwt</dd>
<dd>By default, prints FASTA records of the indexed nucleotide sequences to standard out. With <b>-n</b>, just prints names. With <b>-s</b>, just prints a summary of the index parameters and sequences. With <b>-e</b>, preserves colors if applicable.</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--large-index</b></dt> 
<dd>force inspection of the 'large' index, even if a 'small' one is present.</dd> 
<dt><b>-a</b>/--across &lt;int&gt;</dt> 
<dd>Number of characters across in FASTA output (default: 60)</dd> 
<dt><b>-n</b>/--names</dt> 
<dd>Print reference sequence names only</dd> 
<dt><b>-s</b>/--summary</dt> 
<dd>Print summary incl. ref names, lengths, index properties</dd> 
<dt><b>-e</b>/--ebwt-ref</dt> 
<dd>Reconstruct reference from ebwt (slow, preserves colors)</dd> 
<dt><b>-v</b>/--verbose</dt> 
<dd>Verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--help</b></dt> 
<dd>print this usage message</dd>
</dl>
<p>64-bit Built on Debian-reproducible Tue, 09 Dec 2025 23:19:38 +0000 Compiler: gcc version 15.2.0 Options: <b>-O3</b> <b>-Wl</b>,--hash-style=both <b>-Wdate-time</b> <b>-D_FORTIFY_SOURCE</b>=<i>3</i> <b>-g</b> <b>-O2</b> <b>-Werror</b>=<i>implicit-function-declaration</i> <b>-fno-omit-frame-pointer</b> <b>-mno-omit-leaf-frame-pointer</b> <b>-ffile-prefix-map=</b>.=. <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-fstack-protector-strong</b> <b>-fstack-clash-protection</b> <b>-Wformat</b> <b>-Werror</b>=<i>format-security</i> <b>-mbranch-protection</b>=<i>standard</i> <b>-fdebug-prefix-map=</b>.=/usr/src/bowtie-1.3.1-3build1 <b>-g</b> <b>-O2</b> <b>-fno-omit-frame-pointer</b> <b>-mno-omit-leaf-frame-pointer</b> <b>-ffile-prefix-map=</b>.=. <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-fstack-protector-strong</b> <b>-fstack-clash-protection</b> <b>-Wformat</b> <b>-Werror</b>=<i>format-security</i> <b>-mbranch-protection</b>=<i>standard</i> <b>-fdebug-prefix-map=</b>.=/usr/src/bowtie-1.3.1-3build1 <b>-std</b>=<i>c</i>++03 <b>-Wl</b>,-Bsymbolic-functions <b>-Wl</b>,--package-metadata={%22type%22:%22deb%22%2C%22os%22:%22ubuntu%22%2C%22name%22:%22bowtie%22%2C%22version%22:%221.3.1-3build1%22%2C%22architecture%22:%22arm64%22} <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-Wl</b>,-z,relro <b>-Wl</b>,-z,now Sizeof {int, long, long long, void*, size_t, off_t}: {4, 8, 8, 8, 8, 8}</p>
