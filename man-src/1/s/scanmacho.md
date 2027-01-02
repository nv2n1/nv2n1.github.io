---
title: "scanmacho(1)"
name: "scanmacho"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scanmacho/"
description: "scanmacho – user-space utility to scan Mach-O files"
---

<p>scanmacho – user-space utility to scan Mach-O files</p> <h2>SYNOPSIS</h2>
<pre><code>scanmacho [options] Mach-Os or directories</code></pre><h2>DESCRIPTION</h2>
<p><b>scanmacho</b> is a user-space utility to quickly scan given Mach-Os, directories, or common system paths for different information. This may include Mach-O types, their install_names, etc...</p>
<p>Because Mach-O files can be &quot;fat&quot;, it is possible for a single file to return multiple lines. Each line represents a single architecture, contained in the fat (universal) file. While there are no real restrictions, in practice, the entries can be distinguished by their arch type, e.g. ppc, ppc64, i386, x86_64, arm, ...</p> <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--archives</b></p>
<p>Scan archives (.a files)</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Print all useful/simple info</p>
<p><b>-B</b>, <b>--nobanner</b></p>
<p>Don't display the header</p>
<p><b>-b</b>, <b>--bind</b></p>
<p>Print flags from mach_header</p>
<p><b>-D</b>, <b>--endian</b></p>
<p>Print Mach-O endianness</p>
<p><b>-E</b>, <b>--etype</b> <i>filetype</i></p>
<p>Print only Mach-O files matching specified etype (like MH_EXECUTABLE, MH_DYLIB, etc...)</p>
<p><b>-F</b>, <b>--format</b> <i>FORMAT</i></p>
<p>Use specified format for output; see the <b>FORMAT</b> section for more information.</p>
<p><b>-f</b>, <b>--from</b> <i>FILE</i></p>
<p>Read input stream from specified filename</p>
<p><b>-g</b>, <b>--gmatch</b></p>
<p>Use strncmp to match libraries (use with <b>-N</b>). Or regexp with symbol matching</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show condensed usage and exit</p>
<p><b>-i</b>, <b>--interp</b></p>
<p>Print the interpreter information (LC_LOAD_DYLINKER)</p>
<p><b>-M</b>, <b>--bits</b> <i>BITS</i></p>
<p>Print only Mach-O files matching specified numeric bits (like 32/64)</p>
<p><b>-m</b>, <b>--mount</b></p>
<p>Don't recursively cross mount points</p>
<p><b>-N</b>, <b>--lib</b> <i>INSTALLNAME</i></p>
<p>Find Mach-Os that need the specified INSTALL_NAME</p>
<p><b>-n</b>, <b>--needed</b></p>
<p>Print libraries the Mach-O is linked against (LC_LOAD_DYLIB).</p>
<p><b>-O</b>, <b>--perms</b> <i>PERMS</i></p>
<p>Print only Mach-O files with matching specified octal bits (like 755).</p>
<p><b>-o</b>, <b>--file</b> <i>FILE</i></p>
<p>Write output stream to specified filename.</p>
<p><b>-p</b>, <b>--path</b></p>
<p>Scan all directories in PATH environment.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only output 'bad' things.</p>
<p><b>-R</b>, <b>--recursive</b></p>
<p>Scan directories recursively</p>
<p><b>-r</b>, <b>--rpath</b></p>
<p>Print RPATH encoded in the Mach-O (LC_RPATH)</p>
<p><b>-S</b>, <b>--soname</b></p>
<p>Print the Mach-O's shared library name (install_name).</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose (can be used more than once)</p>
<p><b>-y</b>, <b>--symlink</b></p>
<p>Don't scan symlinks</p>
<p><b>-Z</b>, <b>--size</b> <i>SIZE</i></p>
<p>Print Mach-O file size</p> <h2>FORMAT</h2>
<p>The format string is much like a printf string in that it is a literal string with flags requesting different information. For example, you could use a format string and expect the following results.</p>
 <pre>  # <b>scanmacho</b> <b>-BF</b> &quot;file %f needs %n; funky time&quot; /bin/bash
  file bash needs /usr/lib/libncurses.5.4.dylib,/usr/lib/libSystem.B.dylib; funky time
 </pre> <p>Note that when you use a format string, generally information related flags should be omitted. In other words, you do not want to try and request NEEDED output (<b>-n</b>) and try to specify a format output at the same time as these operations are mutually exclusive. Each information related flag has an equivalent conversion specifier, so use those instead. You can of course continue to use non-information related flags (such as <b>--verbose</b>).</p>
