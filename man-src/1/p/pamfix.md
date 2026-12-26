---

title: "pamfix(1)"
name: "pamfix"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamfix/"
description: "pamfix – repair a Netpbm image with various corruptions"
---

<p>pamfix – repair a Netpbm image with various corruptions</p>
 <h2>SYNOPSIS</h2>
<p>pamfix</p><p>[-truncate] [-changemaxval] [-clip] [-verbose]</p><p>[netpbmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamfix</b> reads a stream that is mostly a Netpbm image but may have certain types of corruptions and produces a valid Netpbm image that preserves much of the information in the original.</p>
<p>In particular, Netpbm salvages streams that are truncated and that contain illegally large sample values.</p>
<p><b>pamfix</b> looks at only on the first image in a multi-image stream.</p>

 <h3>Truncated Stream</h3>
<p>This is a stream that is missing the last part. Netpbm corrects this by creating an output image that simply has fewer rows.</p>
<p>You select this kind of repair with a <b>-truncate</b> option.</p>
<p>The header of a Netpbm image implies how large the image must be (how many bytes the file must contain). If the file is actually smaller than that, a Netpbm program that tries to read the image fails, with an error message telling you that it couldn't read the whole file. The data in the file is arranged in row order, from top to bottom, and the most common reason for the file being smaller than its header says it should be is because the bottommost rows are simply missing. So <b>pamfix</b> assumes that is the case and generates a new image with just the rows that are readable. (technically, that means the output's header indicates a smaller number of rows and omits any partial last row).</p>
<p>The most common way for a Netpbm file to be small is that something interrupted the program that generated it before it was finished writing the file. For example, the program ran out of its own input or encountered a bug or ran out of space in which to write the output.</p>
<p>Another problem <b>pamfix</b> deals with is where the file isn't actually too small, but because of a system error, a byte in the middle of it cannot be read (think of a disk storage failure). <b>pamfix</b> reads the input sequentially until it can't read any further, for any reason. So it treats such an image as a truncated one, ignoring all data after the unreadable byte.</p>
<p>But be aware that an image file is sometimes too small because of a bug in the program that generated it, and in that case it is not simply a matter of the bottom of the image missing, so <b>pamfix</b> simply creates a valid Netpbm image containing a garbage picture.</p>
<p>If you want to test an image file to see if it is corrupted by being too small, use <b>pamfile --allimages</b> . It fails with an error message if the file is too small.</p>
<p>If you want to cut the bottom off a valid Netpbm image, use <b>pamcut</b>.</p>

 <h3>Excessive Sample Value</h3>
<p>This is a stream that contains a purported sample value that is higher than the maxval of the image.</p>
<p>The header of a Netpbm image tells the maxval of the image, which is a value that gives meaning to all the sample values in the raster. The sample values represent a fraction of the maxval, so a sample value that is greater than the maxval makes no sense.</p>
<p>A regular Netpbm program fails if you give it input that contains a value larger than the maxval where a sample value belongs.</p>
<p><b>pamfix</b> has three ways of salvaging such a stream:</p>

<ul> <li>Clip to the maxval. Request this with <b>-clip</b>.</li> <li>Raise the maxval, thus lowering the fraction represented by every sample in the image. Request this with <b>-changemaxval</b>.</li> <li>Truncate the image at the first invalid sample value. Request this with <b>-truncate</b> and neither <b>-clip</b> nor <b>-changemaxval</b>.  </li>
</ul>
<p>You cannot specify both <b>-clip</b> and <b>-changemaxval</b>.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamfix</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-truncate</b></dt> 
<dd>Create a truncated output image from all the valid input rows that could be read.  </dd> 
<dt><b>-changemaxval</b></dt> 
<dd>Raise the maxval to cope with pixel values that exceed the maxval stated in the header of the input file.  </dd> 
<dt><b>-clip</b></dt> 
<dd>Change all pixel values that exceed the maxval stated in the header of the input file.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Report details of the transportation to standard error.    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pnm</b>(1), <b>pam</b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b><a href="/docs/linux/man/1-pamfile/">pamfile</a></b>(1), <b><a href="/docs/linux/man/1-pamvalidate/">pamvalidate</a></b>(1)</p>
 <h2>HISTORY</h2>
<p><b>pamfix</b> was new in Netpbm 10.66 (March 2014). But it grew out of <b>pamfixtrunc</b>, which was new in Netpbm 10.38 (March 2007) and did only the truncated image repair (and for invalid sample values would simply pass them through to its output, generating an invalid Netpbm image).</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamfix.html</b></dd>
</dl>
