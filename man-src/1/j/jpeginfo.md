---

title: "jpeginfo(1)"
name: "jpeginfo"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpeginfo/"
description: "jpeginfo – prints information and tests integrity of JPEG/JFIF files."
---

<p>jpeginfo – prints information and tests integrity of JPEG/JFIF files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>jpeginfo [ options ] [ filenames ]</code></pre><h2>DESCRIPTION</h2>
<p><i>jpeginfo</i> is used to generate informative listings of jpeg files, and also to check jpeg files for errors. Program also supports automatic deletion of broken jpegs.</p>
 <h2>OUTPUT FORMATS</h2>
<p><i>jpeginfo</i> supports several different output formats. Default formats are meant to be displayed on screen, while there is also CSV and JSON formats that are easier to parse by another program.</p>

<p>While CSV and JSON formats always display all &quot;columns&quot;, other formats don't display columns that do not have any data. For example if <i>-c</i> option is not used to check JPEG integrity, then the `status` (and `details`) columns won't be displayed.</p>

<p>Similarly if MD5/SHA-2 checksum (hash) is not calculated, then that column will not be shown.</p>
 <h3>Default Format</h3>
<p>Default output format:</p>
<p>&lt;filename&gt; &lt;image_width&gt; x &lt;image_height&gt; &lt;colordepth&gt; &lt;progressive_vs_normal&gt; &lt;markers&gt; &lt;size&gt;</p>
<p>Example:</p>

<p>$ jpeginfo *.jpeg</p><p>IMG_1439.jpeg 3282 x 3024 24bit N JFIF,Exif 2961607</p><p>IMG_1560.jpeg 3815 x 2862 24bit N JFIF 1045063</p><p>IMG_2520.jpeg 3964 x 2900 24bit N JFIF,Exif,ICC 4712099</p>
 <h3>Extra information format</h3>
<p>Additional information can be displayed using <i>-i</i> option:</p>
<p>&lt;filename&gt; &lt;image_width&gt; x &lt;image_height&gt; &lt;colordepth&gt; &lt;progressive_vs_normal&gt; &lt;markers&gt; &lt;extra_info&gt; &lt;size&gt;</p>
<p>Example:</p>

<p>$ jpeginfo -i *.jpeg</p><p>IMG_1439.jpeg 3282 x 3024 24bit N JFIF,Exif Huffman,300dpi 2961607</p><p>IMG_1560.jpeg 3815 x 2862 24bit N JFIF Huffman,300dpi 1045063</p><p>IMG_2520.jpeg 3964 x 2900 24bit N JFIF,Exif,ICC Huffman,300dpi 4712099</p>
 <h3>Ls command style output format</h3>
<p>Option <i>-l</i> moves filename to be last column, resulting output that is bit like output from `ls -l` command:</p>
<p>&lt;image_width&gt; x &lt;image_height&gt; &lt;colordepth&gt; &lt;progressive_vs_normal&gt; &lt;markers&gt; &lt;size&gt; &lt;filename&gt;</p>
<p>Example:</p>

<p>$ jpeginfo -l *.jpeg</p><p>3282 x 3024 24bit N JFIF,Exif 2961607 IMG_1439.jpeg</p><p>3815 x 2862 24bit N JFIF 1045063 IMG_1560.jpeg</p><p>3964 x 2900 24bit N JFIF,Exif,ICC 4712099 IMG_2520.jpeg</p>
 <h2>OPTIONS</h2>
<p>Options may be either the traditional POSIX one letter options, or the GNU style long options. POSIX style options start with a single ``-'', while GNU long options start with ``--''.</p>
<p>Options offered by <i>jpeginfo</i> are the following:</p>
<dl> 
<dt><b>-c, --check</b></dt> 
<dd>Check files also for errors. (default is just to read the headers).</dd> 
<dt><b>-C, --comments</b></dt> 
<dd>Display file comments (from COM markers).</dd> 
<dt><b>-d, --delete</b></dt> 
<dd>Delete files that have errors. (default is not to delete any files).</dd> 
<dt><b>-f&lt;filename&gt;, --file&lt;filename&gt;</b></dt> 
<dd>Read filenames to process from given file. To use standard input (stdin) use '-' as a filename. This is alternative to default where filenames are given as parameters to the program.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display short usage information and exits.</dd> 
<dt><b>-H, --header</b></dt> 
<dd>Display column names header in output.</dd> 
<dt><b>-2, --sha256</b></dt> 
<dd>Calculates SHA-256 checksum for each file.</dd> 
<dt><b>--sha512</b></dt> 
<dd>Calculates SHA-512 checksum for each file.</dd> 
<dt><b>-5, --md5</b></dt> 
<dd>Calculates MD5 checksum for each file.</dd> 
<dt><b>-i, --info</b></dt> 
<dd>Displays even more information about each picture. Prints image coding (Huffman/Arithmetic), density (in dpi/dpc), and whether CCIR601 sampling was used or not.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>JavaScript Object Notation (JSON) output format.</dd> 
<dt><b>-l, --lsstyle</b></dt> 
<dd>Uses alternate listing format (ls -l style).</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose mode (positively chatty).</dd> 
<dt><b>--version</b></dt> 
<dd>Displays program version.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode, output just the jpeg infos.</dd> 
<dt><b>-s, --csv</b></dt> 
<dd>Comma separated values (CSV) output format.</dd> 
<dt><b>-m&lt;mode&gt;, --mode=&lt;mode&gt;</b></dt> 
<dd>Sets the delete mode, meaningful only when used with <i>-d</i> flag. <i>Mode</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Files containing any type of errors/warnings, not necessary preventing the decoding. (default)</dd> 
<dt><b>erronly</b></dt> 
<dd>Only files with serious errors (i.e. cannot be decoded at all).</dd>
</dl> <dl> 
<dt><b>-, --stdin</b></dt> 
<dd>Read input from standard input (instead of a file).   </dd>
</dl> <h2>Known JPEG Markers</h2>
<p><i>jpegoptim</i> scans through application (APP) markers in the JPEG image and will display information about &quot;well known&quot; markers found in the image. Markers found in image are listed in the &quot;markers&quot; column.</p>
 <h3>Known Application Markers</h3>
