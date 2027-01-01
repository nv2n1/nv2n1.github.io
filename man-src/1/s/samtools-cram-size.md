---
title: "samtools-cram-size(1)"
name: "samtools-cram-size"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-cram-size/"
description: "samtools-cram-size – list a break down of data types in a CRAM file"
---

<p>samtools-cram-size – list a break down of data types in a CRAM file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools cram-size [-ve] [-o file] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Produces a summary of CRAM block Content ID numbers and their associated Data Series stored within them. Optionally a more detailed breakdown of how each data series is encoded per container may also be listed using the <b>-e</b> or <b>--encodings</b> option.</p>
<p>CRAM permits mixing multiple Data Series into a single block. In this case it is not possible to tell the relative proportion that the Data Series consume within that block. CRAM also permits different encodings and block Content ID assignment per container, although this would be highly unusual. Htslib will always assign the same Data Series to a block with a consistent Content ID, although the CRAM Encoding may change.</p>
<p>Each CRAM block has a compression method. These may not be consistent between successive blocks with the same Content ID. Htslib learns which compression methods work, so a single Content ID may have multiple compression methods associated with it. The methods utilised are listed per line with a single character code, although the size breakdown per method and a more verbose description can be shown using the <b>-v</b> option. The compression codecs used in CRAM may have a variety of parameters, such as compression levels, inbuilt transformations, and choices of entropy encoding. An attempt is made to distinguish between these different method parameterisations.</p>
<p>The compression methods and their short and long (verbose) name are below:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Short</td> <td>Long</td> <td>Description</td> </tr> <tr> <td>g</td> <td>gzip</td> <td>Gzip</td> </tr> <tr> <td>_</td> <td>gzip-min</td> <td>Gzip -1</td> </tr> <tr> <td>G</td> <td>gzip-max</td> <td>Gzip -9</td> </tr> <tr> <td>b</td> <td>bzip2</td> <td>Bzip2</td> </tr> <tr> <td>b</td> <td>bzip2-1 to bzip2-8</td> <td>Explicit bzip2 compression levels</td> </tr> <tr> <td>B</td> <td>bzip2-9</td> <td>Bzip2 -9</td> </tr> <tr> <td>l</td> <td>lzma</td> <td>LZMA</td> </tr> <tr> <td>r</td> <td>r4x8-o0</td> <td>rANS 4x8 Order-0</td> </tr> <tr> <td>R</td> <td>r4x8-o1</td> <td>rANS 4x8 Order-1</td> </tr> <tr> <td>0</td> <td>r4x16-o0</td> <td>rANS 4x16 Order-0</td> </tr> <tr> <td>0</td> <td>r4x16-o0R</td> <td>rANS 4x16 Order-0 with RLE</td> </tr> <tr> <td>0</td> <td>r4x16-o0P</td> <td>rANS 4x16 Order-0 with PACK</td> </tr> <tr> <td>0</td> <td>r4x16-o0PR</td> <td>rANS 4x16 Order-0 with PACK and RLE</td> </tr> <tr> <td>1</td> <td>r4x16-o1</td> <td>rANS 4x16 Order-1</td> </tr> <tr> <td>1</td> <td>r4x16-o1R</td> <td>rANS 4x16 Order-1 with RLE</td> </tr> <tr> <td>1</td> <td>r4x16-o1P</td> <td>rANS 4x16 Order-1 with PACK</td> </tr> <tr> <td>1</td> <td>r4x16-o1PR</td> <td>rANS 4x16 Order-1 with PACK and RLE</td> </tr> <tr> <td>4</td> <td>r32x16-o0</td> <td>rANS 32x16 Order-0</td> </tr> <tr> <td>4</td> <td>r32x16-o0R</td> <td>rANS 32x16 Order-0 with RLE</td> </tr> <tr> <td>4</td> <td>r32x16-o0P</td> <td>rANS 32x16 Order-0 with PACK</td> </tr> <tr> <td>4</td> <td>r32x16-o0PR</td> <td>rANS 32x16 Order-0 with PACK and RLE</td> </tr> <tr> <td>5</td> <td>r32x16-o1</td> <td>rANS 32x16 Order-1</td> </tr> <tr> <td>5</td> <td>r32x16-o1R</td> <td>rANS 32x16 Order-1 with RLE</td> </tr> <tr> <td>5</td> <td>r32x16-o1P</td> <td>rANS 32x16 Order-1 with PACK</td> </tr> <tr> <td>5</td> <td>r32x16-o1PR</td> <td>rANS 32x16 Order-1 with PACK and RLE</td> </tr> <tr> <td>8</td> <td>rNx16-xo0</td> <td>rANS Nx16 STRIPED mode</td> </tr> <tr> <td>2</td> <td>rNx16-cat</td> <td>rANS Nx16 CAT mode</td> </tr> <tr> <td>a</td> <td>arith-o0</td> <td>Arithmetic coding Order-0</td> </tr> <tr> <td>a</td> <td>arith-o0R</td> <td>Arithmetic coding Order-0 with RLE</td> </tr> <tr> <td>a</td> <td>arith-o0P</td> <td>Arithmetic coding Order-0 with PACK</td> </tr> <tr> <td>a</td> <td>arith-o0PR</td> <td>Arithmetic coding Order-0 with PACK and RLE</td> </tr> <tr> <td>A</td> <td>arith-o1</td> <td>Arithmetic coding Order-1</td> </tr> <tr> <td>A</td> <td>arith-o1R</td> <td>Arithmetic coding Order-1 with RLE</td> </tr> <tr> <td>A</td> <td>arith-o1P</td> <td>Arithmetic coding Order-1 with PACK</td> </tr> <tr> <td>A</td> <td>arith-o1PR</td> <td>Arithmetic coding Order-1 with PACK and RLE</td> </tr> <tr> <td>a</td> <td>arith-xo0</td> <td>Arithmetic coding STRIPED mode</td> </tr> <tr> <td>a</td> <td>arith-cat</td> <td>Arithmetic coding CAT mode</td> </tr> <tr> <td>f</td> <td>fqzcomp</td> <td>FQZComp quality codec</td> </tr> <tr> <td>n</td> <td>tok3-rans</td> <td>Name tokeniser with rANS encoding</td> </tr> <tr> <td>n</td> <td>tok3-arith</td> <td>Name tokeniser with Arithmetic encoding</td> </tr>
</table>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Output size information to <i>FILE</i>.  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. This shows one line per combination of Content ID and compression method.  </dd> 
<dt><b>-e, --encodings</b></dt> 
<dd>CRAM uses an Encoding, which describes how the data is serialised into a data block. This is distinct from the CRAM compression method, which is then applied to the block post-encoding. The encoding methods are stored per CRAM Container. <p>This option list CRAM record encoding map and tag encoding map. This shows the data series, the associated CRAM encoding method, such as HUFFMAN, BETA or EXTERNAL, and any parameters associated with that encoding. The output may be large as this is information per container rather than a single set of summary statistics at the end of processing.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>-</dt> 
<dd>The basic summary of block Content ID sizes for a CRAM file: <br/> <pre>$ samtools cram-size in.cram
#   Content_ID  Uncomp.size    Comp.size   Ratio Method  Data_series
BLOCK     CORE            0            0 100.00% .      
BLOCK       11    394734019     51023626  12.93% g       RN
BLOCK       12   1504781763     99158495   6.59% R       QS
BLOCK       13       330065        84195  25.51% _r.g    IN
BLOCK       14     26625602      6803930  25.55% Rrg     SC
...
    </pre>   </dd> 
