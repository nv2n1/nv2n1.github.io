---
title: "erlc(1)"
name: "erlc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-erlc/"
description: "erlc – Compiler"
---

<p>erlc – Compiler</p> <h2>DESCRIPTION</h2>
<p>The <i>erlc</i> program provides a common way to run all compilers in the Erlang system. Depending on the extension of each input file, <i>erlc</i> invokes the appropriate compiler. Regardless of which compiler is used, the same flags are used to provide parameters, such as include paths and output directory.</p>

<p>The current working directory, <i>&quot;.&quot;</i>, is not included in the code path when running the compiler. This is to avoid loading Beam files from the current working directory that could potentially be in conflict with the compiler or the Erlang/OTP system used by the compiler.</p>
 <h3>erlc flags file1.ext file2.ext...</h3>
<p>Compiles one or more files. The files must include the extension, for example, <i>.erl</i> for Erlang source code, or <i>.yrl</i> for Yecc source code. <i>Erlc</i> uses the extension to invoke the correct compiler.</p>
 <h3>Generally Useful Flags</h3>
<p>The following flags are supported:</p>
<p>-I &lt;Directory&gt;</p>
<p>Instructs the compiler to search for include files in the <i>Directory</i>. When encountering an <i>-include</i> or <i>-include_lib</i> directive, the compiler searches for header files in the following directories:</p>

<p>•<i>&quot;.&quot;</i>, the current working directory of the file server</p> 

<p>•The base name of the compiled file</p> 

<p>•The directories specified using option <i>-I</i>; the directory specified last is searched first</p> 
 <p>-o &lt;Directory&gt;</p>
<p>The directory where the compiler is to place the output files. Defaults to the current working directory.</p>
 <p>-D&lt;Name&gt;</p>
<p>Defines a macro.</p>
 <p>-D&lt;Name&gt;=&lt;Value&gt;</p>
<p>Defines a macro with the specified value. The value can be any Erlang term. Depending on the platform, the value may need to be quoted if the shell itself interprets certain characters. On Unix, terms containing tuples and lists must be quoted. Terms containing spaces must be quoted on all platforms.</p>
 <p>-Werror</p>
<p>Makes all warnings into errors.</p>
 <p>-W&lt;Number&gt;</p>
<p>Sets warning level to <i>Number</i>. Defaults to <i>1</i>. To turn off warnings, use <i>-W0</i>.</p> <p>-W</p>
<p>Same as <i>-W1</i>. Default.</p> <p>-v</p>
<p>Enables verbose output.</p>
 <p>-b &lt;Output_type&gt;</p>
<p>Specifies the type of output file. <i>Output_type</i> is the same as the file extension of the output file, but without the period. This option is ignored by compilers that have a single output format.</p> <p>-no-server</p>
<p>Do not use the compile server.</p>
 <p>-server</p>
<p>Use the compile server.</p>
 <p>-enable-feature &lt;Feature&gt;</p>
<p>Enables the feature <i>feature</i> during compilation. The special feature <i>all</i> can be used to enable all features.</p> <p>-disable-feature &lt;feature&gt;</p>
<p>Disables the feature <i>feature</i> during compilation. The special feature <i>all</i> can be used to disable all non permanent features.</p> <p>-list-features</p>
<p>List short descriptions of the current configurable features. Non-configurable features (those with status <i>rejected</i> or <i>permanent</i>) will not be shown.</p> <p>-describe-feature &lt;feature&gt;</p>
<p>Show long description and history of feature <i>feature</i>.</p> <p>-M</p>
<p>Produces a Makefile rule to track header dependencies. The rule is sent to <i>stdout</i>. No object file is produced.</p> <p>-MMD</p>
<p>Generate dependencies as a side-effect. The object file will be produced as normal. This option overrides the option <i>-M</i>.</p> <p>-MF &lt;Makefile&gt;</p>
<p>As option <i>-M</i>, except that the Makefile is written to <i>Makefile</i>. No object file is produced.</p> <p>-MD</p>
<p>Same as <i>-M -MF &lt;File&gt;.Pbeam</i>.</p> <p>-MT &lt;Target&gt;</p>
<p>In conjunction with option <i>-M</i> or <i>-MF</i>, changes the name of the rule emitted to <i>Target</i>.</p> <p>-MQ &lt;Target&gt;</p>
<p>As option <i>-MT</i>, except that characters special to <i>make/1</i> are quoted.</p> <p>-MP</p>
<p>In conjunction with option <i>-M</i> or <i>-MF</i>, adds a phony target for each dependency.</p> <p>-MG</p>
<p>In conjunction with option <i>-M</i> or <i>-MF</i>, considers missing headers as generated files and adds them to the dependencies.</p> <p>--</p>
<p>Signals that no more options will follow. The rest of the arguments is treated as filenames, even if they start with hyphens.</p>
 <p>+&lt;Term&gt;</p>
<p>A flag starting with a plus ( <i>+</i>) rather than a hyphen is converted to an Erlang term and passed unchanged to the compiler. For example, option <i>export_all</i> for the Erlang compiler can be specified as follows:</p><dl> 
 
<dd> <pre>erlc +export_all file.erl
    </pre>  </dd>
</dl>
<p>Depending on the platform, the value may need to be quoted if the shell itself interprets certain characters. On Unix, terms containing tuples and lists must be quoted. Terms containing spaces must be quoted on all platforms.</p>

  <h3>Special Flags</h3>
