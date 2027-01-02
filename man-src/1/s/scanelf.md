---
title: "scanelf(1)"
name: "scanelf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scanelf/"
description: "scanelf – user-space utility to scan ELF files"
---

<p>scanelf – user-space utility to scan ELF files</p> <h2>SYNOPSIS</h2>
<pre><code>scanelf [options] ELFs or directories</code></pre><h2>DESCRIPTION</h2>
<p><b>scanelf</b> is a user-space utility to quickly scan given ELFs, directories, or common system paths for different information. This may include ELF types, their PaX markings, TEXTRELs, etc...</p> <h2>OPTIONS</h2>
<p><b>-A</b>, <b>--archives</b></p>
<p>Scan archives (.a files)</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Print all useful/simple info</p>
<p><b>-B</b>, <b>--nobanner</b></p>
<p>Don't display the header</p>
<p><b>-b</b>, <b>--bind</b></p>
<p>Print symbol binding information (lazy or now)</p>
<p><b>-D</b>, <b>--endian</b></p>
<p>Print ELF endianness (big/little/...)</p>
<p><b>-E</b>, <b>--etype</b> <i>ETYPE</i></p>
<p>Print only ELF files matching specified etype (like ET_DYN, ET_EXEC, etc...)</p>
<p><b>-e</b>, <b>--header</b></p>
<p>Print GNU_STACK markings</p>
<p><b>-F</b>, <b>--format</b> <i>FORMAT</i></p>
<p>Use specified format for output; see the <b>FORMAT</b> section for more information</p>
<p><b>-f</b>, <b>--from</b> <i>FILE</i></p>
<p>Read input stream from specified filename</p>
<p><b>-g</b>, <b>--gmatch</b></p>
<p>Use strncmp to match libraries (use with <b>-N</b>). Or regexp with symbol matching</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show condensed usage and exit</p>
<p><b>-I</b>, <b>--osabi</b></p>
<p>Print OSABI</p>
<p><b>-i</b>, <b>--interp</b></p>
<p>Print the interpreter information (.interp/PT_INTERP)</p>
<p><b>-k</b>, <b>--section</b> <i>SECTION</i></p>
<p>Find ELFs with the specified section. May be specified multiple times to match multiple sections simultaneously. See <b>SECTION MATCHING</b> for more info.</p>
<p><b>-L</b>, <b>--ldcache</b></p>
<p>Utilize ld.so.cache information (use with <b>-r</b>/<b>-n</b>)</p>
<p><b>-l</b>, <b>--ldpath</b></p>
<p>Scan all directories in /etc/ld.so.conf</p>
<p><b>-M</b>, <b>--bits</b> <i>BITS</i></p>
<p>Print only ELF files matching specified numeric bits (like 32/64)</p>
<p><b>-m</b>, <b>--mount</b></p>
<p>Don't recursively cross mount points</p>
<p><b>-N</b>, <b>--lib</b> <i>SONAME</i></p>
<p>Find ELFs that need the specified SONAME. May be specified multiple times to match multiple SONAMEs simultaneously. See <b>SONAME MATCHING</b> for more info.</p>
<p><b>-n</b>, <b>--needed</b></p>
<p>Print libraries the ELF is linked against (DT_NEEDED)</p>
<p><b>-O</b>, <b>--perms</b> <i>PERMS</i></p>
<p>Print only ELF files with matching specified octal bits (like 755)</p>
<p><b>-o</b>, <b>--file</b> <i>FILE</i></p>
<p>Write output stream to specified filename</p>
<p><b>-p</b>, <b>--path</b></p>
<p>Scan all directories in PATH environment</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only output 'bad' things</p>
<p><b>-R</b>, <b>--recursive</b></p>
<p>Scan directories recursively</p>
<p><b>-r</b>, <b>--rpath</b></p>
<p>Print runpaths encoded in the ELF (DT_RPATH/DT_RUNPATH)</p>
<p><b>-S</b>, <b>--soname</b></p>
<p>Print the ELF's shared library name (DT_SONAME)</p>
<p><b>-s</b>, <b>--symbol</b> <i>SYMBOL</i></p>
<p>Find the specified symbol; see <b>SYMBOL MATCHING</b> for more info</p>
<p><b>-T</b>, <b>--textrels</b></p>
<p>Locate cause of TEXTRELs via objdump</p>
<p><b>-t</b>, <b>--textrel</b></p>
<p>Print TEXTREL information</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose (can be used more than once)</p>
<p><b>-X</b>, <b>--fix</b></p>
<p>Try and 'fix' bad things (use with <b>-r</b>/<b>-e</b>)</p>
<p><b>-x</b>, <b>--pax</b></p>
<p>Print PaX markings</p>
<p><b>-Y</b>, <b>--eabi</b></p>
<p>Print EABI (only matters for a few architectures)</p>
<p><b>-y</b>, <b>--symlink</b></p>
<p>Don't scan symlinks</p>
<p><b>-Z</b>, <b>--size</b> <i>SIZE</i></p>
<p>Print ELF file size</p>
<p><b>-z</b>, <b>--setpax</b> <i>FLAGS</i></p>
<p>Sets EI_PAX/PT_PAX_FLAGS to specified flags (use with <b>-Xx</b>)</p>
<p><b>--use-ldpath</b></p>
<p>Use the ld.so.conf paths to find the full path to libraries (use in conjunction with --needed).</p>
<p><b>--root</b> <i>PATH</i></p>
<p>Search the specified root tree instead of /. Generally paired with options like -l or -p. This implicitly treats all paths specified on the command line as relative to the root, so be sure to omit it if you are explicitly listing ELFs.</p>
<p><b>--ldcache</b> <i>PATH</i></p>
<p>Use specified path instead of /etc/ld.so.cache. Generally paired with options like -L or -n.</p> <h2>FORMAT</h2>
<p>The format string is much like a printf string in that it is a literal string with flags requesting different information. For example, you could use a format string and expect the following results.</p>
 <pre>  # <b>scanelf</b> <b>-BF</b> &quot;file %f needs %n; funky time&quot; /bin/bash
  file bash needs libncurses.so.5,libdl.so.2,libc.so.6; funky time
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
<p>• <b>a</b> - machine (EM) type</p>

