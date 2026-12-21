---
title: "iconvconfig(8)"
name: "iconvconfig"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iconvconfig/"
description: "iconvconfig – create iconv module configuration cache"
---

<p>iconvconfig – create iconv module configuration cache</p> <h2>SYNOPSIS</h2>
<pre><code>iconvconfig [options] [directory]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) function internally uses <i>gconv</i> modules to convert to and from a character set. A configuration file is used to determine the needed modules for a conversion. Loading and parsing such a configuration file would slow down programs that use <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), so a caching mechanism is employed.</p>
<p>The <b>iconvconfig</b> program reads iconv module configuration files and writes a fast-loading gconv module configuration cache file.</p>
<p>In addition to the system provided gconv modules, the user can specify custom gconv module directories with the environment variable <b>GCONV_PATH</b>. However, iconv module configuration caching is used only when the environment variable <b>GCONV_PATH</b> is not set.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nostdlib</b></dt> 
<dd>Do not search the system default gconv directory, only the directories provided on the command line.</dd> 
<dt><b>--output=</b><i>outputfile</i></dt> 
 
<dt><b>-o </b><i>outputfile</i></dt> 
<dd>Use <i>outputfile</i> for output instead of the system default cache location.</dd> 
<dt><b>--prefix=</b><i>pathname</i></dt> 
<dd>Set the prefix to be prepended to the system pathnames. See FILES, below. By default, the prefix is empty. Setting the prefix to <i>foo</i>, the gconv module configuration would be read from <i>foo/usr/lib/gconv/gconv-modules</i> and the cache would be written to <i>foo/usr/lib/gconv/gconv-modules.cache</i>.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Print a usage summary and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage summary and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the version number, license, and disclaimer of warranty for <b>iconv</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Zero on success, nonzero on errors.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/gconv</i></dt> 
<dd>Usual default gconv module path.</dd> 
<dt><i>/usr/lib/gconv/gconv-modules</i></dt> 
<dd>Usual system default gconv module configuration file.</dd> 
<dt><i>/usr/lib/gconv/gconv-modules.cache</i></dt> 
<dd>Usual system gconv module configuration cache.</dd>
</dl>
<p>Depending on the architecture, the above files may instead be located at directories with the path prefix <i>/usr/lib64</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3)</p>
