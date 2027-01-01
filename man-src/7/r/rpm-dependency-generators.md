---
title: "rpm-dependency-generators(7)"
name: "rpm-dependency-generators"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-dependency-generators/"
description: "rpm-dependency-generators – RPM file attribute and dependency generator interface"
---

<p><b>rpm-dependency-generators</b> - RPM file attribute and dependency generator interface</p> <h2>SYNOPSIS</h2>
<h3>File attributes</h3><p>%__NAME_path PATH_RE %__NAME_magic MAGIC_RE %__NAME_mime MIME_RE</p><p>%__NAME_exclude_path PATH_RE %__NAME_exclude_magic MAGIC_RE %__NAME_exclude_mime MIME_RE</p><p>%__NAME_flags FLAG[,FLAG ...] %__NAME_exclude_flags FLAG[,FLAG ...]</p><h3>Generators</h3><p>%__NAME_​TYPE COMMAND %__NAME_​TYPE() BODY</p><p>%__NAME_protocol {singlefile|multifile}</p><h3>Per-package tunables</h3><p>%_local_file_attrs NAME[:NAME ...] %__TYPE_exclude DEPSTRING_RE %__TYPE_exclude_from PATH_RE %__NAME_​TYPE_opts OPTS</p><h3>Notes</h3><p>TYPE can be one of conflicts, enhances, obsoletes, orderwithrequires, provides, recommends, requires, suggests and supplements. FLAG can be one of exeonly and magic_and_path.</p><h2>DESCRIPTION</h2>
<p>RPM uses a pluggable interface coupled with a file classifier to add dependency information to packages at build time. This system relies on specialized executables, called <i>generators</i>, that do the heavy-lifting of extracting dependencies from files in their domain, called a <i>file attribute</i>. It complements the manual tags, such as <b>Requires</b> or <b>Provides</b>, in <b>rpm-spec</b>(5) files.</p> <h2>FILE ATTRIBUTES</h2>
<p>A file attribute is a logical label that RPM gives to one or more files in the buildroot, based on a set of <i>matching rules</i> and their <i>tunables</i>, defined as macros. It can represent a single file type, such as ELF, or a broader domain, such as all files installed into a specific location or written in a specific programming language.</p>
<p>These attributes are distinct from the file attributes in the filesystem and are only kept in memory during package builds. A single file may have an arbitrary number of attributes, and a single attribute may be assigned to an arbitrary number of files.</p>
<p>To introduce a file attribute called <i>NAME</i> for use during package builds, drop an <b>rpm-macrofile</b>(5) named <i>NAME.attr</i> into the <b>%{_fileattrsdir}</b> directory. The file should define at least one of the matching rules described below.</p> <h3>Matching rules</h3>
<p><b>%__</b><i>NAME</i><b>_path</b> <i>PATH_RE</i></p>
<p>Match <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) string <i>PATH_RE</i>, macro-expanded on use, against filenames without the <b>%{buildroot}</b> prefix (for example, <i>/bin/bash</i>).</p>
<p><b>%__</b><i>NAME</i><b>_magic</b> <i>MAGIC_RE</i></p>
<p>Match <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) string <i>MAGIC_RE</i>, macro-expanded on use, against file <b><a href="/docs/linux/man/5-magic/">magic</a></b>(5).</p><p>To determine a compatible <i>MAGIC_RE</i>, use the command:</p> <pre>file -z -e tokens /some/file</pre> <p><b>%__</b><i>NAME</i><b>_mime</b> <i>MIME_RE</i></p>
<p>Match <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) string <i>MIME_RE</i>, macro-expanded on use, against MIME file types.</p><p>To determine a compatible <i>MIME_RE</i>, use the command:</p> <pre>file --mime /some/file</pre> <p><b>%__</b><i>NAME</i><b>_exclude_path</b> <i>PATH_RE</i> <br/> <b>%__</b><i>NAME</i><b>_exclude_magic</b> <i>MAGIC_RE</i> <br/> <b>%__</b><i>NAME</i><b>_exclude_mime</b> <i>MIME_RE</i></p>
<p>Filter out files matching the given <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7). These rules are the exclusion counterparts of the above inclusion rules.</p>
<p>Matching is inclusive unless changed by flags (see below): If the path, magic or both match, the file is said to <i>have</i> the attribute in question, unless there is a matching exclusion rule (also inclusive by default) or a flag that prevents the match. If both the magic and mime rules are defined, the magic rule is ignored and a warning is printed.</p> <h3>Tunables</h3>
<p><b>%__</b><i>NAME</i><b>_flags</b> <i>FLAGS</i> <br/> <b>%__</b><i>NAME</i><b>_exclude_flags</b> <i>FLAGS</i></p>
<p>Tweak the inclusion and exclusion rules, respectively.</p><p><i>FLAGS</i> is a comma-separated list of the following possible values:</p>
<ul> <li><b>exeonly</b>: require executable bit set</li> <li><b>magic_and_path</b>: require both magic and path to match</li>
</ul> <h2>GENERATORS</h2>
<p>A generator is an executable that reads filenames from standard input and writes dependencies of a single <i>type</i> to standard output, according to a <i>protocol</i>. It is written for a specific file attribute and defined as a macro in the respective <i>NAME.attr</i> file. Zero or more generators, one for each supported type, can be defined for a single file attribute.</p> <h3>Generator macros</h3>
<p><b>%__</b><i>NAME</i><b>_conflicts</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_enhances</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_obsoletes</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_orderwithrequires</b> <i>COMMAND</i> (Added: 4.17.0) <br/> <b>%__</b><i>NAME</i><b>_provides</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_recommends</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_requires</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_suggests</b> <i>COMMAND</i> <br/> <b>%__</b><i>NAME</i><b>_supplements</b> <i>COMMAND</i></p>
<p>Generate dependencies of the respective type. Executes <i>COMMAND</i> (a program name and any arguments), passing it one or more filenames that have the file attribute <i>NAME</i> on standard input, and reads dependency strings on its standard output. See <b>Protocols</b> for details on the input and output format.</p> <h3>Protocols</h3>
<p><b>%__</b><i>NAME</i><b>_protocol</b> <i>PROTOCOL</i></p>
<p>Use <i>PROTOCOL</i> when running dependency generators for the file attribute <i>NAME</i>. Determines the standard input and standard output format for the generators to implement.</p><p><i>PROTOCOL</i> can be one of the following:</p>
<p><b>singlefile</b></p> <ul> <li>stdin: one matching filename at a time</li> <li>stdout: dependency strings, one per line</li>
</ul> <p><b>multifile</b></p> <ul> <li>stdin: all matching filenames at once, one per line</li> <li>stdout: dependency strings, one per line, with the original filename, prepended with <b>;</b> (semicolon), printed on its own line before the dependencies for that file (Added: 4.20.0)</li>
</ul> <p>If this macro is not defined, the <b>singlefile</b> protocol will be used. For newly written generators, the <b>multifile</b> protocol is recommended since it's more performant.</p> <p>Unlike the <i>PATH_RE</i> in file attributes, generators receive filenames with the <b>%{buildroot}</b> prefix so that they can access the actual file contents on disk.</p>
<p>Generators must always consume all of standard input. For backwards compatibility, generators should not make any assumptions about the number of files passed, regardless of the protocol used.</p> <h3>Exported macros</h3>
<p>In addition to globally defined macros, the following macros are automatically exported to generators, on a subpackage basis:</p>