<dl> 
<dt>•</dt> 
<dd><b>b</b> - bind flags  </dd> 
<dt>•</dt> 
<dd><b>e</b> - program headers  </dd> 
<dt>•</dt> 
<dd><b>D</b> - endian  </dd> 
<dt>•</dt> 
<dd><b>I</b> - osabi  </dd> 
<dt>•</dt> 
<dd><b>Y</b> - eabi  </dd> 
<dt>•</dt> 
<dd><b>F</b> - long filename  </dd> 
<dt>•</dt> 
<dd><b>f</b> - short filename  </dd> 
<dt>•</dt> 
<dd><b>i</b> - interp  </dd> 
<dt>•</dt> 
<dd><b>k</b> - section  </dd> 
<dt>•</dt> 
<dd><b>M</b> - EI class  </dd> 
<dt>•</dt> 
<dd><b>N</b> - specified needed  </dd> 
<dt>•</dt> 
<dd><b>n</b> - needed libraries  </dd> 
<dt>•</dt> 
<dd><b>p</b> - filename (minus search)  </dd> 
<dt>•</dt> 
<dd><b>o</b> - etype  </dd> 
<dt>•</dt> 
<dd><b>O</b> - perms  </dd> 
<dt>•</dt> 
<dd><b>r</b> - runpaths  </dd> 
<dt>•</dt> 
<dd><b>S</b> - SONAME  </dd> 
<dt>•</dt> 
<dd><b>s</b> - symbol  </dd> 
<dt>•</dt> 
<dd><b>T</b> - all textrels  </dd> 
<dt>•</dt> 
<dd><b>t</b> - textrel status  </dd> 
<dt>•</dt> 
<dd><b>x</b> - pax flags  </dd>
</dl> <h2>SYMBOL MATCHING</h2>
<p>The string specified takes the form <b>[%[modifiers]%][[+-]&lt;symbol name&gt;][,[.....]]</b>.</p>
<p>If the <b>symbol name</b> is empty, then all symbols are matched.</p>
<p>If the <b>symbol name</b> is a glob (&quot;<b>*</b>&quot;), then all symbols are dumped in a debug format. Do not rely on the structure of this output as it changes whenever we feel like it.</p>
<p>If the first char of the symbol name is a plus (&quot;<b>+</b>&quot;), then only match defined symbols. If it's a minus (&quot;<b>-</b>&quot;), only match undefined symbols. When we say &quot;defined&quot;, we mean the symbol is defined in the ELF vs having an external reference.</p>
<p>Putting modifiers in between the percent signs (&quot;<b>%</b>&quot;) allows for more in depth filters. There are groups of modifiers. If you don't specify a member of a group, then all types in that group are matched.</p>
<p>• <b>STT group</b> (symbol type)</p>

