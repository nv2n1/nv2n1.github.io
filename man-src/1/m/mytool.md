---
title: "mytool(1)"
name: "mytool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mytool/"
description: "mytool – manipulate map files for yudit, uniconv and uniprint"
---

<p>mytool – manipulate map files for yudit, uniconv and uniprint</p> <h2>SYNOPSIS</h2>
<pre><code>mytool [ -info ] [ -test ] [ -showkeys ] [ -decode ] [ -encode ] [ -strip ] [ -benchmark ] [ -name new-name ] [ -comment new-comment ] [ -type new-type ] [ -write output-file ] [ -my input-file ] [ -mys input-file ] [ -rmys input-file ] [ -kmap input-file ] [ -rkmap input-file ] [ -uni:l,u input-file [ -8 ] [ -high ] [ -low ] [ -runi:l,u input-file [ -8 ] [ -high ] [ -low ] ] [ -convert out-file-format ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mytool</b> is a <b>my</b> map file manipulation program in the yudit distribution. It can generates so-called binary nbit ( <b>my</b> ) map file that can map any sequences of bytes into any sequences of bytes. These sequences of bytes can be grouped into 1,2,4 and 8 bytes long words. The input sequence length may be different from the matched sequence length. 'i / 'n -&gt; 'b specifies that the word 'in' produces 'b' but only the 'i is consumed from the input buffer.</p>
<p>It can also generate a so-called <b>binary umap</b> file, that maps 8 or 16 bit single words into 16 bit single words and it contains the reverse map too.</p>
<p>It can also disassemble the input map and produce a <b>mys</b> source file.</p>
<p>The input can be a binary umap file, a <b>my</b> file, <b>mys</b> file a <b>uni</b> and a kmap file for yudit. It is recommended that all kmap files use the new <b>mys</b> format because it gives more freedom to define the mapping.</p>
<p>The yudit distribution has a simple document <b>yudit/doc/my.doc</b> on the binary map formats, and a source file example file <b>yudit/mytool/my/example.mys</b> please refer to this for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-info </b></dt> 
<dd>prints out a small information on the current map.</dd> 
<dt><b>-test </b></dt> 
<dd>lets you test the map interactively.</dd> 
<dt><b>-showkeys </b></dt> 
<dd>show all the keys in the map file.</dd> 
<dt><b>-encode </b></dt> 
<dd>builds a state machine in the encoding part of the map file. The resulting map file can be written to disk with the <b>-write</b> option The resulting <b>my</b> files can contain state machines to speed-up conversion. A state machine based <b>my</b> file can manifest 10%-70% performance improvement, so it may be desirable for encoding <b>fontmaps.</b> For <b>fontmaps</b> the <b>bumap</b> format might be better suited where only one character and not a sequence of characters need to be mapped.</dd> 
<dt><b>-decode </b></dt> 
<dd>builds a state machine in the decoding part of the map file.</dd> 
<dt><b>-strip </b></dt> 
<dd>strips off the state machines from the map files. The <b>-write</b> option can be used to save the new map file.</dd> 
<dt><b>-benchmark </b></dt> 
<dd>option performs a simple benchmark test on the map file, to compare speed of simple, state machine based and binary map based map files.</dd> 
<dt><b>-nocomment </b></dt> 
<dd>option strips all comments from an input source file of format <b>mys kmap uni.</b> It does not strip comments from a binary file.</dd> 
<dt><b>-name </b><i>new-name</i></dt> 
<dd>assigns a name to the map file.</dd> 
<dt><b>-comment </b><i>new-comment</i></dt> 
<dd>assigns a comment to the map file.  </dd> 
<dt><b>-type </b><i>new-type</i></dt> 
<dd>assigns a map file a distinctive type, that can be <b>kmap</b> or <b>fontmap</b> but it is only informative. Keymaps can be used as fontmaps and vice versa.</dd> 
<dt><b>-write </b><i>output-file</i></dt> 
<dd>writes the data into an output file. <b>mytool</b> never modifies the original file. All modifications should be explicitly saved with the this option. Never specify the same file for input and output.</dd> 
<dt><b>-my </b><i>input-file</i></dt> 
<dd>load a binary map file. Only one of this option can be specified.</dd> 
<dt><b>-mys </b><i>input-source-file</i></dt> 
<dd>load a source file.</dd> 
<dt><b>-rmys </b><i>input-source-file</i></dt> 
<dd>load a source file and reverse it - make encoding from decoding and vice versa.  </dd> 
<dt><b>-kmap </b><i>input-source-file</i></dt> 
<dd>load a source file in kmap format.</dd> 
<dt><b>-rkmap </b><i>input-source-file</i></dt> 
<dd>load a source file and reverse it - make encoding from decoding and vice versa.  </dd> 
<dt><b>-uni:l,u </b><i>input-source-file</i></dt> 
<dd>load a source file in Unicode Consortium format. This format has the local code in column l, and unicode in column u. The numbering of columns start from 0.</dd> 
<dt><b>-runi:l,u </b><i>input-source-file</i></dt> 
<dd>load a source file in Unicode Consortium format and reverses it. Make encoding from decoding and vice versa.  </dd> 
<dt><b>-8 </b></dt> 
<dd>option can be used with the <b>-uni </b> or <b>-runi </b> options. It specifies that the input is 8 bit and not 16 bit.</dd> 
<dt><b>-high</b></dt> 
<dd>option can be used with the <b>-uni </b> or <b>-runi </b> options. It specifies that the key should be or'ed with 0x8080.</dd> 
<dt><b>-low</b></dt> 
<dd>option can be used with the <b>-uni </b> or <b>-runi </b> options. It specifies that the key should be and'ed with 0x7f7f.  </dd> 
<dt><b>-convert </b><i>output-file-format</i></dt> 
<dd>converts the map file to a format. It is useful only when combined with <b>-write </b> option. The possible formats are <b>my </b><i>-binary, </i><b>mys </b><i>-source, </i><b>myc </b><i>-my-c-source, </i><b>umap -umap-c-source, </b><i>bumap </i><b>-binary-umap</b> formats. For maps where only a single 8 or 16 bit local code should be converted into 16 bit unicode and vice versa, the umap file formats are recommended. The c-source files are provided so that you can inlucde a full map into the c program.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>mytool</b> prints out an error message and exits with a non-zero status on error. If there is no error the exit status is zero.</p> <h2>SEE ALSO</h2>
<p>uniconv</p> <h2>AUTHOR</h2>
<p>This program was written by gsinai@iname.com (Gaspar Sinai).</p>
<p>Tokyo, 03 January, 2000.</p>
