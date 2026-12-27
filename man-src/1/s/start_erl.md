---
title: "start_erl(1)"
name: "start_erl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-start_erl/"
description: "start_erl – Start Erlang for embedded systems on Windows systems"
---

<p>start_erl – Start Erlang for embedded systems on Windows systems</p> <h2>DESCRIPTION</h2>
<p>The <i>start_erl</i> program is specific to Windows NT/2000/XP (and later versions of Windows). Although there are programs with the same name on other platforms, their functionality is different.</p>

<p>This program is distributed both in compiled form (under <i>&lt;Erlang root&gt;\erts-&lt;version&gt;\bin</i>) and in source form (under <i>&lt;Erlang root&gt;\erts-&lt;version&gt;\src</i>). The purpose of the source code is to ease customization of the program for local needs, such as cyclic restart detection. There is also a &quot;make&quot;-file, written for the <i>nmake</i> program distributed with Microsoft Visual C++. This program can, however, be compiled with any Win32 C compiler (possibly with minor modifications).</p>

<p>This program aids release handling on Windows systems. The program is to be called by the <i>erlsrv</i> program, read up the release data file <i>start_erl.data</i>, and start Erlang. Some options to <i>start_erl</i> are added and removed by the release handler during upgrade with emulator restart (more specifically option <i>-data</i>).</p>

<dl> 
 
<dd> <pre>start_erl [&lt;erl options&gt;] ++ [&lt;start_erl options&gt;]
    </pre>  </dd>
</dl>
<p>The <i>start_erl</i> program in its original form recognizes the following options:</p>
<p>++</p>
<p>Mandatory. Delimits <i>start_erl</i> options from normal Erlang options. Everything on the command line <i>before</i> <i>++</i> is interpreted as options to be sent to the <i>erl</i> program. Everything <i>after</i> <i>++</i> is interpreted as options to <i>start_erl</i> itself.</p> <p>-reldir &lt;release root&gt;</p>
<p>Mandatory if environment variable <i>RELDIR</i> is not specified and no <i>-rootdir</i> option is specified. Tells <i>start_erl</i> where the root of the release tree is located in the file system (typically <i>&lt;Erlang root&gt;\releases</i>). The <i>start_erl.data</i> file is expected to be located in this directory (unless otherwise specified). If only option <i>-rootdir</i> is specified, the directory is assumed to be <i>&lt;Erlang root&gt;\releases</i>.</p> <p>-rootdir &lt;Erlang root directory&gt;</p>
<p>Mandatory if <i>-reldir</i> is not specified and no <i>RELDIR</i> exists in the environment. This specifies the Erlang installation root directory (under which the <i>lib</i>, <i>releases</i>, and <i>erts-&lt;Version&gt;</i> directories are located). If only <i>-reldir</i> (or environment variable <i>RELDIR</i>) is specified, the Erlang root is assumed to be the directory exactly one level above the release directory.</p> <p>-data &lt;data file name&gt;</p>
<p>Optional. Specifies another data file than <i>start_erl.data</i> in the <i>&lt;release root&gt;</i>. It is specified relative to the <i>&lt;release root&gt;</i> or absolute (including drive letter, and so on). This option is used by the release handler during upgrade and is not to be used during normal operation. Normally the release data file is not to be named differently.</p> <p>-bootflags &lt;boot flags file name&gt;</p>
<p>Optional. Specifies a file name relative to the release directory (that is, the subdirectory of <i>&lt;release root&gt;</i> where the <i>.boot</i> file and others are located). The contents of this file is appended to the command line when Erlang is started. This makes it easy to start the emulator with different options for different releases.</p>  <h3>Notes</h3>
<p>•As the source code is distributed, it can easily be modified to accept other options. The program must still accept option <i>-data</i> with the semantics described above for the release handler to work correctly.</p> 

<p>•The Erlang emulator is found by examining the registry keys for the emulator version specified in the release data file. The new emulator must be properly installed before the upgrade for this to work.</p> 

<p>•Although the program is located together with files specific to the emulator version, it is not expected to be specific to the emulator version. The release handler does <i>not</i> change option <i>-machine</i> to <i>erlsrv</i> during emulator restart. Locate the (possibly customized) <i>start_erl</i> program so that it is not overwritten during upgrade.</p> 

<p>•The default options of the <i>erlsrv</i> program are not sufficient for release handling. The machine started by <i>erlsrv</i> is be specified as the <i>start_erl</i> program and the arguments are to contain <i>++</i> followed by the desired options.</p>  <h3>See Also</h3>
<p><i>erlsrv</i>, <i>release_handler</i></p>
