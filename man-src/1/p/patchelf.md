---

title: "patchelf(1)"
name: "patchelf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patchelf/"
description: "patchelf – Modify ELF files"
---

<p>patchelf – Modify ELF files</p>
 <h2>SYNOPSIS</h2>
<pre><code>patchelf OPTION FILE ...</code></pre><h2>DESCRIPTION</h2>
<p>PatchELF is a simple utility for modifying existing ELF executables and libraries. It can change the dynamic loader (&quot;ELF interpreter&quot;) of executables and change the RPATH of executables and libraries.</p>
 <h2>OPTIONS</h2>
<p>The single option given operates on each FILE, editing in place.</p>
<p>Any option taking a string argument can also take a file by prefixing the argument with the @ symbol. See EXAMPLES</p>

<dl> 
<dt>--page-size SIZE</dt> 
<dd>Uses the given page size instead of the default.  </dd> 
<dt>--set-interpreter INTERPRETER</dt> 
<dd>Change the dynamic loader (&quot;ELF interpreter&quot;) of executable given to INTERPRETER.  </dd> 
<dt>--print-interpreter</dt> 
<dd>Prints the ELF interpreter of the executable.  </dd> 
<dt>--print-os-abi</dt> 
<dd>Prints the OS ABI of the executable (EI_OSABI field of an ELF file).  </dd> 
<dt>--set-os-abi ABI</dt> 
<dd>Changes the OS ABI of the executable (EI_OSABI field of an ELF file). The ABI parameter is pretty flexible. For example, you can specify it as a &quot;Linux&quot;, &quot;linux&quot;, or even &quot;lInUx&quot; - all those names will set EI_OSABI field of the ELF header to the value &quot;3&quot;, which corresponds to Linux OS ABI. The same applies to other ABI names - System V, FreeBSD, Solaris, etc.  </dd> 
<dt>--print-soname</dt> 
<dd>Prints DT_SONAME entry of .dynamic section. Raises an error if DT_SONAME doesn't exist.  </dd> 
<dt>--set-soname SONAME</dt> 
<dd>Sets DT_SONAME entry of a library to SONAME.  </dd> 
<dt>--set-rpath RUNPATH</dt> 
<dd>Change the DT_RUNPATH of the executable or library to RUNPATH.  </dd> 
<dt>--add-rpath RUNPATH</dt> 
<dd>Add RUNPATH to the existing DT_RUNPATH of the executable or library.  </dd> 
<dt>--remove-rpath</dt> 
<dd>Removes the DT_RPATH or DT_RUNPATH entry of the executable or library.  </dd> 
<dt>--shrink-rpath</dt> 
<dd>Remove from the DT_RUNPATH or DT_RPATH all directories that do not contain a library referenced by DT_NEEDED fields of the executable or library. <p>For instance, if an executable references one library libfoo.so, has an RPATH &quot;/lib:/usr/lib:/foo/lib&quot;, and libfoo.so can only be found in /foo/lib, then the new RPATH will be &quot;/foo/lib&quot;.</p>  </dd> 
<dt>--allowed-rpath-prefixes PREFIXES</dt> 
<dd>Combined with the &quot;--shrink-rpath&quot; option, this can be used for further rpath tuning. For instance, if an executable has an RPATH &quot;/tmp/build-foo/.libs:/foo/lib&quot;, it is probably desirable to keep the &quot;/foo/lib&quot; reference instead of the &quot;/tmp&quot; entry.  </dd> 
<dt>--print-rpath</dt> 
<dd>Prints the DT_RUNPATH or DT_RPATH for an executable or library.  </dd> 
<dt>--force-rpath</dt> 
<dd>Forces the use of the obsolete DT_RPATH in the file instead of DT_RUNPATH. By default DT_RPATH is converted to DT_RUNPATH.  </dd> 
<dt>--add-needed LIBRARY</dt> 
<dd>Adds a declared dependency on a dynamic library (DT_NEEDED). This option can be given multiple times.  </dd> 
<dt>--replace-needed LIB_ORIG LIB_NEW</dt> 
<dd>Replaces a declared dependency on a dynamic library with another one (DT_NEEDED). This option can be given multiple times.  </dd> 
<dt>--remove-needed LIBRARY</dt> 
<dd>Removes a declared dependency on LIBRARY (DT_NEEDED entry). This option can be given multiple times.  </dd> 
<dt>--print-needed</dt> 
<dd>Prints all DT_NEEDED entries of the executable.  </dd> 
<dt>--no-default-lib</dt> 
<dd>Marks the object so that the search for dependencies of this object will ignore any default library search paths.  </dd> 
<dt>--no-sort</dt> 
<dd>Do not sort program headers or section headers. This is useful when debugging patchelf, because it makes it easier to read diffs of the output of &quot;readelf -a&quot;.  </dd> 
<dt>--add-debug-tag</dt> 
<dd>Adds DT_DEBUG tag to the .dynamic section if not yet present in an ELF object. A shared library (-shared) by default does not receive DT_DEBUG tag. This means that when a shared library has an entry point (so that it can be run as an executable), the debugger does not connect to it correctly and symbols are not resolved.  </dd> 
<dt>--print-execstack</dt> 
<dd>Prints the state of the executable flag of the GNU_STACK program header, if present.  </dd> 
<dt>--clear-execstack</dt> 
<dd>Clears the executable flag of the GNU_STACK program header, or adds a new header.  </dd> 
<dt>--set-execstack</dt> 
<dd>Sets the executable flag of the GNU_STACK program header, or adds a new header.  </dd> 
<dt>--rename-dynamic-symbols NAME_MAP_FILE</dt> 
<dd>Renames dynamic symbols. The name map file should contain lines with the old and the new name separated by spaces like this: <p>old_name new_name</p> <p>Symbol names do not contain version specifier that are also shown in the output of the nm -D command from binutils. So instead of the name write@GLIBC_2.2.5 it is just write.</p>  </dd> 
<dt>--output FILE</dt> 
<dd>Set the output file name. If not specified, the input will be modified in place.  </dd> 
<dt>--debug</dt> 
<dd>Prints details of the changes made to the input file.  </dd> 
<dt>--version</dt> 
<dd>Shows the version of patchelf.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To use the contents on an external file as a parameter:</p>

<p>$ patchelf a.out --add-rpath @/tmp/generated-rpath.bin</p>
<p>To change the RPATH of a binary. Note that <b>$ORIGIN</b> is a special symbol used by the loader, so must be quoted.</p>

<p>patchelf --set-rpath '$ORIGIN/../lib64' a.out</p>

 <h2>AUTHOR</h2>
<p>Eelco Dolstra &lt;e.dolstra@tudelft.nl&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-elf/">elf</a></b>(5), <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8)</p>
