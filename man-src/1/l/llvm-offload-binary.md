---
title: "llvm-offload-binary(1)"
name: "llvm-offload-binary"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-offload-binary/"
description: "llvm-offload-binary – LLVM Offload Binary Packager"
---

<p>llvm-offload-binary – LLVM Offload Binary Packager</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-offload-binary [options] [input
    files…]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-offload-binary</b> is a utility for bundling multiple device object files into a single binary container. The resulting binary can then be embedded into the host section table to form a fat binary containing offloading code for different targets. Conversely, it can also extract previously bundled device images.</p>
<p>The binary format begins with the magic bytes <b>0x10FF10AD</b>, followed by a version and size. Each binary contains its own header, allowing tools to locate offloading sections even when merged by a linker. Each offload entry includes metadata such as the device image kind, producer kind, and key-value string metadata. Multiple offloading images are concatenated to form a fat binary.</p> <h2>EXAMPLE</h2> 
<pre># Package multiple device images into a fat binary:
$ llvm-offload-binary -o out.bin \
      --image=file=input.o,triple=nvptx64,arch=sm_70
# Extract a matching image from a fat binary:
$ llvm-offload-binary in.bin \
      --image=file=output.o,triple=nvptx64,arch=sm_70
# Extract and archive images into a static library:
$ llvm-offload-binary in.bin --archive -o libdevice.a
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--archive</b></dt> 
<dd>When extracting from an input binary, write all extracted images into a static archive instead of separate files.</dd>
</dl><dl> 
<dt><b>--image=&lt;&lt;key&gt;=&lt;value&gt;,...&gt;</b></dt> 
<dd>Specify a set of arbitrary key-value arguments describing an image. Commonly used optional keys include <b>arch</b> (e.g. <b>sm_70</b> for CUDA) and <b>triple</b> (e.g. nvptx64-nvidia-cuda).</dd>
</dl><dl> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Write output to &lt;file&gt;. When bundling, this specifies the fat binary filename. When extracting, this specifies the archive or output file destination.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Display available options. Use <b>--help-hidden</b> to show hidden options.</dd>
</dl><dl> 
<dt><b>--help-list</b></dt> 
<dd>Display a list of all options. Use <b>--help-list-hidden</b> to show hidden ones.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Display the version of the <b>llvm-offload-binary</b> executable.</dd>
</dl><dl> 
<dt><b>@&lt;FILE&gt;</b></dt> 
<dd>Read command-line options from response file <i>&lt;FILE&gt;</i>.</dd>
</dl><h2>BINARY FORMAT</h2>
<p>The binary format is marked by the magic bytes <b>0x10FF10AD</b>, followed by a version number. Each created binary contains its own header. This allows tools to locate offloading sections even after linker operations such as relocatable linking. Conceptually, this binary format is a serialization of a string map and an image buffer.</p> <h2>Offloading Binary Header</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td style="border-right-style: solid;">Identifier</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint8_t</td> <td style="border-right-style: solid;">magic</td> <td>The magic bytes for the binary format (0x10FF10AD)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint32_t</td> <td style="border-right-style: solid;">version</td> <td>Version of this format (currently version 1)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">size</td> <td>Size of this binary in bytes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">entry offset</td> <td>Absolute offset of the offload entries in bytes</td> </tr> <tr> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">entry size</td> <td>Size of the offload entries in bytes</td> </tr>
</table>
<p>Each offload entry describes a bundled image along with its associated metadata.</p> <h2>Offloading Entry Table</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td style="border-right-style: solid;">Identifier</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint16_t</td> <td style="border-right-style: solid;">image kind</td> <td>The kind of the device image (e.g. bc, cubin)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint16_t</td> <td style="border-right-style: solid;">offload kind</td> <td>The producer of the image (e.g. openmp, cuda)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint32_t</td> <td style="border-right-style: solid;">flags</td> <td>Generic flags for the image</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">string offset</td> <td>Absolute offset of the string metadata table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">num strings</td> <td>Number of string entries in the table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">image offset</td> <td>Absolute offset of the device image in bytes</td> </tr> <tr> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">image size</td> <td>Size of the device image in bytes</td> </tr>
</table>
<p>The entry table refers to both a string table and the raw device image itself. The string table provides arbitrary key-value metadata.</p> <h2>Offloading String Entry</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Type</td> <td style="border-right-style: solid;">Identifier</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">key offset</td> <td>Absolute byte offset of the key in the string table</td> </tr> <tr> <td style="border-right-style: solid;">uint64_t</td> <td style="border-right-style: solid;">value offset</td> <td>Absolute byte offset of the value in the string table</td> </tr>
</table>
<p>The string table is a collection of null-terminated strings stored in the image. Offsets allow string entries to be interpreted as key-value pairs, enabling flexible metadata such as architecture or target triple.</p>
<p>The enumerated values for <b>image kind</b> and <b>offload kind</b> are:</p> <h2>Image Kind</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IMG_None</td> <td style="border-right-style: solid;">0x00</td> <td>No image information provided</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IMG_Object</td> <td style="border-right-style: solid;">0x01</td> <td>The image is a generic object file</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IMG_Bitcode</td> <td style="border-right-style: solid;">0x02</td> <td>The image is an LLVM-IR bitcode file</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IMG_Cubin</td> <td style="border-right-style: solid;">0x03</td> <td>The image is a CUDA object file</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">IMG_Fatbinary</td> <td style="border-right-style: solid;">0x04</td> <td>The image is a CUDA fatbinary file</td> </tr> <tr> <td style="border-right-style: solid;">IMG_PTX</td> <td style="border-right-style: solid;">0x05</td> <td>The image is a CUDA PTX file</td> </tr>
</table> <h2>Offload Kind</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OFK_None</td> <td style="border-right-style: solid;">0x00</td> <td>No offloading information provided</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OFK_OpenMP</td> <td style="border-right-style: solid;">0x01</td> <td>The producer was OpenMP offloading</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OFK_CUDA</td> <td style="border-right-style: solid;">0x02</td> <td>The producer was CUDA</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">OFK_HIP</td> <td style="border-right-style: solid;">0x03</td> <td>The producer was HIP</td> </tr> <tr> <td style="border-right-style: solid;">OFK_SYCL</td> <td style="border-right-style: solid;">0x04</td> <td>The producer was SYCL</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clang/">clang</a>(1) &lt;clang.html&gt;</b>, <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
