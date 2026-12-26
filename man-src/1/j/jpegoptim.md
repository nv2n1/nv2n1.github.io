---

title: "jpegoptim(1)"
name: "jpegoptim"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpegoptim/"
description: "jpegoptim – utility to optimize/compress JPEG/JFIF files."
---

<p>jpegoptim – utility to optimize/compress JPEG/JFIF files.</p>

 <h2>SYNOPSIS</h2>
<pre><code>jpegoptim [ options ] [ filenames ]</code></pre><h2>DESCRIPTION</h2>
<p><i>jpegoptim</i> is used to optimize/compress jpeg files. Program supports lossless optimization, which is based on optimizing the Huffman tables. And so called &quot;lossy&quot; optimization where in addition to optimizing Huffman tables user can specify upperlimit for image quality.</p>
<p>NOTE! By default jpegoptim modifies the input files (if they are optimized), to preserve original files use option <b>-d</b> to specify alternate directory for saving the optimized files to.</p>
<p>Only normal files are optimized (symbolic links and special files are skipped). Also, any other hard links to the file being optimized (as created using <b><a href="/docs/linux/man/2-link/">link</a></b>(2)) are unaffected.</p>

 <h2>OPTIONS</h2>
<p>Options may be either the traditional POSIX one letter options, or the GNU style long options. POSIX style options start with a single ``-'', while GNU long options start with ``--''.</p>
<p>Options offered by <i>jpegoptim</i> are the following:</p>
<dl> 
<dt><b>-d&lt;path&gt;, --dest=&lt;path&gt;</b></dt> 
<dd>Sets alternative destination directory where to save optimized files (default is to overwrite the originals). Please note that unchanged files won't be added to the destination directory. This means if the source file can't be compressed, no file will be created in the destination path.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force optimization, even if the result would be larger than the original file.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays short usage information and exits.</dd> 
<dt><b>-m&lt;quality&gt;, --max=&lt;quality&gt;</b></dt> 
<dd>Sets the maximum image quality factor (disables lossless optimization mode, which is by default enabled). This option will reduce quality of those source files that were saved using higher quality setting. While files that already have lower quality setting will be compressed using the lossless optimization method. <p>Valid values for quality parameter are: 0 - 100</p> </dd> 
<dt><b>-n, --noaction</b></dt> 
<dd>Don't really optimize files, just print results.</dd> 
<dt><b>-S&lt;size&gt;, --size=&lt;size&gt;</b></dt> 
<dd>Try to optimize file to given size (disables lossless optimization mode). Target size is specified either in kilobytes (1 - n) or as percentage (1% - 99%) of the original file size.</dd> 
<dt><b>-T&lt;threshold&gt;, --threshold=&lt;threshold&gt;</b></dt> 
<dd>Keep the file unchanged if the compression gain is lower than the threshold (%). <p>Valid values for threshold are: 0 - 100</p> </dd> 
<dt><b>-b, --csv</b></dt> 
<dd>Print progress info in CSV format.</dd> 
<dt><b>-o, --overwrite</b></dt> 
<dd>Overwrite target file even if it exists (when using -d option).</dd> 
<dt><b>-p, --preserve</b></dt> 
<dd>Preserve file modification times.</dd> 
<dt><b>-P, --preserve-perms</b></dt> 
<dd>Preserve file permissions (owner/group) by overwriting the original file. This is slightly less safe than the default mode of operation (where new file is first saved as temporary file and then renamed over the original file). In this mode a backup of the original file is made with .jpegoptim.bak extension, and this file is removed after the original file has been successfully replaced. NOTE! if running jpegoptim as root there is generally no need to use this option, as jpegoptim is able to preserve file permissions when run by root in default mode.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode.</dd> 
<dt><b>-t, --totals</b></dt> 
<dd>Print totals after processing all files.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose mode (positively chatty).  </dd> 
<dt><b>--all-normal</b></dt> 
<dd>Force all output files to be non-progressive. Can be used to convert all input files to non-progressive JPEGs when used with --force option.</dd> 
<dt><b>--all-progressive</b></dt> 
<dd>Force all output files to be progressive. Can be used to convert all normal (non-progressive) JPEGs input files to progressive when used with --force option.  </dd> 
<dt><b>--all-arith</b></dt> 
<dd>Force all output files to use Arithmetic Coding. This option is experimental and only available if jpegoptim was compiled with Arithmetic Coding support enabled.</dd> 
<dt><b>--all-huffman</b></dt> 
<dd>Force all output files to use (traditional) Huffman coding. This option is experimental and only available if jpegoptim was compiled with Arithmetic Coding support enabled.  </dd> 
<dt><b>--nofix</b></dt> 
<dd>Skip processing of any input files that have any errors/warnings during decompression. By default jpegoptim will attempt to optimize any file that it is able to decompress, even if decompression generates warnings. This will 'fix' some (corrupt) JPEG images automatically. If this behaviour is not desired, this option can be used to make jpegoptim to skip any input files that contain any errors.   </dd> 
<dt><b>--stdout</b></dt> 
<dd>Send output image to standard output. Note, if optimization didn't create smaller file than the input file, then no output original image is passed through unmodified (except any extra data after JPEG image will be discarded).  </dd> 
<dt><b>--stdin</b></dt> 
<dd>Read input image from standard input and send output to standard output (--stdout is assumend when this option is used). When this option is used then only one image is read from standard input. Any (other) input files specified on command-line are ignored. Note, if input file '-' is seen on command line then standard input is also assumed.  </dd>
</dl> <h2>METADATA OPTIONS</h2>
<p>By default jpetoptim will keep common metadata (JPEG markers) and discard any other (unkown ones).</p>
<p>Following markers are kept by default: <br/> - EXIF <br/> - IPTC <br/> - ICC <br/> - XMP <br/> - COM (JPEG Comment markers)</p>
<p>JFIF marker will be regenerated (by libjpeg) during the process (this cannot be changed). However, Adobe marker is also generated (or omitted) by libjpeg based on the image colorspace, etc. This behavior depends on libjpeg library version being used. To make sure Adobe marker is preserved option --keep-adobe can be used.</p>
<p>To remove additonal markers one or more the --strip-* options can be used.</p>
<p>For example: 	--strip-icc --strip-xmp --strip-com</p>

