---
title: "mongoc_gridfs_file_seek(3)"
name: "mongoc_gridfs_file_seek"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_seek/"
description: "mongoc_gridfs_file_seek – Adjust the file position pointer in the given file by delta, starting from the position whence."
---

<pre><code>int
mongoc_gridfs_file_seek (mongoc_gridfs_file_t *file, int64_t delta, int whence);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>delta</b>: The amount to move the file position. May be positive or negative.</li> <li><b>whence</b>: One of SEEK_SET, SEEK_CUR or SEEK_END.</li>
</ul><h2>DESCRIPTION</h2>
<p>Adjust the file position pointer in the given file by <b>delta</b>, starting from the position <b>whence</b>. The <b>whence</b> argument is interpreted as in <b>fseek(2)</b>:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SEEK_SET</b></td> <td>Set the position relative to the start of the file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SEEK_CUR</b></td> <td>Move <b>delta</b> relative to the current file position.</td> </tr> <tr> <td style="border-right-style: solid;"><b>SEEK_END</b></td> <td>Move <b>delta</b> relative to the end of the file.</td> </tr>
</table>
<p>On success, the file's underlying position pointer is set appropriately. On failure, the file position is NOT changed and errno is set to indicate the error.</p> <h2>ERRORS</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>EINVAL</b></td> <td><b>whence</b> is not one of SEEK_SET, SEEK_CUR or SEEK_END.</td> </tr> <tr> <td style="border-right-style: solid;"><b>EINVAL</b></td> <td>The resulting file position would be negative.</td> </tr>
</table> <h2>RETURNS</h2>
<p>Returns 0 if successful; otherwise -1 and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