<ul> <li><b>%{name}</b></li> <li><b>%{epoch}</b></li> <li><b>%{version}</b></li> <li><b>%{release}</b></li>
</ul>
<p>Added: 4.15.0</p> <h3>Parametric generators</h3>
<p>If a generator is declared as a parametric macro, the macro itself is called for dependency generation, with the filename as its first argument (<b>%1</b>). The macro expansion itself is considered as the generated dependencies, one per line.</p>
<p>The following trivial example creates provides from path basenames, which is enormously faster than the equivalent traditional generator shelling out to execute a script that calls <b><a href="/docs/linux/man/1-basename/">basename</a></b>(1):</p>
 <pre>%__foo_provides()	%{basename:%{1}}</pre> <p>While RPM's own macro primitives are limited, using <b>%{lua}</b> enables the writing of complicated, macro-only generators.</p>
<p>See <b>PARAMETRIC MACROS</b> and <b>Lua expansion</b> in <b>rpm-macros</b>(7) for details.</p>
<p>Added: 4.16.0</p> <h3>External generators</h3>
<p><b>%__find_</b>​<i>TYPE</i> <i>COMMAND</i></p>
<p>Generate dependencies of the respective <i>TYPE</i>. Executes <i>COMMAND</i> (a program name and any arguments), passing it the entire file list of the package at once, and reads dependency strings on its standard output. See <b>Generator macros</b> for the possible <i>TYPE</i> values.</p>
<p>This is a legacy, deprecated interface that's only available for v4 packages for backwards compatibility, and should not be used. Packages built this way contain less data about their files, such as no &quot;color&quot; information (which is vital for RPM's functionality on multiarch systems), file type information or per-file dependency tracking.</p>
<p>To enable this interface regardless, define the macro:</p> <pre>%_use_internal_dependency_generator 0</pre> <h2>PER-PACKAGE TUNABLES</h2>
<p>The following macros can be used on a per-package basis, either by defining them directly in the <b>rpm-spec</b>(5) file or by passing them to <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) via the <b>--define</b> option:</p>
<p><b>%_local_file_attrs</b> <i>NAMES</i></p>
<p>Register file attribute <i>NAMES</i> (separated by colons) for the duration of the build. The respective file attribute and generator macros must be defined separately.</p><p>This is useful for running generators shipped by the package itself.</p>
<p>Added: 4.20.0</p> <p><b>%__</b><i>TYPE</i><b>_exclude</b> <i>DEPSTRING_RE</i></p>
<p>Filter out unwanted dependencies of <i>TYPE</i> by matching <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) string <i>DEPSTRING_RE</i>, macro-expanded on use, against dependency strings. See <b>Generator macros</b> for the possible <i>TYPE</i> values.</p><p>Example:</p> <pre>%define __requires_exclude ^lib.*$</pre> <p><b>%__</b><i>TYPE</i><b>_exclude_from</b> <i>PATH_RE</i></p>
<p>Filter out unwanted dependencies of <i>TYPE</i> by matching <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) string <i>PATH_RE</i>, macro-expanded on use, against filenames without the <b>%{buildroot}</b> prefix (for example, <i>/bin/bash</i>). See <b>Generator macros</b> for the possible <i>TYPE</i> values.</p><p>Example:</p> <pre>%define __provides_exclude_from ^%{_libdir}/mypkg/.*.so$</pre> <p><b>%__</b><i>NAME</i><b>_</b>​<i>TYPE</i><b>_opts</b> <i>OPTS</i></p>
<p>Pass additional command line switches to the <i>TYPE</i> generator. See <b>Generator macros</b> for the possible <i>TYPE</i> values.</p><p>Note that this macro should NOT be used when writing a file attribute file. Instead, just pass the required arguments directly on the generator's command line when defining it.</p> <h2>TROUBLESHOOTING</h2> <h3>Displaying debug information</h3>
<p>The <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) and <b><a href="/docs/linux/man/1-rpmdeps/">rpmdeps</a></b>(1) tools have a hidden <b>--rpmfcdebug</b> switch that enables additional output for the dependency generation stage. The output format is currently roughly as follows:</p>
 <pre>&lt;file number&gt; &lt;on-disk path&gt; &lt;color info&gt; &lt;file attribute matches&gt;
    &lt;list of dependencies associated with this file&gt;</pre> <p>File attribute matches are the names of the rules that matched for the file, and that is where rule troubleshooting typically starts: a file with no attributes will not have any dependencies attached.</p> <h3>Global excludes</h3>
