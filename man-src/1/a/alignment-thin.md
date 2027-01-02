---
title: "alignment-thin(1)"
name: "alignment-thin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-thin/"
description: "alignment-thin – Remove sequences or columns from an alignment."
---

<p><b>alignment-thin</b> - Remove sequences or columns from an alignment.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-thin alignment-file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Remove sequences or columns from an alignment.</p> <h2>GENERAL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>SEQUENCE FILTERING OPTIONS:</h2>
<dl> 
<dt><b>-p</b> <i>arg</i>, <b>–protect</b> <i>arg</i></dt> 
<dd>Sequences that cannot be removed (comma-separated).</dd> 
<dt><b>-k</b> <i>arg</i>, <b>–keep</b> <i>arg</i></dt> 
<dd>Remove sequences not in comma-separated list <i>arg</i>.</dd> 
<dt><b>-r</b> <i>arg</i>, <b>–remove</b> <i>arg</i></dt> 
<dd>Remove sequences in comma-separated list <i>arg</i>.</dd> 
<dt><b>-l</b> <i>arg</i>, <b>–longer-than</b> <i>arg</i></dt> 
<dd>Remove sequences not longer than <i>arg</i>.</dd> 
<dt><b>-s</b> <i>arg</i>, <b>–shorter-than</b> <i>arg</i></dt> 
<dd>Remove sequences not shorter than <i>arg</i>.</dd> 
<dt><b>-c</b> <i>arg</i>, <b>–cutoff</b> <i>arg</i></dt> 
<dd>Remove similar sequences with #mismatches &lt; cutoff.</dd> 
<dt><b>-d</b> <i>arg</i>, <b>–down-to</b> <i>arg</i></dt> 
<dd>Remove similar sequences down to <i>arg</i> sequences.</dd> 
<dt><b>–remove-gappy</b> <i>arg</i></dt> 
<dd>Remove <i>arg</i> outlier sequences – defined as sequences that are missing too many conserved sites.</dd> 
<dt><b>–conserved</b> <i>arg</i> (=0.75)</dt> 
<dd>Fraction of sequences that must contain a letter for it to be considered conserved.</dd>
</dl> <h2>COLUMN FILTERING OPTIONS:</h2>
<dl> 
<dt><b>-K</b> <i>arg</i>, <b>–keep-columns</b> <i>arg</i></dt> 
<dd>Keep columns from this sequence</dd> 
<dt><b>-m</b> <i>arg</i>, <b>–min-letters</b> <i>arg</i></dt> 
<dd>Remove columns with fewer than <i>arg</i> letters.</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–remove-unique</b> <i>arg</i></dt> 
<dd>Remove insertions in a single sequence if longer than <i>arg</i> letters</dd> 
<dt><b>-e</b>, <b>–erase-empty-columns</b></dt> 
<dd>Remove columns with no characters (all gaps).</dd>
</dl> <h2>OUTPUT OPTIONS:</h2>
<dl> 
<dt><b>-S</b>, <b>–sort</b></dt> 
<dd>Sort partially ordered columns to group similar gaps.</dd> 
<dt><b>-L</b>, <b>–show-lengths</b></dt> 
<dd>Just print out sequence lengths.</dd> 
<dt><b>-N</b>, <b>–show-names</b></dt> 
<dd>Just print out sequence lengths.</dd> 
<dt><b>-F</b> <i>arg</i>, <b>–find-dups</b> <i>arg</i></dt> 
<dd>For each sequence, find the closest other sequence.</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Remove columns without a minimum number of letters:</p>
<dl> 
 
<dd> <pre>% alignment-thin --min-letters=5 file.fasta &gt; file-thinned.fasta
    </pre> </dd>
</dl>
<p>Remove sequences by name:</p>
<dl> 
 
<dd> <pre>% alignment-thin --remove=seq1,seq2 file.fasta &gt; file2.fasta
    </pre> </dd> 
 
<dd> <pre>% alignment-thin --keep=seq1,seq2   file.fasta &gt; file2.fasta
    </pre> </dd>
</dl>
<p>Remove short sequences:</p>
<dl> 
 
<dd> <pre>% alignment-thin --longer-than=250 file.fasta &gt; file-long.fasta
    </pre> </dd>
</dl>
<p>Remove similar sequences with &lt;= 5 differences from the closest other sequence:</p>
<dl> 
 
<dd> <pre>% alignment-thin --cutoff=5 file.fasta &gt; more-than-5-differences.fasta
    </pre> </dd>
</dl>
<p>Remove similar sequences until we have the right number of sequences:</p>
<dl> 
 
<dd> <pre>% alignment-thin --down-to=30 file.fasta &gt; file-30taxa.fasta
    </pre> </dd>
</dl>
<p>Remove dissimilar sequences that are missing conserved columns:</p>
<dl> 
 
<dd> <pre>% alignment-thin --remove-gappy=10 file.fasta &gt; file2.fasta
    </pre> </dd>
</dl>
<p>Protect some sequences from being removed:</p>
<dl> 
 
<dd> <pre>% alignment-thin --down-to=30 file.fasta --protect=seq1,seq2 &gt; file2.fasta
    </pre> </dd> 
 
<dd> <pre>% alignment-thin --down-to=30 file.fasta --protect=@filename &gt; file2.fasta
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
