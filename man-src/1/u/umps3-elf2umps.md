---
title: "umps3-elf2umps(1)"
name: "umps3-elf2umps"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umps3-elf2umps/"
description: "umps3-elf2umps – The umps3-elf2umps object file conversion utility"
---

<p>umps3-elf2umps – The umps3-elf2umps object file conversion utility</p> <h2>SYNOPSIS</h2>
<p>umps3-elf2umps [OPTIONS] -k FILE</p><p>umps3-elf2umps [OPTIONS] -b FILE</p><p>umps3-elf2umps [OPTIONS] -a FILE</p><h2>DESCRIPTION</h2>
<p>The command-line umps3-elf2umps utility is used to convert the ELF formatted executable and object files produced by the gcc cross-platform development tools into the .aout, .core, and .rom formatted files required by uMPS3.</p>
<p>A successful conversion will produce a file by the name of file.core.umps, file.rom.umps, or file.aout.umps accordingly.</p>
<p>A .stab file is a text file containing a one-line uMPS3-specific header and the contents of the symbol table from the ELF-formatted input file. It is used by the uMPS3 simulator to map .text and .data locations to their symbolic, i.e. kernel/OS source code, names. Hence the automatic generation of the .stab file whenever a .core file is produced. Since .stab files are text files one can also examine/modify them using traditional text-processing tools.</p>
<p>In addition to its utility in tracking down errors in the umps3-elf2umps program (which hopefully no longer exist), the <i>-v</i> flag is of general interest since it illustrates which ELF sections were found and produced and the resulting header data for .core and .aout files. For .rom files, the <i>-v</i> flag also displays the BIOS code size obtained during file conversion.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Optional flag to produce verbose output during the conversion process.</dd> 
<dt>-m</dt> 
<dd>Optional flag to generate the .stab symbol table map file associated with <i>FILE</i>.</dd> 
<dt>-k</dt> 
<dd>Flag to produce a .core formatted file. This flag can only be used with an executable file. A .stab file is automatically produced with this option.</dd> 
<dt>-b</dt> 
<dd>Flag to produce a .rom formatted file. This flag can only be used with an object file that does not contain relocations.</dd> 
<dt>-a</dt> 
<dd>Flag to produce a .aout formatted file.</dd>
</dl>
<p>This flag can only be used with an executable file.</p> <h2>FILES</h2>
<p><i>FILE</i> is the executable or object file to be converted.</p> <h2>AUTHOR</h2>
<p>Mauro Morsiani</p>
<p>Tomislav Jonjic <i>tjonjic@gmail.com</i></p>
<p>Contributors can be listed on GitHub.</p> <h2>BUGS</h2>
<p>Report issues on GitHub: <i>https://github.com/virtualsquare/umps3</i></p> <h2>SEE ALSO</h2>
<p><b>umps3</b>(1), <b>umps3-mkdev</b>(1), <b>umps3-objdump</b>(1)</p>
<p>Full documentation at: <i>https://github.com/virtualsquare/umps3</i></p>
<p>Project wiki: <i>https://wiki.virtualsquare.org/#!umps/umps.md</i></p> <h2>COPYRIGHT</h2>
<p>2004, Mauro Morsiani</p>
<p>2010-2011, Tomislav Jonjic <i>tjonjic@gmail.com</i></p>