<p>Global variants of the per-package exclusion macros may also be defined on the system:</p>
<p><b>%__global_</b>​<i>TYPE</i><b>_exclude</b> <i>DEPSTRING_RE</i> <br/> <b>%__global_</b>​<i>TYPE</i><b>_exclude_from</b> <i>PATH_RE</i></p>
<p>These apply to all package builds and thus may affect the output of a particular generator in unexpected ways. Make sure to inspect the contents of these macros if that's the case.</p> <h2>EXAMPLES</h2> <h3>Example 1. A trivial multifile generator</h3>
<p>Suppose there's a <i>%{_fileattrsdir}/frob.attr</i> file with the following contents:</p>
 <pre>%__frob_provides %{_rpmconfigdir}/frobnize --provides
%__frob_requires %{_rpmconfigdir}/frobnize --requires
%__frob_protocol multifile
%__frob_path \.frob$
%__frob_magic ^.* a frob file .*$</pre> <p>This file defines a file attribute called <b>frob</b> that has two generators, both of which use a <i>frobnize</i> script that implements the <b>multifile</b> protocol. The file attribute matches all files with the <i>.frob</i> suffix as well as those that contain the &quot;a frob file&quot; magic string.</p>
<p>The <i>%{_rpmconfigdir}/frobnize</i> script has the following contents:</p>
 <pre>#!/bin/bash