<p>Currently <i>jpegoptim</i> recognizes following common application markers found in JPEG images:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Marker Name</td> <td style="text-align: center;">Description</td> </tr> <tr> <td style="border-right-style: solid;"><b>JFIF</b></td> <td>JPEG File Interchange Format</td> </tr> <tr> <td style="border-right-style: solid;"><b>JFXX</b></td> <td>JFIF Extension</td> </tr> <tr> <td style="border-right-style: solid;"><b>Exif</b></td> <td>Exchangeable Image File Format</td> </tr> <tr> <td style="border-right-style: solid;"><b>XMP</b></td> <td>Extensible Metadata Platform (Adobe)</td> </tr> <tr> <td style="border-right-style: solid;"><b>ICC</b></td> <td>ICC Color Profile</td> </tr> <tr> <td style="border-right-style: solid;"><b>IPTC</b></td> <td>IPTC (Adobe Photoshop)</td> </tr> <tr> <td style="border-right-style: solid;"><b>Adobe</b></td> <td>Adobe</td> </tr> <tr> <td style="border-right-style: solid;"><b>AdobeCM</b></td> <td>Adobe Color Management</td> </tr> <tr> <td style="border-right-style: solid;"><b>CIFF</b></td> <td>Canon Raw</td> </tr> <tr> <td style="border-right-style: solid;"><b>AVI1</b></td> <td>AVI Video</td> </tr> <tr> <td style="border-right-style: solid;"><b>QVCI</b></td> <td>Casio QVCI</td> </tr> <tr> <td style="border-right-style: solid;"><b>FLIR</b></td> <td>FLIR</td> </tr> <tr> <td style="border-right-style: solid;"><b>FPXR</b></td> <td>Kodak FlashPix</td> </tr> <tr> <td style="border-right-style: solid;"><b>MPF</b></td> <td>CIPA Multi-Picture Format</td> </tr> <tr> <td style="border-right-style: solid;"><b>Meta</b></td> <td>Kodak Meta</td> </tr> <tr> <td style="border-right-style: solid;"><b>Stim</b></td> <td>CIPA Stereo Still Image</td> </tr> <tr> <td style="border-right-style: solid;"><b>JPS</b></td> <td>JPEG Stereo Image</td> </tr> <tr> <td style="border-right-style: solid;"><b>Scalado</b></td> <td>Scalado</td> </tr> <tr> <td style="border-right-style: solid;"><b>RMETA</b></td> <td>Ricoh Meta</td> </tr> <tr> <td style="border-right-style: solid;"><b>EPPIM</b></td> <td>Toshiba PrintIM</td> </tr> <tr> <td style="border-right-style: solid;"><b>NITF</b></td> <td>National Imagery Transmission Format</td> </tr> <tr> <td style="border-right-style: solid;"><b>GoPro</b></td> <td>GoPro</td> </tr> <tr> <td style="border-right-style: solid;"><b>SPIFF</b></td> <td>JPEG Still Picture Interchange File Format</td> </tr> <tr> <td style="border-right-style: solid;"><b>AROT</b></td> <td>Apple</td> </tr> <tr> <td style="border-right-style: solid;"><b>HDR</b></td> <td>JPEG-HDR</td> </tr>
</table>  <h3>Other Markers</h3>
<p>If image contained any unrecognized application (APP) markers then &quot;UNKNOWN&quot; is added to the list of found markers.</p>
<p>Additionally if image contained any comment (COM) markers then &quot;COM&quot; is added to the list of found markers.</p>

 <h2>EXIT STATUS</h2>
<p>Program returns 0 on successful run. Non-zero exit status is returned if there were any errors.</p>
<p>When using --check (or -c) option return value is non-zero if one or more of the files checked had any errors.</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jpegoptim/">jpegoptim</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Timo Kokkonen (tjko@iki.fi)</p>
 <h2>COPYING</h2>
<p>Copyright (C) 1995-2023 Timo Kokkonen</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. You should have received a copy of the GNU General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
