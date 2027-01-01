---
title: "cli-ildasm(1)"
name: "cli-ildasm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cli-ildasm/"
description: "monodis – CIL image content dumper and disassembler."
---

<p>monodis – CIL image content dumper and disassembler.</p> <h2>SYNOPSIS</h2>
<pre><code>monodis [-h] [--help] [--output=FILENAME] [--mscorlib] [--assembly] [--assemblyref] [--classlayout] [--constant] [--customattr] [--declsec] [--event] [--exported] [--fields] [--file] [--forward-decls] [--genericpar] [--implmap] [--interface] [--manifest] [--marshal] [--memberref] [--method] [--methodimpl] [--methodsem] [--methodspec] [--module] [--moduleref] [--mresources] [--presources] [--nested] [--param] [--parconst] [--property] [--propertymap] [--standalonesig] [--typedef] [--typeref] [--typespec] [--blob] [--strings] [--userstrings] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>monodis</i> program is used to dump the contents an ECMA/ISO CIL image (contained in .EXE files that contain extended PE/COFF CIL code).</p>
<p>To roundtrip assemblies using ilasm, it is best to use the --output argument, as that will make monodis save the embedded resources in files that can later be properly embedded back by ilasm.</p>
<p>Additionally, the tool can be used to dump the contents of the various ECMA CIL metadata tables.</p> <h2>OPTIONS</h2>
<p>The following Generic options are supported:</p>
<dl> 
<dt><i>--help , -h</i></dt> 
<dd>Displays usage instructions.</dd> 
<dt><i>--output=FILENAME</i></dt> 
<dd>Write output into <i>FILENAME</i> and dump any embedded managed resources.</dd> 
<dt><i>--mscorlib</i></dt> 
<dd>For non-corlib assemblies, use &quot;mscorlib&quot; as the assembly name. This is useful for round-tripping the IL with ilasm.</dd> 
<dt><i>--show-method-tokens</i></dt> 
<dd>Display tokens for disassembled methods.</dd> 
<dt><i>--show-tokens</i></dt> 
<dd>Display tokens for strings, types, methods, fields, etc.</dd>
</dl> <h2>OPTIONS TO DISPLAY METADATA TABLES</h2>
<p>The following options are used to display metadata tables instead of disassembling the CIL image.</p>
<dl> 
<dt><i>--assembly</i></dt> 
<dd>Dumps the contents of the Assembly table.</dd> 
<dt><i>--assemblyref</i></dt> 
<dd>Dumps the contents of the AssemblyRef table.</dd> 
<dt><i>--classlayout</i></dt> 
<dd>Dumps the contents of the ClassLayout table.</dd> 
<dt><i>--constant</i></dt> 
<dd>Dumps the contents of the Constant table.</dd> 
<dt><i>--customattr</i></dt> 
<dd>Dumps the contents of the CustomAttribute table.</dd> 
<dt><i>--declsec</i></dt> 
<dd>Dumps the contents of the DeclSec table.</dd> 
<dt><i>--event</i></dt> 
<dd>Dumps the contents of the Event table.</dd> 
<dt><i>--exported</i></dt> 
<dd>Dumps the contents of the ExportedType table.</dd> 
<dt><i>--fields</i></dt> 
<dd>Dumps the contents of the Field table.</dd> 
<dt><i>--file</i></dt> 
<dd>Dumps the contents of the File table.</dd> 
<dt><i>--forward-decls</i></dt> 
<dd>Dumps forward declarations for classes.</dd> 
<dt><i>--genericpar</i></dt> 
<dd>Dumps the contents of the GenericParam table.</dd> 
<dt><i>--implmap</i></dt> 
<dd>Dumps the contents of the ImplMap table.</dd> 
<dt><i>--interface</i></dt> 
<dd>Dumps the contents of the InterfaceImpl table.</dd> 
<dt><i>--manifest</i></dt> 
<dd>Dumps the contents of the ManifestResource table.</dd> 
<dt><i>--marshal</i></dt> 
<dd>Dumps the contents of the FieldMarshal table.</dd> 
<dt><i>--memberref</i></dt> 
<dd>Dumps the contents of the MemberRef table.</dd> 
<dt><i>--method</i></dt> 
<dd>Dumps the contents of the MethodDef table.</dd> 
<dt><i>--methodimpl</i></dt> 
<dd>Dumps the contents of the MethodImpl table.</dd> 
<dt><i>--methodspec</i></dt> 
<dd>Dumps the contents of the MethodSpec table.</dd> 
<dt><i>--methodsem</i></dt> 
<dd>Dumps the contents of the MethodSemantics table.</dd> 
<dt><i>--module</i></dt> 
<dd>Dumps the contents of the Module table.</dd> 
<dt><i>--moduleref</i></dt> 
<dd>Dumps the contents of the ModuleRef table.</dd> 
<dt><i>--mresources</i></dt> 
<dd>Saves all the managed resources embedded in the assembly into the current directory. To get a list of the embedded resources use the --manifest option.</dd> 
<dt><i>--presources</i></dt> 
<dd>Prints offsets and names of manifest resources embedded in the assembly.</dd> 
<dt><i>--nested</i></dt> 
<dd>Dumps the contents of the NestedClass table.</dd> 
<dt><i>--param</i></dt> 
<dd>Dumps the contents of the Param table.</dd> 
<dt><i>--parconst</i></dt> 
<dd>Dumps the contents of the GenericParameterConstraint table.</dd> 
<dt><i>--property</i></dt> 
<dd>Dumps the contents of the Property table.</dd> 
<dt><i>--propertymap</i></dt> 
<dd>Dumps the contents of the PropertyMap table.</dd> 
<dt><i>--standalonesig</i></dt> 
<dd>Dumps the contents of the StandAloneSig table.</dd> 
<dt><i>--typedef</i></dt> 
<dd>Dumps the contents of the TypeDef table.</dd> 
<dt><i>--typespec</i></dt> 
<dd>Dumps the contents of the TypeSpec table.</dd> 
<dt><i>--typeref</i></dt> 
<dd>Dumps the contents of the TypeRef table.</dd> 
<dt><i>--blob</i></dt> 
<dd>Dumps the entire contents of the blob stream as hex.</dd> 
<dt><i>--strings</i></dt> 
<dd>Dumps the contents of the Strings heap.</dd> 
<dt><i>--userstrings</i></dt> 
<dd>Dumps the contents of the User-Strings heap</dd>
</dl>
<p>If no flags are specified the program dumps the content of the image in a format that can be used to rountrip the code.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>MONO_PATH</i></dt> 
<dd>Provides a search path to mono and mint where to look for library files. Directories are separated by the platform path separator (colons on unix). Example: <b>/home/username/lib:/usr/local/mono/lib</b></dd>
</dl> <h2>AUTHOR</h2>
<p>monodis was written by Miguel de Icaza, Paolo Molaro and Dietmar Maurer.</p> <h2>SEE ALSO</h2>
<p><b>pedump(1)</b></p>