# Frob dependency extractor
# Type of dependency strings to print
mode=$1
# Process every file on standard input
while read -r file; do
    # Print currently processed file as per multifile protocol
    echo &quot;;$file&quot;
    # Get basename and first line
    name=$(basename $file | cut -f1 -d.)
    line=$(head -n1 $file)
    # Print dependency strings
    case $mode in
       --provides)
           echo &quot;frob($name)&quot;
           echo &quot;frob($line)&quot;
           ;;
       --requires)
           echo &quot;bard($name)&quot;
           echo &quot;bard($line)&quot;
           ;;
    esac
done</pre> <p>Now, suppose there's a <i>frob.spec</i> file that installs the file <i>hello.frob</i> with the contents &quot;world&quot; to some location on the filesystem. When the spec is built, the resulting package will have the following provides and requires:</p>
 <pre>$ rpmbuild -bb /path/to/frob.spec
...
$ rpm -qp --provides --requires /path/to/frob.rpm
...
frob(hello)
frob(world)
bard(hello)
bard(world)
...</pre> <p>If multiple files with the <i>.frob</i> suffix or &quot;a frob file&quot; magic were present in the package, the <i>frobnize</i> script would only be executed once, with all the matching filenames passed at once.</p>
<p>Note that if the generator decided to <b>break</b> from the <b>while</b> loop, it would have to discard any remaining input prior to exiting, as per protocol, which could be done with the following command placed after the loop:</p>
 <pre>cat &gt; /dev/null</pre> <h3>Example 2. Spec-local generators</h3>
<p>This spec file snippet introduces two spec-local file attributes, <b>frob</b> and <b>bard</b>, that match any and all files, and their generators that use a <i>frobnize</i> and <i>bardize.sh</i> script shipped by the package itself and only included with the sources, respectively:</p>
 <pre>...
Source1: bardize.sh
...
%define _local_file_attrs frob:bard
%define __frob_provides %{buildroot}/%{_rpmconfigdir}/frobnize
%define __frob_path .*
%define __bard_provides %{SOURCE1}
%define __bard_path .*
...</pre> <h3>Example 3. Bundled file attributes and generators</h3>
<p><i>%{_fileattrsdir}/*.attr</i> <br/> <i>%{_rpmconfigdir}/*.req</i> <br/> <i>%{_rpmconfigdir}/*.prov</i></p>
<p>A small, curated set of file attributes and their generators bundled with RPM itself. These cover the core domains on a UNIX/Linux system, such as ELF binaries, executable scripts or <b><a href="/docs/linux/man/5-sysusers-d/">sysusers.d</a></b>(5) files.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpm-common</b>(8) <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) <b>rpmbuild-config</b>(5) <b><a href="/docs/linux/man/1-rpmdeps/">rpmdeps</a></b>(1) <b>rpm-spec</b>(5) <b><a href="/docs/linux/man/1-file/">file</a></b>(1) <b><a href="/docs/linux/man/5-magic/">magic</a></b>(5)</p>
