---
title: "gd_alter_frameoffset(3)"
name: "gd_alter_frameoffset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_frameoffset/"
description: "gd_alter_frameoffset – modify the starting frame of fields in a Dirfile"
---

<p>gd_alter_frameoffset – modify the starting frame of fields in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_frameoffset(DIRFILE *dirfile, off_t offset, int fragment_index, int recode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alter_frameoffset</b>() function sets the frame offset of the format specification fragment given by <i>fragment_index</i> to <i>offset</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>. The frame offset of a fragment indicate the frame number of the first sample of data stored in binary files associated with <b>RAW</b> fields defined in the specified fragment. The frame offset of a fragment containing no <b>RAW</b> fields is ignored. The frame offset may not be negative.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>In addition to being simply a valid fragment index, <i>fragment_index</i> may also be the special value <b>GD_ALL_FRAGMENTS</b>, which indicates that the frame offset of all fragments in the database should be changed.</p>
<p>If the <i>recode</i> argument is non-zero, this call will shift the binary data of affected <b>RAW</b> fields to account for the change in frame offset. If the new frame offset is larger than the old frame offset, this will result in permanent deletion of data from the database. If the new frame offset is smaller than the old frame offset, the binary file will be padded at the front with zeroes. The I/O pointer of all affected <b>RAW</b> fields is reset to the beginning-of-frame.</p>
<p>If <i>recode</i> is zero, affected binary files are left untouched.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_alter_frameoffset</b>() returns zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while attempting to shift a binary file.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the given format specification fragment was protected from change, or the binary data of the fragment was protected from change and binary file shifting was requested.</dd> 
<dt><b>GD_E_RANGE</b></dt> 
<dd>The supplied offset was less than zero.</dd> 
<dt><b>GD_E_UNCLEAN_DB</b></dt> 
<dd>An error occurred while moving the shifted file into place. As a result, the database may be in an unclean state. See the <b>NOTES</b> section below for recovery instructions. In this case, the dirfile will be flagged as invalid, to prevent further database corruption. It should be immediately closed.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the fragment is unknown.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the fragment does not support binary file shifting.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>A binary file shift occurs out-of-place. As a result, sufficient space must be present on the filesystem for the binary files of all <b>RAW</b> fields in the fragment both before and after translation. If all fragments are updated by specifying <b>GD_ALL_FRAGMENTS</b>, the shifting occurs one fragment at a time.</p>
<p>An error code of <b>GD_E_UNCLEAN_DB</b> indicates a system error occurred while moving the shifted binary data into place or when deleting the old data. If this happens, the database may be left in an unclean state. The caller should check the filesystem directly to ascertain the state of the dirfile data before continuing. For recovery instructions, see the file /usr/share/doc/getdata/unclean_database_recovery.txt.</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfile_alter_frameoffset</b>() appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_alter_frameoffset</b>().</p>
<p>in GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_frameoffset</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
