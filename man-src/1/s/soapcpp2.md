---

title: "soapcpp2(1)"
name: "soapcpp2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-soapcpp2/"
description: "soapcpp2 – the gSOAP Stub and Skeleton Compiler for C and C++"
---

<p>soapcpp2 – the gSOAP Stub and Skeleton Compiler for C and C++</p> <h2>SYNOPSIS</h2>
<pre><code>soapcpp2 [OPTIONS] INPUT</code></pre><h2>DESCRIPTION</h2>
<p>Create stubs and client and server code from input <i>INPUT</i> or standard input if <i>INPUT</i> is not specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b></dt> 
<dd>No SOAP, generate REST source code.</dd> 
<dt><b>-1</b></dt> 
<dd>Generate SOAP 1.1 source code.</dd> 
<dt><b>-2</b></dt> 
<dd>Generate SOAP 1.2 source code.</dd> 
<dt><b>-A</b></dt> 
<dd>Require HTTP SOAPAction headers to invoke server-side operations.</dd> 
<dt><b>-a</b></dt> 
<dd>Use HTTP SOAPAction with WS-Addressing to invoke server-side operations.</dd> 
<dt><b>-b</b></dt> 
<dd>Serialize byte arrays char[N] as string.</dd> 
<dt><b>-C</b></dt> 
<dd>Generate client-side source code only.</dd> 
<dt><b>-c</b></dt> 
<dd>Generate C source code.</dd> 
<dt><b>-c++</b></dt> 
<dd>Generate C++ source code (default).</dd> 
<dt><b>-c++11</b></dt> 
<dd>Generate C++ source code optimized for C++11 (compile with -std=c++11).</dd> 
<dt><b>-c++14</b></dt> 
<dd>Generate C++ source code optimized for C++14 (compile with -std=c++14).</dd> 
<dt><b>-c++17</b></dt> 
<dd>Generate C++ source code optimized for C++17 (compile with -std=c++17).</dd> 
<dt><b>-d</b><i>path</i></dt> 
<dd>Use <i>path</i> to save files.</dd> 
<dt><b>-Ec</b></dt> 
<dd>Generate extra functions for deep copying.</dd> 
<dt><b>-Ed</b></dt> 
<dd>Generate extra functions for deep deletion.</dd> 
<dt><b>-Et</b></dt> 
<dd>Generate extra functions for data traversals with callback functions.</dd> 
<dt><b>-e</b></dt> 
<dd>Generate SOAP RPC encoding style bindings (also use <b>-1</b> or <b>-2</b>).</dd> 
<dt><b>-f</b><i>N</i></dt> 
<dd>Multiple soapC files, with <i>N</i> serializer definitions per file (N&gt;=10).</dd> 
<dt><b>-g</b></dt> 
<dd>Generate XML sample messages in template format for testmsgr.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help info and exit.</dd> 
<dt><b>-I</b><i>path</i></dt> 
<dd>Use <i>path</i>(s) for <b>#import</b> (paths separated with ':').</dd> 
<dt><b>-i</b></dt> 
<dd>Generate C++ service proxies and objects inherited from <b>soap</b> struct.</dd> 
<dt><b>-j</b></dt> 
<dd>Generate C++ service proxies and objects that share a <b>soap</b> struct.</dd> 
<dt><b>-L</b></dt> 
<dd>Do not generate <b>soapClientLib</b>/<b>soapServerLib</b>.</dd> 
<dt><b>-l</b></dt> 
<dd>Generate linkable modules (experimental).</dd> 
<dt><b>-m</b></dt> 
<dd>Generate source code for the Matlab(tm) MEX compiler (deprecated).</dd> 
<dt><b>-n</b></dt> 
<dd>Use service name to rename service functions and namespace table.</dd> 
<dt><b>-p</b><i>name</i></dt> 
<dd>Save files with new prefix <i>name</i> instead of <b>soap</b>.</dd> 
<dt><b>-Q</b><i>name</i></dt> 
<dd>Use <i>name</i> as the C++ namespace, including custom serializers.</dd> 
<dt><b>-q</b><i>name</i></dt> 
<dd>Use <i>name</i> as the C++ namespace, excluding custom serializers.</dd> 
<dt><b>-r</b></dt> 
<dd>Generate soapReadme.md report.</dd> 
<dt><b>-S</b></dt> 
<dd>Generate server-side source code only.</dd> 
<dt><b>-s</b></dt> 
<dd>Generate stub and skeleton functions with strict XML validation checks.</dd> 
<dt><b>-T</b></dt> 
<dd>Generate server auto-test source code.</dd> 
<dt><b>-t</b></dt> 
<dd>Generate source code for fully <b>xsi:type</b> typed SOAP/XML messages.</dd> 
<dt><b>-u</b></dt> 
<dd>Uncomment WSDL/schema output by suppressing XML comments.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the current version and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-w</b></dt> 
<dd>Do not generate WSDL and schema files.</dd> 
<dt><b>-x</b></dt> 
<dd>Do not generate sample XML message files.</dd> 
<dt><b>-y</b></dt> 
<dd>Include C/C++ type access information in sample XML messages.</dd> 
<dt><b>-z1</b></dt> 
<dd>Compatibility: Generate old-style C++ service proxies and objects.</dd> 
<dt><b>-z2</b></dt> 
<dd>Compatibility with 2.7.x: Omit XML output for NULL pointers.</dd> 
<dt><b>-z3</b></dt> 
<dd>Compatibility up to 2.8.30: <b>_param_N</b> indexing and nillable pointers.</dd> 
<dt><b>-z4</b></dt> 
<dd>Compatibility up to 2.8.105: <b>char*</b> member defaults, even when omitted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wsdl2h/">wsdl2h</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Wana &lt;greuff@debian.org&gt;, for the Debian project (but may be used by others).</p>
