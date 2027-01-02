---
title: "exifcom(1)"
name: "exifcom"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exifcom/"
description: "exifcom – display or set the UserComment tag contained in a JPEG Exif section"
---

<p><b>exifcom</b> - display or set the UserComment tag contained in a JPEG Exif section</p> <h2>SYNOPSIS</h2>
<pre><code>exifcom [ -bfinv ] [ -w comment ] [ -s delim ] file ...</code></pre><h2>DESCRIPTION</h2>
<p>When invoked without arguments, the <b>exifcom</b> utility displays the contents of the Exif UserComment tag contained in <i>file</i> to the standard output. Otherwise, depending on the options specified, <b>exifcom</b> will blank the tag or set it to <i>comment</i>.</p>
<p>Some digital cameras include a standard UserComment tag in the Exif data added to the image files they produce. This comment tag is fixed-length and supports multi-byte character sets (though <b>exifcom</b> does not). Note that not all cameras will include the tag.</p>
<p>The utility is conservative in its approach to writing the UserComment tag. It does not modify, extend, or otherwise adulterate an image's Exif metadata structure. When writing the tag it merely changes pre-allocated bytes. Therefore, <b>exifcom</b> is at the mercy of the Exif data creator for both the presence of the tag and its length. It cannot create a UserComment tag when the camera does not include one, nor can it write a comment longer than the space pre-allocated by the camera. <b>exifcom</b> only displays and writes ASCII character set comments.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b</dt> 
<dd>Blank the UserComment tag, overwriting both the character code and comment fields with NUL. The character code specifies how the comment is represented; it is &quot;undefined&quot; when blank. This is the state to which many cameras initialize the tag. When used in conjunction with the <b>-w</b> option, <b>exifcom</b> will blank the comment prior to setting it to <i>comment</i>.</dd> 
<dt>-f</dt> 
<dd>Overwrite or blank existing or unsupported comments without prompting for confirmation.</dd> 
<dt>-i</dt> 
<dd>Write a prompt to standard error before overwriting or blanking an existing or unsupported comment. If the response from the standard input begins with 'y' or 'Y', the comment is overwritten. This option is default behavior.</dd> 
<dt>-n</dt> 
<dd>Do not overwrite or blank existing or unsupported comments and do not prompt for confirmation (i.e., automatically answer 'no' to a confirmation prompt). This option takes precedence over both the <b>-f</b> and <b>-i</b> options.</dd> 
<dt>-s</dt> 
<dd>Separate field name and value in the verbose and multiple file cases with the string <i>delim</i>. The default is ': '.</dd> 
<dt>-v</dt> 
<dd>Be verbose when printing the contents of the UserComment tag. Besides the comment itself (if present and supported), <b>exifcom</b> will display the maximum comment length supported, the character code of the comment, and the length of the comment.</dd> 
<dt>-w</dt> 
<dd>Set UserComment to the ASCII string <i>comment</i>. If <i>comment</i> is longer than what the tag supports, it will be truncated to fit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The <b>exifcom</b> utility exits 0 on success. When displaying a comment from a single file, if the UserComment tag is missing, it exits 1; if blank, it exits 2; if in an unsupported character code, it exits 3. Otherwise, it exits 1 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>exiftags(1), exiftime(1)</p> <h2>STANDARDS</h2>
<p>The <b>exifcom</b> utility was developed using the January 2002 Exif standard, version 2.2 (http://tsc.jeita.or.jp/).</p> <h2>BUGS</h2>
<p>If the tag doesn't exist or is too short, too bad.</p> <h2>AUTHOR</h2>
<p>The <b>exifcom</b> utility and this man page were written by Eric M. Johnston &lt;emj@postal.net&gt;.</p>
