---
title: "scramble(1)"
name: "scramble"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scramble/"
description: "scramble – Converts between the SAM, BAM and CRAM file formats."
---

<p><b>scramble</b> - Converts between the SAM, BAM and CRAM file formats.</p>
 <h2>SYNOPSIS</h2>
<pre><code>scramble [options] [input_file [output_file]]</code></pre><h2>DESCRIPTION</h2>
<p><b>scramble</b> converts between various next-gen sequencing alignment file formats, including SAM, BAM and CRAM. It can either act as a pipe reading stdin and writing to stdout, or on named files.</p>
<p>When operating as a pipe the input type defaults to SAM or BAM, requiring the <b>-I cram</b> option to indicate input is in CRAM format is appropriate. The output defaults to BAM, but can be adjusted by using the <b>-O</b> <i>format</i> option. When given filenames the file type is automatically chosen based on the filename suffix.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b> <i>format</i></dt> 
<dd>Selects the input format, where <i>format</i> is one of sam, bam or cram. Use this when reading via a pipe to avoid input bytes being consumed when attempting to detect if the input is in SAM or BAM format.  </dd> 
<dt><b>-O</b> <i>format</i></dt> 
<dd>Selects the output format, where <i>format</i> is one of sam, bam or cram.  </dd> 
<dt><b>-1</b> to <b>-9</b></dt> 
<dd>Sets the compression level from 1 (low compression, fast) to 9 (high compression, slow) when writing in BAM or CRAM format. This is only used during writing.  </dd> 
<dt><b>-0</b> or <b>-u</b></dt> 
<dd>Writes uncompressed data. In BAM this still uses BGZF containers, but with no internal compression. In CRAM it stores blocks in RAW format instead. The option has no effect on SAM output.  </dd> 
<dt><b>-j</b></dt> 
<dd>CRAM encoding only. Add bzip2 to the list of compression codes potentially used during CRAM creation.  </dd> 
<dt><b>-Z</b></dt> 
<dd>CRAM encoding only. Add lzma to the list of compression codes potentially used during CRAM creation. Given the slow compression speed of lzma, this may only be used where it gives a significant advantage over zlib or bzip2, but with higher compression levels (-7) this weighting is ignored as LZMA decompression speed is acceptable, albeit still slower than zlib.  </dd> 
<dt><b>-m</b></dt> 
<dd>CRAM decoding only. Generate MD:Z: and NM:I: auxiliary fields based on the reference-based compression.  </dd> 
<dt><b>-M</b></dt> 
<dd>CRAM encoding only. Forcibly pack sequences from multiple references into the same slice. Normally CRAM will start a new slice when changing from one reference to another, but will still automatically switch to multi-reference slices if the number of sequences per slice becomes too small.  </dd> 
<dt><b>-R</b> <i>range</i></dt> 
<dd>Currently for CRAM input only, but SAM/BAM support is pending. This indicates a reference sequence name and optionally a start and end location within that reference, using the syntax <i>ref_name</i> or <i>ref_name</i>:<i>start</i>-<i>end</i>. For efficient operation the CRAM file needs a .crai format index (built using the <b>cram_index</b> program).  </dd> 
<dt><b>-r</b> <i>ref.fa</i></dt> 
<dd>CRAM encoding only. Use this to specify the reference fasta file. Note that if the input SAM or BAM file a <i>file:</i> or local file system based URI specified in the @SQ headers then this option may not be necessary.  </dd> 
<dt><b>-s</b> <i>number</i></dt> 
<dd>CRAM encoding only. Specifies the number of sequecnes per slice. Defaults to 10000.  </dd> 
<dt><b>-S</b> <i>number</i></dt> 
<dd>CRAM encoding only. Specifies the number of slices per container. Defaults to 1.  </dd> 
<dt><b>-t</b></dt> 
<dd>BAM and CRAM only. Specifies the number of compression or decompression threads, adaptively shared between both encoding and decoding. Defaults to 1 (no threading).  </dd> 
<dt><b>-V</b> <i>version_string</i></dt> 
<dd>CRAM encoding only. Sets the CRAM file format version. Supported values are &quot;2.0&quot;, &quot;2.1&quot; and &quot;3.0&quot;.  </dd> 
<dt><b>-e</b></dt> 
<dd>CRAM encoding only. Embed snippets of the reference sequence in every slice. This means the files can be decoded without needing to specify the reference fasta file.  </dd> 
<dt><b>-E</b></dt> 
<dd>CRAM encoding only. Embed snippets of the consensus sequence in every slice. This operates as per the -e option, but the consensus is generated from the aligned data. This does not therefore require a reference to be known during encode (although it is still a mandatory part of the specification that the SQ SAM headers have an M5 field). It also means the files can be decoded without needing to specify the reference fasta file.  </dd> 
<dt><b>-x</b></dt> 
<dd>CRAM encoding only. Omit reference based compression and instead store details of every base verbatim.  </dd> 
<dt><b>-B</b></dt> 
<dd>Experimental, encoding only. When storing quality values, bin into 8 discrete values (plus 0), as typically used by modern Illumina instruments. (Note that the bins may not be precisely the same ranges.)  </dd> 
<dt><b>-!</b></dt> 
<dd>CRAM v3.0 and above decoding only. Do not check CRCs. This option should only be used when attempting to recover from a data corruption.  </dd> 
<dt><b>-q</b></dt> 
<dd>Do not append @PG header lines with the scramble program name and arguments.  </dd> 
<dt><b>-X</b> <i>mode</i></dt> 
<dd>Encode CRAM using a set of predefined parameters defined by mode. This are one of fast, normal / default, small or archive.</dd>
</dl> <dl> 
<dt><b>fast</b> (param: -1 -s 1000)</dt> 
<dd>Lightweight compression for speed and small slice size for quick fine-grained random access.</dd> 
<dt><b>normal</b> (param: none)</dt> 
<dd>Default mode. This is the same as not specifying <b>-X</b>. For version 3.1 onwards this enables the name tokeniser (&quot;-T&quot;).</dd> 
<dt><b>small</b> (param v3.0: -j -s 25000, param v3.1 or v4: -Tf -s 25000)</dt> 
<dd>Optimise for smaller files, with larger slices.</dd> 
<dt><b>archive</b> (param v3.0: -j -s 100000, param v3.1 or v4: -Tfa -s 100000)</dt> 
<dd>Optimised for smallest files, intended for data archival. This uses a large slice size and will have poorer random access. At level 7 onwards this also enables lzma compression if compiled in (&quot;-Z&quot;).</dd>
</dl> 
<dl> 
<dt><b>-d</b> <i>tag-list</i></dt> 
<dd>Discard all auxiliary tags except those listed in <i>tag-list</i>. The list is comma separated and contains the two letter tag codes specified as-is or with simplified regular expressions. Character classes such as &quot;[A-W]&quot; are permitted, but not with the negation code &quot;^&quot;. Also &quot;.&quot; is a synonym for any legal tag character. Hence &quot;[A-Z][A-Z0-9]&quot; represents all tag types belonging to the official namespace. <p>The option may be specified more than once, but it cannot be mixed with <b>-D</b>.</p>  </dd> 
<dt><b>-D</b> <i>tag-list</i></dt> 
<dd>Discard auxiliary tags listed in <i>tag-list</i>, keeping everything else. The list is comma separated and contains only the two letter tag codes. As with <b>-d</b> tag-list can be specified using a simplified regular expression. This means <b>-D ..</b> removes all auxiliary tags. <p>The option may be specified more than once, but it cannot be mixed with <b>-d</b>.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert a BAM file from stdin to CRAM on stdout, using reference MT.fa.</p>

<pre>    <i>some_command</i> | scramble -I bam -O cram -r MT.fa | <i>some_command</i></pre>

<p>The default CRAM output format is version 3.0. The command below enables the experimental newer compression codecs (NB: do not use this in production) using the &quot;small&quot; profile, while also removing all tag types reserved for local/private use. (Also consider <b>-d</b> <b>[A-Z][A-Z0-9]</b> instead of the <b>-D</b> arguments.)</p>

<pre>    scramble -V 3.1 -X small -D [a-zXYZ]. -D.[a-z] in.cram out.cram</pre>
 <h2>AUTHOR</h2>
<p>James Bonfield, Wellcome Trust Sanger Institute</p>
