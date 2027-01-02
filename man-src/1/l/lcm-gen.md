---
title: "lcm-gen(1)"
name: "lcm-gen"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcm-gen/"
description: "lcm-gen – code generation tool."
---

<p>lcm-gen – code generation tool.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>lcm-gen </b><i>[options]</i> <i>FILE</i>...</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>lcm-gen</b> is the Lightweight Communications and Marshalling code generation utility. It takes as input one or more <b>.lcm</b> files containing LCM message type definitions, and generates language-specific bindings for marshalling and unmarshalling messages of the specified types.</p>
<p>Currently, <b>lcm-gen</b> is capable of generating language bindings for C, C++, Java, Python, Lua, and C#.</p>
 <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints some help text and exits.</dd> 
<dt><b>-t, --tokenize</b></dt> 
<dd>Show tokenization.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Show parsed files.</dd> 
<dt><b>--lazy</b></dt> 
<dd>Generate output file only if .lcm is newer than output file (or if output file does not already exist).</dd> 
<dt><b>--package-prefix <i>PFX</i></b></dt> 
<dd>Add package name <i>PFX</i> as a prefix to the declared package.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows version information and exits.  </dd>
</dl> <h2>C OPTIONS</h2>
<dl> 
<dt><b>-c, --c</b></dt> 
<dd>Emit C code.</dd> 
<dt><b>--c-cpath <i>DIR</i></b></dt> 
<dd>Destination directory for generated .c files. (default: current directory)</dd> 
<dt><b>--c-hpath <i>DIR</i></b></dt> 
<dd>Destination directory for generated .h files. (default: current directory)</dd> 
<dt><b>--cinclude <i>DIR</i></b></dt> 
<dd>Generated #include lines reference this directory</dd> 
<dt><b>--c-no-pubsub <i>DIR</i></b></dt> 
<dd>Do not generate _publish and _subscribe functions. This results in .c and .h files that have no linking dependencies and can be used for just marshalling, separately from liblcm. They still #include &lt;lcm/lcm_coretypes.h&gt;, so you will need to copy that file to the appropriate include path.</dd> 
<dt><b>--c-typeinfo</b></dt> 
<dd>Generate typeinfo functions for each type (experimental).  </dd>
</dl> <h2>C++ OPTIONS</h2>
<dl> 
<dt><b>-x, --cpp</b></dt> 
<dd>Emit C++ code.</dd> 
<dt><b>--cpp-hpath <i>DIR</i></b></dt> 
<dd>Destination directory for generated .hpp files. (default: current directory)</dd> 
<dt><b>--cpp-include <i>DIR</i></b></dt> 
<dd>Generated C++ #include lines reference this directory</dd> 
<dt><b>--cpp-std <i>STD</i></b></dt> 
<dd>Generated files comply with the specified C++ standard. Supported values are: c++98, c++11. Default is c++98.  </dd>
</dl> <h2>JAVA OPTIONS</h2>
<dl> 
<dt><b>-j, --java</b></dt> 
<dd>Emit Java code.</dd> 
<dt><b>--jpath <i>DIR</i></b></dt> 
<dd>Destination base directory for generated Java files. (default: current directory)</dd> 
<dt><b>--jmkdir &lt;true|false&gt;</b></dt> 
<dd>Automatically create Java source directories (default: true)</dd> 
<dt><b>--jdecl <i>STR</i></b></dt> 
<dd>String added to class declarations (default: implements lcm.lcm.LCMEncodable)</dd> 
<dt><b>--jdefaultpkg <i>PKG</i></b></dt> 
<dd>Default Java package if LCM type has no package (default: lcmtypes)  </dd>
</dl> <h2>PYTHON OPTIONS</h2>
<dl> 
<dt><b>-p, --python</b></dt> 
<dd>Emit Python code.</dd> 
<dt><b>--ppath <i>DIR</i></b></dt> 
<dd>Destination base directory for generated Python files. (default: current directory)  </dd>
</dl> <h2>LUA OPTIONS</h2>
<dl> 
<dt><b>-l, --lua</b></dt> 
<dd>Emit Lua code.</dd> 
<dt><b>--lpath <i>DIR</i></b></dt> 
<dd>Lua destination directory.  </dd>
</dl> <h2>C#.NET OPTIONS</h2>
<dl> 
<dt><b>--csharp</b></dt> 
<dd>Emit C#.NET code</dd> 
<dt><b>--csharp-path <i>DIR</i></b></dt> 
<dd>C#.NET destination directory</dd> 
<dt><b>--csharp-mkdir &lt;true|false&gt;</b></dt> 
<dd>Make C#.NET source directories automatically (default: true)</dd> 
<dt><b>--csharp-strip-dirs &lt;true|false&gt;</b></dt> 
<dd>Do not generate folders for default and root namespace (default: false)</dd> 
<dt><b>--csharp-decl <i>STR</i></b></dt> 
<dd>String added to class declarations (default: &quot; : LCM.LCM.LCMEncodable&quot;)</dd> 
<dt><b>--csharp-root-nsp <i>NSP</i></b></dt> 
<dd>Root C#.NET namespace (wrapper) added before LCM package (default: &quot;&quot;)</dd> 
<dt><b>--csharp-default-nsp <i>NSP</i></b></dt> 
<dd>Default C#.NET namespace if LCM type has no package (default: LCMTypes)  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>lcm-gen is part of the Lightweight Communications and Marshalling (LCM) project. Permission is granted to copy, distribute and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version. See the file COPYING in the LCM distribution for more details regarding distribution.</p>
<p>LCM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details. You should have received a copy of the GNU Lesser General Public License along with LCM; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Albert Huang.</p>