<dl> 
<dt>•</dt> 
<dd><b>n</b> - STT_NOTYPE  </dd> 
<dt>•</dt> 
<dd><b>o</b> - STT_OBJECT  </dd> 
<dt>•</dt> 
<dd><b>f</b> - STT_FUNC  </dd> 
<dt>•</dt> 
<dd><b>F</b> - STT_FILE  </dd> 
<dt>•</dt> 
<dd><b>STB group</b> (symbol binding)  </dd> 
<dt>•</dt> 
<dd><b>l</b> - STB_LOCAL  </dd> 
<dt>•</dt> 
<dd><b>g</b> - STB_GLOBAL  </dd> 
<dt>•</dt> 
<dd><b>w</b> - STB_WEAK  </dd> 
<dt>•</dt> 
<dd><b>STV group</b> (symbol visibility)  </dd> 
<dt>•</dt> 
<dd><b>p</b> - STV_DEFAULT  </dd> 
<dt>•</dt> 
<dd><b>i</b> - STV_INTERNAL  </dd> 
<dt>•</dt> 
<dd><b>h</b> - STV_HIDDEN  </dd> 
<dt>•</dt> 
<dd><b>P</b> - STV_PROTECTED  </dd> 
<dt>•</dt> 
<dd><b>SHN group</b> (section header)  </dd> 
<dt>•</dt> 
<dd><b>d</b> - defined  </dd> 
<dt>•</dt> 
<dd><b>u</b> - SHN_UNDEF  </dd> 
<dt>•</dt> 
<dd><b>a</b> - SHN_ABS  </dd> 
<dt>•</dt> 
<dd><b>c</b> - SHN_COMMON</dd>
</dl>
<p>You can search for multiple symbols simultaneously by using a comma (&quot;<b>,</b>&quot;) to separate different searches. Every symbol that matches will be displayed while unmatched symbols will not.</p> <h2>ELF ETYPES</h2>
<p>You can narrow your search by specifying the ELF object file type (ETYPE). The commandline option takes the numeric value and or symbolic type. Multiple values can be passed comma separated. Example -E ET_EXEC,ET_DYN,1</p>
<p>Here is the normal list available for your pleasure. You of course are free to specify any numeric value you want.</p>
<p>• <b>0 - ET_NONE</b> - unknown type</p>

<dl> 
<dt>•</dt> 
<dd><b>1 - ET_REL</b> - relocatable file  </dd> 
<dt>•</dt> 
<dd><b>2 - ET_EXEC</b> - executable file  </dd> 
<dt>•</dt> 
<dd><b>3 - ET_DYN</b> - shared object  </dd> 
<dt>•</dt> 
<dd><b>4 - ET_CORE</b> - core file  </dd>
</dl> <h2>ELF BITS</h2>
<p>You can also narrow your search by specifying the ELF bitsize. Again, specify the numeric value or the symbolic define.</p>
<p>• <b>32 - ELFCLASS32</b> - 32bit ELFs</p>

<dl> 
<dt>•</dt> 
<dd><b>64 - ELFCLASS64</b> - 64bit ELFs  </dd>
</dl> <h2>SECTION MATCHING</h2>
<p>A <b>!</b> prefix will only show ELF's that do not have the specified section.</p> <h2>NEEDED SONAME MATCHING</h2>
<p>A <b>!</b> prefix will only show ELF's that do not depend on the specified library.</p> <h2>HOMEPAGE</h2>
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
