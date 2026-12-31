---

title: "fcat(1)"
name: "fcat"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcat/"
description: "fcat – Output the contents of a file based on its name."
---

<p><b>fcat </b>- Output the contents of a file based on its name.</p> <h2>SYNOPSIS</h2>
<pre><code> fcat [-hRsvV] [-f fstype] [-i imgtype] [-o imgoffset] [-b dev_sector_size] path_of_file image [images]</code></pre><h2>DESCRIPTION</h2>
<p><b>fcat</b> opens the named <b>image</b>(s) and copies the file at the path <i>path_of_file</i> to standard output.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b><b>-f</b> <i>fstype</i></b></dt> 
<dd>Specifies the file system type. Use <b>-f</b> 'list' to list the supported file system types. If not given, autodetection methods are used.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Skip over holes in sparse files, so that absolute address information is lost. This option saves space when copying sparse files.</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>Suppress errors if a deleted file is being recovered.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Include the slack space in the output.</dd> 
<dt><b><b>-i</b> <i>imgtype</i></b></dt> 
<dd>Identify the type of <i>image</i> file, such as raw. Use '<b>-i</b> list' to list the supported types. If not given, autodetection methods are used.</dd> 
<dt><b><b>-o</b> <i>imgoffset</i></b></dt> 
<dd>The sector offset where the file system starts in the <i>image</i>.</dd> 
<dt><b><b>-b</b> <i>dev_sector_size</i></b></dt> 
<dd>The size, in bytes, of the underlying device sectors. If not given, the value in the <i>image</i> format is used (if it exists) or 512-bytes is assumed.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Enable verbose mode, output to stderr.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display version</dd> 
<dt><b><i>image</i> [<i>images</i>]</b></dt> 
<dd>The disk or partition <i>image</i> to read, whose format is given with '<b>-i</b>'. Multiple <i>image</i> file names can be given if the <i>image</i> is split into multiple segments. If only one <i>image</i> file is given, and its name is the first in a sequence (e.g., as indicated by ending in ’.001’), subsequent <i>image</i> segments will be included automatically.</dd> 
<dt><b><i>path_of_file</i></b></dt> 
<dd>Path of file to extract the contents of. Surround the path in quotes if there is a space in a file or directory name. Use forward slashes.</dd>
</dl> <h2>AUTHOR</h2>
<p>The Sleuth Kit was written by Brian Carrier &lt;carrier@sleuthkit.org&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
