---
title: "File::File::Rename(3)"
name: "file-file-rename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-file-rename/"
description: "File::Rename – Perl extension for renaming multiple files"
---

<p>File::Rename – Perl extension for renaming multiple files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Rename qw(rename);          # hide CORE::rename
  rename \@ARGV, sub { s/\.pl\z/.pm/ }, 1;
  use File::Rename;
  File::Rename::rename \@ARGV, '$_ = lc';
  use File::Rename qw(:config no_require_order);</code></pre><h2>DESCRIPTION</h2> <h3>USE OPTIONS</h3>
<p>Parameters to &quot;use File::Rename&quot; consists of functions to be imported and configuration options.</p>
<p>The only exported function is rename(). The configuation options are preceded by :config, and are passed to File::Rename::Options.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>&quot;rename( FILES, CODE [, VERBOSE])&quot;</dt> 
<dd>rename FILES using CODE, if FILES is empty read list of files from stdin</dd> 
<dt>&quot;rename_files( CODE, VERBOSE, FILES)&quot;</dt> 
<dd>rename FILES using CODE</dd> 
<dt>&quot;rename_list( CODE, VERBOSE, HANDLE [, FILENAME])&quot;</dt> 
<dd>rename a list of file read from HANDLE, using CODE</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt>FILES</dt> 
<dd>List of files to be renamed, for &quot;rename&quot; must be an ARRAY reference</dd> 
<dt>CODE</dt> 
<dd>Subroutine to change file names, for &quot;rename&quot; can be a string, otherwise it is a code reference</dd> 
<dt>VERBOSE</dt> 
<dd>Flag for printing names of files successfully renamed, optional for &quot;rename&quot;</dd> 
<dt>HANDLE</dt> 
<dd>Filehandle to read file names to be renames</dd> 
<dt>FILENAME (Optional)</dt> 
<dd>Name of file that HANDLE reads from</dd>
</dl> <h3>HASH</h3>
<p>Either CODE or VERBOSE can be a HASH of options.</p>
<p>If CODE is a HASH, VERBOSE is ignored and CODE is supplied by the <b>_code</b> key.</p>
<p>Other options are</p>
<dl> 
<dt><b>verbose</b></dt> 
<dd>As VERBOSE above, provided by <b>-v</b>.</dd> 
<dt><b>input_null</b></dt> 
<dd>Input separator \0 when reading file names from stdin.</dd> 
<dt><b>no_action</b></dt> 
<dd>Print names of files to be renamed, but do not rename (i.e. take no action), provided by <b>-n</b>.</dd> 
<dt><b>over_write</b></dt> 
<dd>Allow files to be over-written by the renaming, provided by <b>-f</b>.</dd> 
<dt><b>filename_only</b></dt> 
<dd>Only apply renaming to the filename component of the path, provided by <b>-d</b>.</dd> 
<dt><b>show_help</b></dt> 
<dd>Print help, provided by <b>-h</b>.</dd> 
<dt><b>show_manual</b></dt> 
<dd>Print manual page, provided by <b>-m</b>.</dd> 
<dt><b>show_version</b></dt> 
<dd>Print version number, provided by <b>-V</b>.</dd> 
<dt><b>unicode_strings</b></dt> 
<dd>Enable unicode_strings feature, provided by <b>-u</b>.</dd> 
<dt><b>encoding</b></dt> 
<dd>Encoding for filenames, provided by <b>-u</b>.</dd>
</dl> <h3>EXPORT</h3>
<p>rename</p> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mv/">mv</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-rename/">rename</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Robin Barker &lt;RMBarker@cpan.org&gt;</p> <h2>Acknowledgements</h2>
<p>Based on code from Larry Wall.</p>
<p>Options <b>-e</b>, <b>-f</b>, <b>-n</b> suggested by more recent code written by Aristotle Pagaltzis.</p> <h2>DIAGNOSTICS</h2>
<p>Errors from the code argument are not trapped.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004, 2005, 2006, 2011, 2018, 2021, 2022, 2023 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
