---

title: "nvcompress(1)"
name: "nvcompress"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvcompress/"
description: "nvcompress – Compresses the given image and produces a DDS file."
---

<p>nvcompress – Compresses the given image and produces a DDS file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvcompress [OPTION] INFILE [OUTFILE]</code></pre><h2>DESCRIPTION</h2>
<p>nvcompress is part of the NVIDIA texture toolset. The tool compresses the given infile into a dds file.</p>
 <h2>INPUT OPTIONS</h2>
<dl> 
<dt><b>-color</b><i>	</i></dt> 
<dd>The input image is a color map (default).</dd> 
<dt><b>-alpha</b></dt> 
<dd>The input image has an alpha channel used for transparency.</dd> 
<dt><b>-normal</b></dt> 
<dd>The input image is a normal map.</dd> 
<dt><b>-tonormal</b></dt> 
<dd>Convert input to normal map.</dd> 
<dt><b>-clamp</b></dt> 
<dd>Clamp wrapping mode (default).</dd> 
<dt><b>-repeat</b></dt> 
<dd>Repeat wrapping mode.</dd> 
<dt><b>-nomips</b></dt> 
<dd>Disable mipmap generation.</dd>
</dl> <h2>COMPRESSION OPTIONS</h2>
<dl> 
<dt><b>-fast</b></dt> 
<dd>Fast compression.</dd> 
<dt><b>-nocuda</b></dt> 
<dd>Do not use cuda compressor.</dd> 
<dt><b>-rgb</b></dt> 
<dd>RGBA format</dd> 
<dt><b>-bc1</b></dt> 
<dd>BC1 format (DXT1)</dd> 
<dt><b>-bc1n</b></dt> 
<dd>BC1 normal map format (DXT1nm)</dd> 
<dt><b>-bc1a</b></dt> 
<dd>BC1 format with binary alpha (DXT1a)</dd> 
<dt><b>-bc2</b></dt> 
<dd>BC2 format (DXT3)</dd> 
<dt><b>-bc3</b></dt> 
<dd>BC3 format (DXT5)</dd> 
<dt><b>-bc3n</b></dt> 
<dd>BC3 normal map format (DXT5nm)</dd> 
<dt><b>-bc4</b></dt> 
<dd>BC4 format (ATI1)</dd> 
<dt><b>-bc5</b></dt> 
<dd>BC5 format (3Dc/ATI2)  </dd>
</dl> <h2>AUTHOR</h2>
<p>nvcompress is part of the NVIDIA texture tools</p>
<p>This manual page was written by Lennart Weller &lt;lhw@ring0.de&gt;, for the Debian project (but may be used by others).</p>
