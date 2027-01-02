---
title: "asn2ff(1)"
name: "asn2ff"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2ff/"
description: "asn2ff – convert ASN.1 biological data to a flat format (old version)"
---

<p>asn2ff – convert ASN.1 biological data to a flat format (old version)</p> <h2>SYNOPSIS</h2>
<pre><code>asn2ff [-] [-A X] [-B X] [-C] [-G] [-L F] [-M] [-R] [-V F] [-a filename] [-b] [-d] [-e] [-f b/p/e/s/x/z] [-g] [-h F] [-k F] [-l filename] [-m r/d/s/c/k/l/e/p] [-n F] [-o filename] [-p F] [-q] [-r filename] [-s] [-t] [-v F] [-w] [-y] [-z]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2ff</b> converts descriptions of biological sequences from NCBI's ASN.1 format to one of several flat-file formats. This program is built around a deprecated interface; please use <b>asn2gb(1) instead.</b></p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b> <i>X</i></dt> 
<dd>Show region starting at <i>X</i> (default is 0)</dd> 
<dt><b>-B</b> <i>X</i></dt> 
<dd>Show region ending at <i>X</i> (default is last position)</dd> 
<dt><b>-C</b></dt> 
<dd>Show Bankit comments</dd> 
<dt><b>-G</b></dt> 
<dd>Output is one top bioseq only in genome view</dd> 
<dt><b>-L F</b></dt> 
<dd>Use old (pre-Genbank 127.0) LOCUS line format</dd> 
<dt><b>-M</b></dt> 
<dd>Output is map bioseqs only</dd> 
<dt><b>-R</b></dt> 
<dd>For GenBank Release</dd> 
<dt><b>-V F</b></dt> 
<dd>Don't use VERSION</dd> 
<dt><b>-a</b> <i>filename</i></dt> 
<dd>Filename for ASN.1 input (default is stdin)</dd> 
<dt><b>-b</b></dt> 
<dd>Input asnfile in binary mode</dd> 
<dt><b>-d</b></dt> 
<dd>Use SeqMgr indexing</dd> 
<dt><b>-e</b></dt> 
<dd>Input is a Seq-entry</dd> 
<dt><b>-f</b> <i>b/p/e/s/x/z</i></dt> 
<dd>Output Format:</dd>
</dl> <dl> 
<dt>b</dt> 
<dd>GenBank (default)</dd> 
<dt>p</dt> 
<dd>GenPept</dd> 
<dt>e</dt> 
<dd>EMBL</dd> 
<dt>s</dt> 
<dd>PseudoEMBL</dd> 
<dt>x</dt> 
<dd>GenBankSelect</dd> 
<dt>z</dt> 
<dd>EMBLPEPT</dd>
</dl> <dl> 
<dt><b>-g</b></dt> 
<dd>Show gi numbers</dd> 
<dt><b>-h F</b></dt> 
<dd>Hide sequence</dd> 
<dt><b>-k F</b></dt> 
<dd>Don't use complex sets (phy-set,mut-set, pop-set)</dd> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Log errors to <i>filename</i></dd> 
<dt><b>-m</b> <i>r/d/s/c/k/l/e/p</i></dt> 
<dd>Output mode:</dd>
</dl> <dl> 
<dt>r</dt> 
<dd>release (default)</dd> 
<dt>d</dt> 
<dd>dump</dd> 
<dt>s</dt> 
<dd>Sequin</dd> 
<dt>c</dt> 
<dd>Chromoscope</dd> 
<dt>k</dt> 
<dd>dir-sub-debug</dd> 
<dt>l</dt> 
<dd>dir-sub</dd> 
<dt>e</dt> 
<dd>revise</dd> 
<dt>p</dt> 
<dd>partial report</dd>
</dl> <dl> 
<dt><b>-n F</b></dt> 
<dd>Strict gene_binding</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output Filename (default is stdout)</dd> 
<dt><b>-p F</b></dt> 
<dd>Omit new gene features</dd> 
<dt><b>-q</b></dt> 
<dd>Output is one top bioseq only</dd> 
<dt><b>-r</b> <i>filename</i></dt> 
<dd>Output error logfile (default is stderr)</dd> 
<dt><b>-s</b></dt> 
<dd>Input is a Seq-submit</dd> 
<dt><b>-t</b></dt> 
<dd>Show verbose message text</dd> 
<dt><b>-v F</b></dt> 
<dd>Suppress error messages</dd> 
<dt><b>-w</b></dt> 
<dd>Use HTML output format</dd> 
<dt><b>-y</b></dt> 
<dd>Print help format only</dd> 
<dt><b>-z</b></dt> 
<dd>New algorithm for orgnames</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2all</b>(1), <b>asn2asn</b>(1), <b>asn2fsa</b>(1), <b>asn2gb</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1).</p>
