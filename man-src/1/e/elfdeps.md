---
title: "elfdeps(1)"
name: "elfdeps"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elfdeps/"
description: "elfdeps – Dependency generator for ELF binaries"
---

<p><b>elfdeps</b> - Dependency generator for ELF binaries</p> <h2>SYNOPSIS</h2>
<p>elfdeps &lt;operation&gt; [options]</p><p>elfdeps &lt;operation&gt; [options] [FILE] ...</p><h2>DESCRIPTION</h2>
<p><b>elfdeps</b> is a <i>dependency generator</i> for ELF executables and dynamic shared object (DSO) files. The filenames can be received on the standard input (when used as a generator), or command line arguments for testing convenience.</p>
<p><b>elfdeps</b> encodes information stored in ELF files into a format suitable for use in RPM dependencies. The main interest areas are <b>DT_SONAME</b>, <b>DT_NEEDED</b> fields of the <b>SHT_DYNAMIC</b> section, and symbol versioning information in the <b>SHT_GNU_verdef</b> and <b>SHT_GNU_verneed</b> sections.</p>
<p><b>elfdeps</b> is not normally invoked directly, but doing so can be useful for troubleshooting dependency generation and developing new dependency generators. The installation directory of <b>elfdeps</b> can be determined with <b>rpm -E &quot;%{_rpmconfigdir}&quot;</b>.</p>
<p>This man page describes the options specific to this generator, see <b>rpm-dependency-generators</b>(7) for information about the overall mechanism.</p> <h2>OPERATIONS</h2>
<p><b>-P</b>, <b>--provides</b>,</p>
<p>Print the provides dependencies.</p>
<p><b>-R</b>, <b>--requires</b></p>
<p>Print the requires dependencies.</p> <h2>ARGUMENTS</h2>
<p><i>FILE</i></p>
<p>An ELF file. Other file types are silently ignored.</p> <h2>OPTIONS</h2>
<p><b>--no-fake-soname</b></p>
<p>Do not emit a fake soname for DSOs that don't set <b>DT_SONAME</b>. By default, <b>elfdeps</b> generates a soname from the filename for DSOs that do not have one. Only effective when printing provides dependencies.</p>
<p><b>--no-filter-soname</b></p>
<p>Do not filter sonames. By default, <b>elfdeps</b> does some sanity checking to filter out redundant and/or invalid soname entries. Only effective when printing provides dependencies.</p>
<p><b>-m</b>, <b>--multifile</b></p>
<p>Use <b>multifile</b> protocol for output. See <b>rpm-dependency-generators</b>(7).</p>
<p><b>--require-interp</b></p>
<p>Emit a requires dependency for the ELF interpreter (<b>PT_INTERP</b>), if there is one. Only effective when printing requires dependencies.</p>
<p><b>--soname-only</b></p>
<p>Emit only the soname (<b>DT_SONAME</b>) of a DSO, omitting any symbol versioning information. Only effective when printing provides dependencies.</p> <h2>OUTPUT</h2>
<p>See <b>Protocols</b> in <b>rpm-dependency-generators</b>(7). By default, <b>singlefile</b> protocol is used, but the <b>multifile</b> protocol can be enabled with the <b>--multifile</b> option.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>elfdeps --requires /bin/ls</b></p>
<p>Print ELF-level requires dependencies of the <i>/bin/ls</i> executable.</p>
<p><b>find mylib-1.0-build/BUILDROOT --name &quot;*.so*&quot; | elfdeps -P --multifile</b></p>
<p>Print ELF-level provides dependencies of all shared libraries inside the <i>mylib-1.0-build/BUILDROOT</i> directory, using the <b>multifile</b> generator protocol.</p> <h2>SEE ALSO</h2>
<p><b>rpmbuild</b>(1) <b>rpm-dependency-generators</b>(7) <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1)</p>
<p><b>http://www.rpm.org/</b></p>
