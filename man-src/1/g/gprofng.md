---
title: "gprofng(1)"
name: "gprofng"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng/"
description: "gprofng – The next generation GNU application profiling tool"
---

<p>gprofng – The next generation GNU application profiling tool</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng [option(s)] action [qualifier]
    [option(s)] target [options]</code></pre><h2>DESCRIPTION</h2>
<p>This is the driver for the gprofng tools suite to gather and analyze performance data.</p>
<p>The driver executes the <i>action</i> specified. An example of an action is <b>collect</b> to collect performance data. Depending on the action, a <i>qualifier</i> may be needed to further define the command. The last item is the <i>target</i> that the command applies to.</p>
<p>There are three places where options are supported. The driver supports options. These can be found below. The <i>action</i>, possibly in combination with the <i>qualifier</i> also supports options. A description of these can be found in the man page for the command. Any options needed to execute the target command should follow the target name.</p>
<p>For example, to collect performance data for an application called <b>a.out</b> and store the results in experiment directory <b>mydata.er</b>, the following command may be used:</p>

<pre>        $ gprofng collect app -o mydata.er a.out -t 2
</pre>
<p>In this example, the action is <b>collect</b>, the qualifier is <b>app</b>, the single argument to the command is &quot;-o mydata.er&quot; and the target is <b>a.out</b>. The target command is invoked with the <b>-t 2</b> option.</p>
<p>If gprofng is executed without any additional option, action, or target, a usage overview is printed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--version</i></dt> 
<dd>Print the version number and exit.</dd> 
<dt><i>--help</i></dt> 
<dd>Print usage information and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are supported:</p>
<dl> 
<dt><b>GPROFNG_MAX_CALL_STACK_DEPTH</b></dt> 
<dd>Set the depth of the call stack (default is 256).</dd> 
<dt><b>GPROFNG_USE_JAVA_OPTIONS</b></dt> 
<dd>May be set when profiling a C/C++ application that uses <b>dlopen()</b> to execute Java code.</dd> 
<dt><b>GPROFNG_ALLOW_CORE_DUMP</b></dt> 
<dd>Set this variable to allow a core file to be generated; otherwise an error report is created on <b>/tmp</b>.</dd> 
<dt><b>GPROFNG_ARCHIVE</b></dt> 
<dd>Use this variable to define the settings for automatic archiving upon experiment recording completion.</dd> 
<dt><b>GPROFNG_ARCHIVE_COMMON_DIR</b></dt> 
<dd>Set this variable to the location of the common archive.</dd> 
<dt><b>GPROFNG_JAVA_MAX_CALL_STACK_DEPTH</b></dt> 
<dd>Set the depth of the Java call stack; the default is 256; set to 0 to disable capturing of call stacks.</dd> 
<dt><b>GPROFNG_JAVA_NATIVE_MAX_CALL_STACK_DEPTH</b></dt> 
<dd>Set the depth of the Java native call stack; the default is 256; set to 0 to disable capturing of call stacks (JNI and assembly call stacks are not captured).</dd> 
<dt><b>GPROFNG_SYSCONFDIR</b></dt> 
<dd>Set the path to the <i>gprofng.rc</i> configuration file. By default, this file is placed in the <i>etc</i> subdirectory of the binutils installation directory. In case an RPM has been used for the installation, this file is in directory <i>/etc</i>. <p>When building and installing from the source, the user can set the path to this configuration file to a non-default location. If this is the case, the user may set the &quot;GPROFNG_SYSCONFDIR&quot; environment variable to point to this location.</p> <p>Otherwise, the <b>gprofng display text</b>, <b>gprofng display src</b>, and <b>gprofng archive</b> tools cannot find this file.</p> </dd>
</dl> <h2>NOTES</h2>
<p>The gprofng driver supports the following commands.</p>
<p><i>Collect performance data:</i></p>
<dl> 
<dt>&quot;gprofng collect app&quot;</dt> 
<dd>Collect application performance data.</dd>
</dl>
<p><i>Display the performance results:</i></p>
<dl> 
<dt>&quot;gprofng display text&quot;</dt> 
<dd>Display the performance data in ASCII format.</dd> 
<dt>&quot;gprofng display html&quot;</dt> 
<dd>Generate an HTML file from one or more experiments.</dd> 
<dt>&quot;gprofng display gui&quot;</dt> 
<dd>Start the GUI. Note that this tool is not available by default and needs to be installed seperately.</dd>
</dl>
<p><i>Miscellaneous commands:</i></p>
<dl> 
<dt>&quot;gprofng display src&quot;</dt> 
<dd>Display source or disassembly with compiler annotations.</dd> 
<dt>&quot;gprofng display gmon&quot;</dt> 
<dd>Convert a given <i>gmon.out</i> file to gprofng experiments.</dd> 
<dt>&quot;gprofng archive&quot;</dt> 
<dd>Include binaries and source code in an experiment directory.</dd>
</dl>
<p>It is also possible to invoke the lower level commands directly, but since these are subject to change, in particular the options, we recommend to use the driver.</p>
<p>The <i>gprofng GUI</i> is an optional tool that provides a graphical interface for &quot;gprofng&quot;. It is easy to use and supports many views into the performance data. For those interested in this GUI, we recommend to search for &quot;gprofng-gui&quot; how to obtain, install and use it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng-archive/">gprofng-archive</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-collect-app/">gprofng-collect-app</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-html/">gprofng-display-html</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-src/">gprofng-display-src</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-text/">gprofng-display-text</a></b>(1) <b><a href="/docs/linux/man/1-gprofng-display-gmon/">gprofng-display-gmon</a></b>(1)</p>
<p>Each gprofng command also supports the <b>--help</b> option. This lists the options and a short description for each option.</p>
<p>For example this displays the options supported on the <b>gprofng collect app</b> command:</p>

<pre>        $ gprofng collect app --help
</pre>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
