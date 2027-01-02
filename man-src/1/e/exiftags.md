---
title: "exiftags(1)"
name: "exiftags"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exiftags/"
description: "exiftags – output the properties contained in a JPEG Exif section"
---

<p><b>exiftags</b> - output the properties contained in a JPEG Exif section</p> <h2>SYNOPSIS</h2>
<pre><code>exiftags [ -acdilquv ] [ -s delim ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>exiftags</b> utility parses <i>file</i> or, by default, its standard input, looking for a JPEG APP1 section containing Exif (Exchangeable Image File) data. The properties contained in these data are then printed to the standard output.</p>
<p>Digital cameras typically add Exif data to the image files they produce, containing information about the camera and digitized image. The options described below may be used to control output verbosity and section formatting.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>Output camera-specific, image-specific, and verbose properties contained in the file.</dd> 
<dt>-c</dt> 
<dd>Output camera-specific properties contained in the file.</dd> 
<dt>-d</dt> 
<dd>Output Exif parse debug information.</dd> 
<dt>-i</dt> 
<dd>Output image-specific properties contained in the file.</dd> 
<dt>-l</dt> 
<dd>Make lens characteristics image-specific. Useful for higher-end cameras that have removable lenses (i.e., not &quot;point-and-shoot&quot; cameras).</dd> 
<dt>-q</dt> 
<dd>Suppress output of a property section header.</dd> 
<dt>-s</dt> 
<dd>Separate field name and value with the string <i>delim</i>. The default is ': '.</dd> 
<dt>-u</dt> 
<dd>Output unknown or unsupported properties contained in the file. Also, output invalid properties when debugging information is requested.</dd> 
<dt>-v</dt> 
<dd>Output verbose properties contained in the file.</dd>
</dl> <h2>MAKER NOTES</h2>
<p>Some camera manufacturers include a &quot;maker note&quot; section with additional information about the camera or image not part of the Exif standard. The format of these maker notes varies wildly and manufacturers are not forthcoming with implementation details. Therefore, <b>exiftags</b> maker note support is the result of experimentation and reverse engineering (see below for credits) and incomplete. <b>exiftags</b> is known to have at least partial support for the following manufacturers' maker notes:</p>
<dl> 
 
<dd>Asahi/Pentax <br/> Canon <br/> Casio <br/> Fujifilm <br/> Leica <br/> Minolta <br/> Nikon <br/> Olympus <br/> Panasonic <br/> Sanyo <br/> Sigma</dd>
</dl>
<p>If you wish support for additional manufacturers or cameras, please send any information you have about the data format or, better yet, patches, and a sample image file to the author. (Though he makes no promises.)</p> <h2>DIAGNOSTICS</h2>
<p>The <b>exiftags</b> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>exifcom(1), exiftime(1)</p> <h2>STANDARDS</h2>
<p>The <b>exiftags</b> utility was developed using the 2003 draft Exif standard, version 2.21 (http://tsc.jeita.or.jp/) and the June 1992 TIFF specification, revision 6.0 (http://partners.adobe.com/asn/developer/pdfs/tn/TIFF6.pdf).</p> <h2>BUGS</h2>
<p>Not all Exif 2.21 properties are supported, due either to the author's laziness or incomplete information. Maker note support is spotty due to lack of information.</p> <h2>AUTHOR</h2>
<p>The <b>exiftags</b> utility and this man page were written by Eric M. Johnston &lt;emj@postal.net&gt;. Portions of the utility were developed while referencing the public domain Jhead utility, version 1.2, by Matthias Wandel &lt;mwandel@rim.net&gt;. Some maker note support is the result of TsuruZoh Tachibanaya's compendium (http://www.ba.wakwak.com/~tsuruzoh/Computer/Digicams/exif-e.html) and its contributers. Minolta maker note support was contributed by Javier Crespo &lt;jcrespoc@dsland.org&gt;. Panasonic maker note support was contributed by Tom Hughes &lt;tom@compton.nu&gt;.</p>
<p>Special thanks to the following folks for submitting sample camera files: Bradley Bailey, Kirk Bauer, Marcy Brown, Frank Fortunato, Per Kristian Hove, Brian Jackson, Stan Jirman, Kaye Kirsch, Meder Kydyraliev, Kevin Layer, Henrik Levkowetz, Jamie Mayberry, Jason Montojo, Nick Reid, Frank Reiff, Christian Schmid, Michael Shostak, Nathan Treadway, Mathieu Vanasse, Mark Westling, Phillip Wherry, and Christian Zuckschwerdt.</p>
