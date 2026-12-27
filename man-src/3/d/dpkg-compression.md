---
title: "Dpkg::Compression(3)"
name: "dpkg-compression"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-compression/"
description: "Dpkg::Compression – simple database of available compression methods"
---

<p>Dpkg::Compression – simple database of available compression methods</p> <h2>DESCRIPTION</h2>
<p>This modules provides a few public functions and a public regex to interact with the set of supported compression methods.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>@list = <b>compression_get_list()</b></dt> 
<dd>Returns a list of supported compression methods (sorted alphabetically).</dd> 
<dt>compression_is_supported($comp)</dt> 
<dd>Returns a boolean indicating whether the give compression method is known and supported.</dd> 
<dt>compression_guess_from_filename($filename)</dt> 
<dd>Returns the compression method that is likely used on the indicated filename based on its file extension.</dd> 
<dt>$regex = <b>compression_get_file_extension_regex()</b></dt> 
<dd>Returns a regex that matches a file extension of a file compressed with one of the supported compression methods.</dd> 
<dt>$ext = compression_get_file_extension($comp)</dt> 
<dd>Return the file extension for the compressor $comp.</dd> 
<dt>$comp = <b>compression_get_default()</b></dt> 
<dd>Return the default compression method. It is &quot;xz&quot; unless <b>compression_set_default()</b> has been used to change it.</dd> 
<dt>compression_set_default($comp)</dt> 
<dd>Change the default compression method. Errors out if the given compression method is not supported.</dd> 
<dt>$level = <b>compression_get_default_level()</b></dt> 
<dd>Return the global default compression level used when compressing data if it has been set, otherwise the default level for the default compressor. <p>It's &quot;9&quot; for &quot;gzip&quot; and &quot;bzip2&quot;, &quot;6&quot; for &quot;xz&quot; and &quot;lzma&quot;, unless <b>compression_set_default_level()</b> has been used to change it.</p> </dd> 
<dt>compression_set_default_level($level)</dt> 
<dd>Change the global default compression level. Passing undef as the level will reset it to the global default compressor specific default, otherwise errors out if the level is not valid (see <b>compression_is_valid_level()</b>).</dd> 
<dt>$level = compression_get_level($comp)</dt> 
<dd>Return the compression level used when compressing data with a specific compressor. The value returned is the specific compression level if it has been set, otherwise the global default compression level if it has been set, falling back to the specific default compression level.</dd> 
<dt>compression_set_level($comp, $level)</dt> 
<dd>Change the compression level for a specific compressor. Passing undef as the level will reset it to the specific default compressor level, otherwise errors out if the level is not valid (see <b>compression_is_valid_level()</b>).</dd> 
<dt>compression_is_valid_level($level)</dt> 
<dd>Returns a boolean indicating whether $level is a valid compression level (it must be either a number between 1 and 9 or &quot;fast&quot; or &quot;best&quot;)</dd> 
<dt>$threads = <b>compression_get_threads()</b></dt> 
<dd>Return the number of threads to use for compression and decompression.</dd> 
<dt>compression_set_threads($threads)</dt> 
<dd>Change the threads to use for compression and decompression. Passing &quot;undef&quot; or <b>0</b> requests to use automatic mode, based on the current CPU cores on the system.</dd> 
<dt>@exec = compression_get_cmdline_compress($comp)</dt> 
<dd>Returns a list ready to be passed to <b>exec()</b>, its first element is the program name for compression and the following elements are parameters for the program. <p>When executed the program will act as a filter between its standard input and its standard output.</p> </dd> 
<dt>@exec = compression_get_cmdline_decompress($comp)</dt> 
<dd>Returns a list ready to be passed to <b>exec()</b>, its first element is the program name for decompression and the following elements are parameters for the program. <p>When executed the program will act as a filter between its standard input and its standard output.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 3.00 (dpkg 1.23.6)</h3>
<p>Remove function: <b>compression_get_property()</b>.</p> <h3>Version 2.01 (dpkg 1.21.14)</h3>
<p>New functions: <b>compression_get_file_extension()</b>, <b>compression_get_level()</b>, <b>compression_set_level()</b>, <b>compression_get_cmdline_compress()</b>, <b>compression_get_cmdline_decompress()</b>, <b>compression_get_threads()</b> and <b>compression_set_threads()</b>.</p>
<p>Deprecated functions: <b>compression_get_property()</b>.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Hide variables: $default_compression, $default_compression_level and $compression_re_file_ext.</p> <h3>Version 1.02 (dpkg 1.17.2)</h3>
<p>New function: <b>compression_get_file_extension_regex()</b></p>
<p>Deprecated variables: $default_compression, $default_compression_level and $compression_re_file_ext</p> <h3>Version 1.01 (dpkg 1.16.1)</h3>
<p>Default compression level is not global any more, it is per compressor type.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