<p>Alternatively it is possible to specify --strip-all and then one or more of the --keep-* options to explicitly list which markers to keep</p>
<p>For example: 	--strip-all --keep-exif --keep-iptc</p>

<p>Options for controlling metadata (markers) in output files:</p>

<dl> 
<dt><b>-s, --strip-all</b></dt> 
<dd>Strip all markers from output file. (NOTE! by default only Comment &amp; Exif/IPTC/PhotoShop/ICC/XMP markers are kept, everything else is discarded). Output JPEG still likely will contains one or two markers (JFIF and Adobe APP14) depending on colorspace used in the image, as these markers are generated by the libjpeg encoder automatically.</dd> 
<dt><b>--strip-none</b></dt> 
<dd>Preserve &quot;all&quot; markers in the image. This will leave all markers untouched in the image, except JFIF (APP0) and Adobe (APP14) markers as those get regenerated by the libjpeg library. <p>NOTE! If this option is specified then any other --strip-* or --keep-* options are ignored.</p>  </dd> 
<dt><b>--strip-com</b></dt> 
<dd>Strip Comment (COM) markers from output file.</dd> 
<dt><b>--strip-exif</b></dt> 
<dd>Strip EXIF markers from output file.</dd> 
<dt><b>--strip-iptc</b></dt> 
<dd>Strip IPTC / Adobe Photoshop (APP13) markers from output file.</dd> 
<dt><b>--strip-icc</b></dt> 
<dd>Strip ICC profiles from output file.</dd> 
<dt><b>--strip-xmp</b></dt> 
<dd>Strip XMP profiles from output file.</dd> 
<dt><b>--strip-jfxx</b></dt> 
<dd>Strip JFXX (JFIF Extensions) from output file.</dd> 
<dt><b>--strip-Adobe</b></dt> 
<dd>Strip Adobe markers from output file.   </dd> 
<dt><b>--keep-com</b></dt> 
<dd>Do not strip any Comment (COM) markers from output file.</dd> 
<dt><b>--keep-exif</b></dt> 
<dd>Do not strip any EXIF markers from output file.</dd> 
<dt><b>--keep-iptc</b></dt> 
<dd>Do not strip any IPTC / Adobe Photoshop (APP13) markers from output file.</dd> 
<dt><b>--keep-icc</b></dt> 
<dd>Do not strip any ICC profiles from output file.</dd> 
<dt><b>--keep-xmp</b></dt> 
<dd>Do not strip any XMP profiles from output file.</dd> 
<dt><b>--strip-jfxx</b></dt> 
<dd>Do not strip any JFXX (JFIF Extensions) from output file.</dd> 
<dt><b>--keep-Adobe</b></dt> 
<dd>Do not strip Adobe markers from output file.    </dd>
</dl> <h2>BUGS</h2>
<p>When using --size option, resulting file is not always exactly the requested size. Workaround is to re-run jpegoptim on the same file again which often will result file closer to target size.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jpeginfo/">jpeginfo</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Timo Kokkonen &lt;tjko@iki.fi&gt;</p>
 <h2>COPYING</h2>
<p>Copyright (C) 1996-2022 Timo Kokkonen</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. <br/> This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. <br/> You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