<dt>-</dt> 
<dd>Show the same file above with verbose mode. Here we see the distinct compression methods which have been used per block Content ID. <br/> <pre>$ samtools cram-size -v in.cram
#   Content_ID  Uncomp.size    Comp.size   Ratio Method      Data_series
BLOCK     CORE            0            0 100.00% raw        
BLOCK       11    394734019     51023626  12.93% gzip        RN
BLOCK       12   1504781763     99158495   6.59% r4x8-o1     QS
BLOCK       13       275033        64343  23.39% gzip-min    IN
BLOCK       13        43327        15412  35.57% r4x8-o0     IN
BLOCK       13         2452         2452 100.00% raw         IN
BLOCK       13         9253         1988  21.49% gzip        IN
BLOCK       14     23106404      5903351  25.55% r4x8-o1     SC
BLOCK       14      1951616       513722  26.32% r4x8-o0     SC
BLOCK       14      1567582       386857  24.68% gzip        SC
...
    </pre>   </dd> 
<dt>-</dt> 
<dd>List encoding methods per CRAM Data Series. The two letter series are the standard CRAM Data Series and the three letter ones are the optional auxiliary tags with the tag name and type combined.  <pre>$ samtools cram-size -e in.cram
Container encodings
    RN      BYTE_ARRAY_STOP(stop=0,id=11)
    QS      EXTERNAL(id=12)
    IN      BYTE_ARRAY_STOP(stop=0,id=13)
    SC      BYTE_ARRAY_STOP(stop=0,id=14)
    BB      BYTE_ARRAY_LEN(len_codec={EXTERNAL(id=42)}, \
                           val_codec={EXTERNAL(id=37)}
    ...
    XAZ     BYTE_ARRAY_STOP(stop=9,id=5783898)
    MDZ     BYTE_ARRAY_STOP(stop=9,id=5063770)
    ASC     BYTE_ARRAY_LEN(len_codec={HUFFMAN(codes={1},lengths={0})}, \
                           val_codec={EXTERNAL(id=4281155)}
    ...
    </pre>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by James Bonfield from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1),</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
