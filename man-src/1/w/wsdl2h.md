---

title: "wsdl2h(1)"
name: "wsdl2h"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wsdl2h/"
description: "wsdl2h – the gSOAP WSDL/WADL/XSD processor for C and C++"
---

<p>wsdl2h – the gSOAP WSDL/WADL/XSD processor for C and C++</p> <h2>SYNOPSIS</h2>
<pre><code>wsdl2h [OPTIONS] SOURCE ...</code></pre><h2>DESCRIPTION</h2>
<p>Converts a <b>WSDL</b> or <b>XSD</b> input file, or from an HTTP address, <i>SOURCE</i> to a declaration file that can be parsed by <b><a href="/docs/linux/man/1-soapcpp2/">soapcpp2</a></b>(1). If no <i>SOURCE</i> argument is specified, read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Generate indexed struct names for local elements with anonymous types.</dd> 
<dt><b>-b</b></dt> 
<dd>Bi-directional operations (duplex ops) added to serve one-way responses.</dd> 
<dt><b>-c</b></dt> 
<dd>Generate C source code.</dd> 
<dt><b>-c++</b></dt> 
<dd>Generate C++ source code (default).</dd> 
<dt><b>-c++11</b></dt> 
<dd>Generate C++11 source code.</dd> 
<dt><b>-c++14</b></dt> 
<dd>Generate C++14 source code.</dd> 
<dt><b>-c++17</b></dt> 
<dd>Generate C++17 source code.</dd> 
<dt><b>-D</b></dt> 
<dd>Make attribute members with default/fixed values optional with pointers.</dd> 
<dt><b>-d</b></dt> 
<dd>Use DOM to populate <b>xs</b>:<i>any</i>, <b>xs</b>:<i>anyType</i> and <b>xs</b>:<i>anyAttribute</i>.</dd> 
<dt><b>-e</b></dt> 
<dd>Do not qualify enum names.</dd> 
<dt><b>-F</b></dt> 
<dd>Add transient members to structs to simulate struct-type derivation in C.</dd> 
<dt><b>-f</b></dt> 
<dd>Generate flat C++ class hierarchy by removing inheritance.</dd> 
<dt><b>-g</b></dt> 
<dd>Generate global top-level element and attribute declarations.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help info and exit.</dd> 
<dt><b>-I</b><i>path</i></dt> 
<dd>Use <i>path</i> to locate WSDL and XSD files.</dd> 
<dt><b>-i</b></dt> 
<dd>Do not import (advanced option).</dd> 
<dt><b>-j</b></dt> 
<dd>Do not generate <b>SOAP_ENV__Header</b> and <b>SOAP_ENV__Detail</b> definitions.</dd> 
<dt><b>-k</b></dt> 
<dd>Do not generate <b>SOAP_ENV__Header</b> mustUnderstand qualifiers.</dd> 
<dt><b>-L</b></dt> 
<dd>Generate less documentation by removing generic @note comments.</dd> 
<dt><b>-l</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-M</b></dt> 
<dd>Suppress error &quot;must understand element with <b>wsdl</b>:<i>required</i>='true'&quot;.</dd> 
<dt><b>-m</b></dt> 
<dd>Use <b>xsd.h</b> module to import primitive types.</dd> 
<dt><b>-N</b><i>name</i></dt> 
<dd>Use <i>name</i> for service prefixes to produce a service for each binding.</dd> 
<dt><b>-n</b><i>name</i></dt> 
<dd>Use <i>name</i> as the base namespace prefix instead of <b>ns</b>.</dd> 
<dt><b>-O1</b></dt> 
<dd>Optimize by omitting duplicate choice/sequence members.</dd> 
<dt><b>-O2</b></dt> 
<dd>Optimize -O1 and omit unused schema types (unreachable from roots).</dd> 
<dt><b>-O3</b></dt> 
<dd>Optimize -O2 and omit unused schema root attributes.</dd> 
<dt><b>-O4</b></dt> 
<dd>Optimize -O3 and omit unused schema root elements (use only with WSDLs).</dd> 
<dt><b>-Ow2</b></dt> 
<dd>Optimize -O2 while retaining all derived types of used base types.</dd> 
<dt><b>-Ow3</b></dt> 
<dd>Optimize -O3 while retaining all derived types of used base types.</dd> 
<dt><b>-Ow4</b></dt> 
<dd>Optimize -O4 while retaining all derived types of used base types.</dd> 
<dt><b>-o</b><i>file</i></dt> 
<dd>Output to file <i>file</i>.</dd> 
<dt><b>-P</b></dt> 
<dd>Do not create polymorphic types inherited from <b>xsd__anyType</b>.</dd> 
<dt><b>-p</b></dt> 
<dd>Create polymorphic types inherited from base <b>xsd__anyType</b>.</dd> 
<dt><b>-Q</b></dt> 
<dd>Make <b>xsd__anySimpleType</b> equal to <b>xsd__anyType</b> to use as the base type.</dd> 
<dt><b>-q</b><i>name</i></dt> 
<dd>Use <i>name</i> for the C++ namespace of all declarations.</dd> 
<dt><b>-R</b></dt> 
<dd>Generate REST operations for REST bindings specified in a WSDL.</dd> 
<dt><b>-r</b><i>host</i>[:<i>port</i>[:<i>uid</i>:<i>pwd</i>]]</dt> 
<dd>Connect via proxy <i>host</i>, <i>port</i> and proxy credentials <i>uid</i> and <i>pwd</i>.</dd> 
<dt><b>-r</b>:<i>uid</i>:<i>pwd</i></dt> 
<dd>Connect with authentication credentials <i>uid</i> and <i>pwd</i>.</dd> 
<dt><b>-S</b><i>name</i></dt> 
<dd>Use <i>name</i> instead of <b>soap</b> for the C++ class members with soap contexts.</dd> 
<dt><b>-s</b></dt> 
<dd>Do not generate STL code (no <b>std::string</b> and no <b>std::vector</b>).</dd> 
<dt><b>-t</b><i>file</i></dt> 
<dd>Use type map file <i>file</i> instead of the default file <b>typemap.dat</b>.</dd> 
<dt><b>-U</b></dt> 
<dd>Allow UTF-8-encoded Unicode C/C++ identifiers when mapping XML tag names.</dd> 
<dt><b>-u</b></dt> 
<dd>Do not generate unions.</dd> 
<dt><b>-V</b></dt> 
<dd>Display the current version and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-W</b></dt> 
<dd>Suppress warnings.</dd> 
<dt><b>-w</b></dt> 
<dd>Always wrap response parameters in a response struct (&lt;=1.1.4 behavior).</dd> 
<dt><b>-X</b></dt> 
<dd>Do not qualify part names to disambiguate doc/lit wrapped patterns.</dd> 
<dt><b>-x</b></dt> 
<dd>Do not generate <b>_XML</b> <i>any</i>/<i>anyAttribute</i> extensibility elements.</dd> 
<dt><b>-y</b></dt> 
<dd>Generate typedef synonyms for structs and enums.</dd> 
<dt><b>-z1</b></dt> 
<dd>Compatibility with 2.7.6e: Generate pointer-based arrays.</dd> 
<dt><b>-z2</b></dt> 
<dd>Compatibility with 2.7.7-2.7.15: (un)qualify element/attribute references.</dd> 
<dt><b>-z3</b></dt> 
<dd>Compatibility with 2.7.16-2.8.7: (un)qualify element/attribute references.</dd> 
<dt><b>-z4</b></dt> 
<dd>Compatibility up to 2.8.11: Do not generate union structs in <b>std::vector</b>.</dd> 
<dt><b>-z5</b></dt> 
<dd>Compatibility up to 2.8.15: Do not include minor improvements.</dd> 
<dt><b>-z6</b></dt> 
<dd>Compatibility up to 2.8.17: Do not include minor improvements.</dd> 
<dt><b>-z7</b></dt> 
<dd>Compatibility up to 2.8.59: Do not generate <b>std::vector</b> of class of union.</dd> 
<dt><b>-z8</b></dt> 
<dd>Compatibility up to 2.8.74: Do not generate qualifiers for doc/lit wrapped patterns.</dd> 
<dt><b>-z9</b></dt> 
<dd>Compatibility up to 2.8.93: Always qualify element/attribute references.</dd> 
<dt><b>-z10</b></dt> 
<dd>Compatibility up to 2.8.96: Generate qualifiers even when defined w/o namespace.</dd> 
<dt><b>-_</b></dt> 
<dd>Do not generate _USCORE (replace with Unicode code point _x005f).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-soapcpp2/">soapcpp2</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Wana &lt;greuff@debian.org&gt;, for the Debian project (but may be used by others).</p>
