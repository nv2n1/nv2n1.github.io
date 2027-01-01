---
title: "snmpc(1)"
name: "snmpc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpc/"
description: "snmpc – SNMP MIB compiler frontend"
---

<p>snmpc – SNMP MIB compiler frontend</p> <h2>SYNOPSIS</h2>
<pre><code>snmpc [options] file.mib | file.bin</code></pre><h2>DESCRIPTION</h2>
<p>The <i>snmpc</i> program provides a way to run the SNMP MIB compiler of the Erlang system.</p>

<p><i>snmpc</i> compiles an SNMP MIB file. See compile/1,2 for more information.</p>

<p>It can also be used to generate a header file (<i>.hrl</i>) with definitions of Erlang constants for the objects in the MIB. See mib_to_hrl/1.</p>
 <h3>Compiler options</h3>
<p>The following options are supported (note that most of these relate to the compilation of the MIB file):</p>
<p>--help</p>
<p>Prints help info.</p>
 <p>--version</p>
<p>Prints application and mib format version.</p>
 <p>--verbosity verbosity</p>
<p>Print debug info.</p>
<p><i>verbosity</i> = <i>trace</i> | <i>debug</i> | <i>log</i> | <i>info</i> | <i>silence</i></p>

<p>Defaults to <i>silence</i>.</p>

 <p>--warnings | --W</p>
<p>Print warning messages.</p>

 <p>--wae | --Werror</p>
<p>Warnings as errors. Indicates that warnings shall be treated as errors.</p>
 <p>--o directory</p>
<p>The directory where the compiler should place the output files. If not specified, output files will be placed in the current working directory.</p>
 <p>--i Directory</p>
<p>Specifies the path to search for imported (compiled) MIB files. By default, the current working directory is always included.</p>
<p>This option can be present several times, each time specifying <i>one</i> path.</p>

 <p>--il Directory</p>
<p>This option (include_lib), specifies a list of directories to search for imported MIBs. It assumes that the first element in the directory name corresponds to an OTP application. The compiler will find the current installed version. For example, the value [&quot;snmp/mibs/&quot;] will be replaced by [&quot;snmp-3.1.1/mibs/&quot;] (or what the current version may be in the system). The current directory and the &quot;snmp-home&quot;/priv/mibs/ are always listed last in the include path.</p>
 <p>--sgc</p>
<p>This option (skip group check), if present, disables the group check of the mib compiler. That is, should the OBJECT-GROUP and the NOTIFICATION-GROUP macro(s) be checked for correctness or not.</p>
 <p>--dep</p>
<p>Keep deprecated definition(s). If not specified the compiler will ignore deprecated definitions.</p>
 <p>--desc</p>
<p>The DESCRIPTION field will be included.</p>
 <p>--ref</p>
<p>The REFERENCE field will be included.</p>
 <p>--imp</p>
<p>The IMPORTS field will be included.</p>
 <p>--mi</p>
<p>The MODULE-IDENTITY field will be included.</p>
 <p>--mc</p>
<p>The MODULE-COMPLIANCE field will be included.</p>
 <p>--ac</p>
<p>The AGENT-CAPABILITIES field will be included.</p>
 <p>--mod module</p>
<p>The module which implements all the instrumentation functions.</p>
<p>The name of all instrumentation functions must be the same as the corresponding managed object it implements.</p>

 <p>--nd</p>
<p>The default instrumentation functions will <i>not</i> be used if a managed object have no instrumentation function. Instead this will be reported as an error, and the compilation aborts.</p> <p>--rrnac</p>
<p>This option, if present, specifies that the row name assign check shall not be done strictly according to the SMI (which allows only the value 1).</p>
<p>With this option, all values greater than zero is allowed (&gt;= 1). This means that the error will be converted to a warning.</p>

<p>By default it is not included, but if this option is present it will be.</p>

  <h3>SEE ALSO</h3>
<p><a href="/docs/linux/man/1-erlc/">erlc</a>(1), <i>compile</i>, <i>snmpc</i></p>
