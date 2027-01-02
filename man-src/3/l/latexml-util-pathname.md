---
title: "LaTeXML::Util::Pathname(3)"
name: "latexml-util-pathname"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-util-pathname/"
description: "\"LaTeXML::Util::Pathname\" – portable pathname and file-system utilities"
---

<p>&quot;LaTeXML::Util::Pathname&quot; – portable pathname and file-system utilities</p> <h2>DESCRIPTION</h2>
<p>This module combines the functionality File::Spec and File::Basename to give a consistent set of filename utilities for LaTeXML. A pathname is represented by a simple string.</p> <h3>Pathname Manipulations</h3>
<dl> 
<dt>&quot;$path = pathname_make(%peices);&quot;</dt> 
<dd>Constructs a pathname from the keywords in pieces <br/> dir : directory <br/> name : the filename (possibly with extension) <br/> type : the filename extension</dd> 
<dt>&quot;($dir,$name,$type) = pathname_split($path);&quot;</dt> 
<dd>Splits the pathname $path into the components: directory, name and type.</dd> 
<dt>&quot;$path = pathname_canonical($path);&quot;</dt> 
<dd>Canonicallizes the pathname $path by simplifying repeated slashes, dots representing the current or parent directory, etc.</dd> 
<dt>&quot;$dir = pathname_directory($path);&quot;</dt> 
<dd>Returns the directory component of the pathname $path.</dd> 
<dt>&quot;$name = pathname_name($path);&quot;</dt> 
<dd>Returns the name component of the pathname $path.</dd> 
<dt>&quot;$type = pathname_type($path);&quot;</dt> 
<dd>Returns the type component of the pathname $path.</dd> 
<dt>&quot;$path = pathname_concat($dir,$file);&quot;</dt> 
<dd>Returns the pathname resulting from concatenating the directory $dir and filename $file.</dd> 
<dt>&quot;$boole = pathname_is_absolute($path);&quot;</dt> 
<dd>Returns whether the pathname $path appears to be an absolute pathname.</dd> 
<dt>&quot;$boole = pathname_is_url($path);&quot;</dt> 
<dd>Returns whether the pathname $path appears to be a url, rather than local file.</dd> 
<dt>&quot;$boole = pathname_is_literaldata($path);&quot;</dt> 
<dd>Returns whether the pathname $path is actually a blob of literal data, with a leading &quot;literal:&quot; protocol.</dd> 
<dt>&quot;$boole = pathname_is_raw($path);&quot;</dt> 
<dd>Check if pathname indicates a raw TeX source or definition file.</dd> 
<dt>&quot;$rel = pathname_is_contained($path,$base);&quot;</dt> 
<dd>Checks whether $path is underneath the directory $base; if so it returns the pathname $path relative to $base; otherwise returns undef.</dd> 
<dt>&quot;$path = pathname_relative($path,$base);&quot;</dt> 
<dd>If $path is an absolute, non-URL pathname, returns the pathname relative to the directory $base, otherwise simply returns the canonical form of $path.</dd> 
<dt>&quot;$path = pathname_absolute($path,$base);&quot;</dt> 
<dd>Returns the absolute pathname resulting from interpretting $path relative to the directory $base. If $path is already absolute, it is returned unchanged.</dd> 
<dt>&quot;$relative_url = pathname_to_url($path);&quot;</dt> 
<dd>Creates a local, relative URL for a given pathname, also ensuring proper path separators on non-Unix systems.</dd>
</dl> <h3>File System Operations</h3>
<dl> 
<dt>&quot;$modtime = pathname_timestamp($path);&quot;</dt> 
<dd>Returns the modification time of the file named by $path, or undef if the file does not exist.</dd> 
<dt>&quot;$path = pathname_cwd();&quot;</dt> 
<dd>Returns the current working directory.</dd> 
<dt>&quot;$dir = pathname_mkdir($dir);&quot;</dt> 
<dd>Creates the directory $dir and all missing ancestors. It returns $dir if successful, else undef.</dd> 
<dt>&quot;$dest = pathname_copy($source,$dest);&quot;</dt> 
<dd>Copies the file $source to $dest if needed; ie. if $dest is missing or older than $source. It preserves the timestamp of $source.</dd> 
<dt>&quot;$path = pathname_find($name,%options);&quot;</dt> 
<dd>Finds the first file named $name that exists and that matches the specification in the keywords %options. An absolute pathname is returned. <p>If $name is not already an absolute pathname, then the option &quot;paths&quot; determines directories to recursively search. It should be a list of pathnames, any relative paths are interpreted relative to the current directory. If &quot;paths&quot; is omitted, then the current directory is searched.</p> <p>If the option &quot;installation_subdir&quot; is given, it indicates, in addition to the above, a directory relative to the LaTeXML installation directory to search. This allows files included with the distribution to be found.</p> <p>The &quot;types&quot; option specifies a list of filetypes to search for. If not supplied, then the filename must match exactly. The type &quot;*&quot; matches any extension.</p> </dd> 
<dt>&quot;@paths = pathname_findall($name,%options);&quot;</dt> 
<dd>Like &quot;pathname_find&quot;, but returns <i>all</i> matching (absolute) paths that exist.</dd> 
<dt>&quot;$path = pathname_kpsewhich(@names);&quot;</dt> 
<dd>Attempt to find a candidate name via the external &quot;kpsewhich&quot; capability of the system's TeX toolchain. If &quot;kpsewhich&quot; is not available, or the file is not found, returns a Perl undefined value.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