<p>The following flags are useful in special situations, such as rebuilding the OTP system:</p>
<p>-pa &lt;Directory&gt;</p>
<p>Appends <i>Directory</i> to the front of the code path in the invoked Erlang emulator. This can be used to invoke another compiler than the default one.</p> <p>-pz &lt;Directory&gt;</p>
<p>Appends <i>Directory</i> to the code path in the invoked Erlang emulator.</p>  <h3>Supported Compilers</h3>
<p>The following compilers are supported:</p>
<p>.erl</p>
<p>Erlang source code. It generates a <i>.beam</i> file.</p><p>Options <i>-P</i>, <i>-E</i>, and <i>-S</i> are equivalent to <i>+'P'</i>, <i>+'E'</i>, and <i>+'S'</i>, except that it is not necessary to include the single quotes to protect them from the shell.</p>

<p>Supported options: <i>-I</i>, <i>-o</i>, <i>-D</i>, <i>-v</i>, <i>-W</i>, <i>-b</i>.</p>

 <p>.S</p>
<p>Erlang assembler source code. It generates a <i>.beam</i> file.</p><p>Supported options: same as for <i>.erl</i>.</p>

 <p>.core</p>
<p>Core Erlang source code. It generates a <i>.beam</i> file.</p><p>Supported options: same as for <i>.erl</i>.</p>

 <p>.abstr</p>
<p>Erlang abstract format as produced by <i>to_abstr</i>. It generates a <i>.beam</i> file.</p><p>Supported options: same as for <i>.erl</i>.</p>

 <p>.yrl</p>
<p>Yecc source code. It generates an <i>.erl</i> file.</p><p>Use option <i>-I</i> with the name of a file to use that file as a customized prologue file (option <i>includefile</i>).</p>

<p>Supported options: <i>-o</i>, <i>-v</i>, <i>-I</i>, <i>-W</i>.</p>

 <p>.mib</p>
<p>MIB for SNMP. It generates a <i>.bin</i> file.</p><p>Supported options: <i>-I</i>, <i>-o</i>, <i>-W</i>.</p>

 <p>.bin</p>
<p>A compiled MIB for SNMP. It generates a <i>.hrl</i> file.</p><p>Supported options: <i>-o</i>, <i>-v</i>.</p>

 <p>.rel</p>
<p>Script file. It generates a boot file.</p>
<p>Use option <i>-I</i> to name directories to be searched for application files (equivalent to the <i>path</i> in the option list for <i>systools:make_script/2</i>).</p>

<p>Supported option: <i>-o</i>.</p>

 <p>.asn1</p>
<p>ASN1 file. It creates an <i>.erl</i>, <i>.hrl</i>, and <i>.asn1db</i> file from an <i>.asn1</i> file. Also compiles the <i>.erl</i> using the Erlang compiler unless option <i>+noobj</i> is specified.</p><p>Supported options: <i>-I</i>, <i>-o</i>, <i>-b</i>, <i>-W</i>.</p>

 <p>.idl</p>
<p>IC file. It runs the IDL compiler.</p>
<p>Supported options: <i>-I</i>, <i>-o</i>.</p>

  <h3>Compile Server</h3>
<p>The compile server can be used to potentially speed up the build of multi-file projects by avoiding to start an Erlang system for each file to compile. Whether it will speed up the build depends on the nature of the project and the build machine.</p>

<p>By default, the compile server is not used. It can be enabled by giving <i>erlc</i> the option <i>-server</i> or by setting the environment variable <i>ERLC_USE_SERVER</i> to <i>yes</i> or <i>true</i>.</p>

<p>When the compile server is enabled, <i>erlc</i> will automatically use the server if it is started and start the server if has not already started. The server will terminate itself when it has been idle for some number of seconds.</p>

<p><i>erlc</i> and the compile server communicate using the Erlang distribution. The compile server is started as a hidden node, with a name that includes the current user. Thus, each user on a computer has their own compile server.</p>

<p>Using the compile server does not always speed up the build, as the compile server sometimes must be restarted to ensure correctness. Here are some examples of situations that force a restart:</p>

<p>•<i>erlc</i> wants to use a different version of Erlang than the compile server is using.</p> 

<p>•<i>erlc</i> wants to use different options for <i>erl</i> than the compile server was started with. (A change to code path using the option <i>-pa</i> could cause different parse transforms to be loaded. To be safe, the compile server will be restarted when any <i>erl</i> option is changed.)</p> 

<p>•If the current working directory for <i>erlc</i> is different from the working directory active when the compile server was started, <b>and</b> if the compile server has active jobs, it will be restarted as soon as those jobs have finished. (Build systems that build files randomly across multiple directories in parallel will probably not benefit from the compile server.)</p>  <h3>Environment Variables</h3>
<p>ERLC_EMULATOR</p>
<p>The command for starting the emulator, which must be just the path for the emulator without any parameters. Defaults to <i>erl</i> in the same directory as the <i>erlc</i> program itself, or, if it does not exist, <i>erl</i> in any of the directories specified in environment variable <i>PATH</i>.</p> <p>ERLC_USE_SERVER</p>
<p>Allowed values are <i>yes</i> or <i>true</i> to use the compile server, and <i>no</i> or <i>false</i> to not use the compile server. If other values are given, <i>erlc</i> will print a warning message and continue.</p> <p>ERLC_SERVER_ID</p>
<p>Tells <i>erlc</i> to identify the compile server by the given name, allowing a single user to run multiple unrelated builds in parallel without them affecting each other, which can be useful for shared build machines and the like. The name must be alpha­numeric, and it defaults to being empty.</p>  <h3>See Also</h3>
<p><i>erl(1)</i>, <i>compile</i>, <i>yecc</i>, <i>snmp</i></p>