<p>There are three characters that introduce conversion specifiers.</p>
<p>• <b>%</b> - replace with info</p>

<dl> 
<dt>•</dt> 
<dd><b>#</b> - silent boolean match  </dd> 
<dt>•</dt> 
<dd><b>+</b> - verbose match</dd>
</dl>
<p>And there are a number of conversion specifiers. We try to match up the specifier with corresponding option.</p>
<p>• <b>a</b> - arch type</p>

<dl> 
<dt>•</dt> 
<dd><b>b</b> - mach_header flags  </dd> 
<dt>•</dt> 
<dd><b>D</b> - endian  </dd> 
<dt>•</dt> 
<dd><b>F</b> - long filename  </dd> 
<dt>•</dt> 
<dd><b>f</b> - short filename  </dd> 
<dt>•</dt> 
<dd><b>i</b> - dyld  </dd> 
<dt>•</dt> 
<dd><b>M</b> - CPU_TYPE class  </dd> 
<dt>•</dt> 
<dd><b>N</b> - specified needed  </dd> 
<dt>•</dt> 
<dd><b>n</b> - needed libraries  </dd> 
<dt>•</dt> 
<dd><b>p</b> - filename (minus search)  </dd> 
<dt>•</dt> 
<dd><b>o</b> - mh_type  </dd> 
<dt>•</dt> 
<dd><b>O</b> - perms  </dd> 
<dt>•</dt> 
<dd><b>r</b> - rpaths  </dd> 
<dt>•</dt> 
<dd><b>S</b> - install_name  </dd>
</dl> <h2>MACH-O FILETYPES</h2>
<p>You can narrow your search by specifying the Mach-O object file type. The commandline option takes the symbolic type name. Multiple values can be passed comma separated. Example -E MH_EXECUTE,MH_DYLIB</p>
<p>Here is the normal list available for your pleasure.</p>
<p>• <b>MH_OBJECT</b> - intermediate object file (.o)</p>

<dl> 
<dt>•</dt> 
<dd><b>MH_EXECUTE</b> - standard executable program  </dd> 
<dt>•</dt> 
<dd><b>MH_BUNDLE</b> - dlopen plugin (.bundle)  </dd> 
<dt>•</dt> 
<dd><b>MH_DYLIB</b> - dynamic shared library (.dylib)  </dd> 
<dt>•</dt> 
<dd><b>MH_PRELOAD</b> - executable not loaded by Mac OS X kernel (ROM)  </dd> 
<dt>•</dt> 
<dd><b>MH_CORE</b> - program crash core file  </dd> 
<dt>•</dt> 
<dd><b>MH_DYLINKER</b> - dynamic linker shared library (dyld)  </dd> 
<dt>•</dt> 
<dd><b>MH_DYLIB_STUB</b> - shared library stub for static only, no sections  </dd> 
<dt>•</dt> 
<dd><b>MH_DSYM</b> - debug symbols file (in .dSYM dir)  </dd>
</dl> <h2>MACH-O BITS</h2>
<p>You can also narrow your search by specifying the Mach-O bitsize. Specify the numeric value.</p>
<p>• <b>32</b> - 32bit mach_header</p>

<dl> 
<dt>•</dt> 
<dd><b>64</b> - 64bit mach_header_64  </dd>
</dl> <h2>HOMEPAGE</h2>
<p><b>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</b></p> <h2>REPORTING BUGS</h2>
<p>Please include as much information as possible (using any available debugging options) and send bug reports to the maintainers (see the <b>AUTHORS</b> section). Please use the Gentoo bugzilla at <b>https://bugs.gentoo.org/</b> if possible.</p> <h2>SEE ALSO</h2>
<p><b>chpax</b>(1), <b>dumpelf</b>(1), <b>paxctl</b>(1), <b>pspax</b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), <b>scanelf</b>(1), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p> <h2>AUTHORS</h2>
<p><b>Ned Ludd</b> &lt;solar@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Mike Frysinger</b> &lt;vapier@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Fabian Groffen</b> &lt;grobian@gentoo.org&gt;</p>
<p>Mach-O Maintainer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</dd> 
<dt> 2.</dt> 
<dd>https://bugs.gentoo.org/</dd>
</dl>
