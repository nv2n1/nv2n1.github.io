---
title: "find-debuginfo(1)"
name: "find-debuginfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-find-debuginfo/"
description: "find-debuginfo – finds debuginfo and processes it"
---

<p>find-debuginfo – finds debuginfo and processes it</p> <h2>SYNOPSIS</h2>
<pre><code>find-debuginfo [OPTION]... [builddir]</code></pre><h2>DESCRIPTION</h2>
<p>automagically generates debug info and file lists</p> <h2>OPTIONS</h2>
<p>[--strict-build-id] [-g] [-r] [-m] [-i] [-n] [-q] [-v] [--keep-section SECTION] [--remove-section SECTION] [--g-libs] [--no-ar-files] [-j N] [--jobs N] [-o debugfiles.list] [-S debugsourcefiles.list] [-O PATH] [--output-dir PATH] [--run-dwz] [--dwz-low-mem-die-limit N] [--dwz-max-die-limit N] [--dwz-single-file-mode] [--build-id-seed SEED] [--unique-debug-suffix SUFFIX] [--unique-debug-src-base BASE] [[-l filelist]... [-p 'pattern'] <b>-o</b> debuginfo.list] [--check-elf] [--check-elf-strict] [builddir]</p>
<p>The <b>-g</b> flag says to use strip <b>-g</b> instead of full strip on DSOs or EXEs. The <b>--g-libs</b> flag says to use strip <b>-g</b> instead of full strip ONLY on DSOs. Options <b>-g</b> and <b>--g-libs</b> are mutually exclusive.</p>
<p>The <b>-r</b> flag says to use eu-strip <b>--reloc-debug-sections</b>.</p>
<p>Use <b>--keep-section</b> SECTION or <b>--remove-section</b> SECTION to explicitly keep a (non-allocated) section in the main executable or explicitly remove it into the .debug file. SECTION is an extended wildcard pattern. Both options can be given more than once.</p>
<p>The <b>--strict-build-id</b> flag says to exit with failure status if any ELF binary processed fails to contain a build-id note.</p>
<p>The <b>-m</b> flag says to include a .gnu_debugdata section (MiniDebugInfo) in the main binary.</p>
<p>The <b>-i</b> flag says to include a .gdb_index section in the .debug file.</p>
<p>The <b>-n</b> flag says to not recompute the build-id.</p>
<p>The <b>-j</b>, <b>--jobs</b> N option will spawn N processes to do the debuginfo extraction in parallel.</p>
<p>A single <b>-o</b> switch before any <b>-l</b> or <b>-p</b> switches simply renames the primary output file from debugfiles.list to something else. A <b>-o</b> switch that follows a <b>-p</b> switch or some <b>-l</b> switches produces an additional output file with the debuginfo for the files in the <b>-l</b> filelist file, or whose names match the <b>-p</b> pattern. The <b>-p</b> argument is an grep <b>-E</b> <b>-style</b> regexp matching the a file name, and must not use anchors (^ or $).</p>
<p>The <b>-O</b> or <b>--output-dir</b> PATH flag instructs find-debuginfo to store all output files in the PATH directory. If not given, all output files will be stored in builddir.</p>
<p>The <b>--run-dwz</b> flag instructs find-debuginfo to run the dwz utility if available, and <b>--dwz-low-mem-die-limit</b> and <b>--dwz-max-die-limit</b> provide detailed limits. See <a href="/docs/linux/man/1-dwz/">dwz</a>(1) <b>-l</b> and <b>-L</b> option for details. Use <b>--dwz-single-file-mode</b> to disable multi-file mode, see <a href="/docs/linux/man/1-dwz/">dwz</a>(1) <b>-m</b> for more details.</p>
<p>If <b>--build-id-seed</b> SEED is given then debugedit is called to update the build-ids it finds adding the SEED as seed to recalculate the build-id hash. This makes sure the build-ids in the ELF files are unique between versions and releases of the same package. (Use <b>--build-id-seed</b> &quot;%{VERSION}-%{RELEASE}&quot;.)</p>
<p>If <b>--unique-debug-suffix</b> SUFFIX is given then the debug files created for &lt;FILE&gt; will be named &lt;FILE&gt;-&lt;SUFFIX&gt;.debug. This makes sure .debug are unique between package version, release and architecture. (Use <b>--unique-debug-suffix</b> &quot;-%{VERSION}-%{RELEASE}.%{_arch}&quot;.)</p>
<p>If <b>--unique-debug-src-base</b> BASE is given then the source directory will be called /usr/debug/src/&lt;BASE&gt;. This makes sure the debug source dirs are unique between package version, release and achitecture (Use <b>--unique-debug-src-base</b> &quot;%{name}-%{VERSION}-%{RELEASE}.%{_arch}&quot;)</p>
<p>If <b>--no-ar-files</b> is given, then static libraries will be ignored. Otherwise, they receive only with source-path rewriting and collection. They are not stripped, since they have no persistent build-ids to accommodate eventual reunification.</p>
<p>The <b>-q</b> or <b>--quiet</b> flag silences all non-error output from the script. The <b>-v</b> or <b>--verbose</b> flag add more output for all files processed. When neither <b>-q</b> or <b>-v</b> is given then only output for each pass is given.</p>
<p>The <b>--check-elf</b> and <b>--check-elf-strict</b> flags will run eu-elflint <b>--gnu</b> on the ELF and AR files before and after processing the files. Including on the generated separate .debug files. When <b>--check-elf-strict</b> is given then if eu-elflint reports any errors find-debuginfo will exit with a failure status. With just <b>--check-elf</b> given any eu-elflint output will be logged but not change the exit status.</p>
<p>All file names in switches are relative to builddir ('.' if not given).</p>
