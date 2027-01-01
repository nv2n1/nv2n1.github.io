---
title: "Dynlink(3)"
name: "dynlink"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynlink/"
description: "Dynlink – Dynamic loading of .cmo, .cma and .cmxs files."
---

<p>Dynlink – Dynamic loading of .cmo, .cma and .cmxs files.</p> <h2>Module</h2>
<p>Module Dynlink</p> <h2>Documentation</h2>
<p>Module <b>Dynlink</b> <br/> : <b>sig end</b></p>

<p>Dynamic loading of .cmo, .cma and .cmxs files.</p>

<p><i>val is_native</i> : <b>bool</b></p>

<p><b>true</b> if the program is native, <b>false</b> if the program is bytecode.</p>

 <h3>Dynamic loading of compiled files</h3>
<p><i>val loadfile</i> : <b>string -&gt; unit</b></p>
<p>In bytecode: load the given bytecode object file ( <b>.cmo</b> file) or bytecode library file ( <b>.cma</b> file), and link it with the running program. In native code: load the given OCaml plugin file (usually <b>.cmxs</b> ), and link it with the running program.</p>
<p>All toplevel expressions in the loaded compilation units are evaluated. No facilities are provided to access value names defined by the unit. Therefore, the unit must itself register its entry points with the main program (or a previously-loaded library) e.g. by modifying tables of functions.</p>
<p>An exception will be raised if the given library defines toplevel modules whose names clash with modules existing either in the main program or a shared library previously loaded with <b>loadfile</b> . Modules from shared libraries previously loaded with <b>loadfile_private</b> are not included in this restriction.</p>
<p>The compilation units loaded by this function are added to the &quot;allowed units&quot; list (see <b>Dynlink.set_allowed_units</b> ).</p>

<p><i>val loadfile_private</i> : <b>string -&gt; unit</b></p>
<p>Same as <b>loadfile</b> , except that the compilation units just loaded are hidden (cannot be referenced) from other modules dynamically loaded afterwards.</p>
<p>An exception will be raised if the given library defines toplevel modules whose names clash with modules existing in either the main program or a shared library previously loaded with <b>loadfile</b> . Modules from shared libraries previously loaded with <b>loadfile_private</b> are not included in this restriction.</p>
<p>An exception will also be raised if the given library defines toplevel modules whose name matches that of an interface depended on by a module existing in either the main program or a shared library previously loaded with <b>loadfile</b> . This applies even if such dependency is only a &quot;module alias&quot; dependency (i.e. just on the name rather than the contents of the interface).</p>
<p>The compilation units loaded by this function are not added to the &quot;allowed units&quot; list (see <b>Dynlink.set_allowed_units</b> ) since they cannot be referenced from other compilation units.</p>

<p><i>val adapt_filename</i> : <b>string -&gt; string</b></p>
<p>In bytecode, the identity function. In native code, replace the last extension with <b>.cmxs</b> .</p>

 <h3>Access control</h3>
<p><i>val set_allowed_units</i> : <b>string list -&gt; unit</b></p>
<p>Set the list of compilation units that may be referenced from units that are dynamically loaded in the future to be exactly the given value.</p>
<p>Initially all compilation units composing the program currently running are available for reference from dynamically-linked units. <b>set_allowed_units</b> can be used to restrict access to a subset of these units, e.g. to the units that compose the API for dynamically-linked code, and prevent access to all other units, e.g. private, internal modules of the running program.</p>
<p>Note that <b>Dynlink.loadfile</b> changes the allowed-units list.</p>

<p><i>val allow_only</i> : <b>string list -&gt; unit</b></p>

<p><b>allow_only units</b> sets the list of allowed units to be the intersection of the existing allowed units and the given list of units. As such it can never increase the set of allowed units.</p>

<p><i>val prohibit</i> : <b>string list -&gt; unit</b></p>

<p><b>prohibit units</b> prohibits dynamically-linked units from referencing the units named in list <b>units</b> by removing such units from the allowed units list. This can be used to prevent access to selected units, e.g. private, internal modules of the running program.</p>

<p><i>val main_program_units</i> : <b>unit -&gt; string list</b></p>
<p>Return the list of compilation units that form the main program (i.e. are not dynamically linked).</p>

<p><i>val public_dynamically_loaded_units</i> : <b>unit -&gt; string list</b></p>
<p>Return the list of compilation units that have been dynamically loaded via <b>loadfile</b> (and not via <b>loadfile_private</b> ). Note that compilation units loaded dynamically cannot be unloaded.</p>

<p><i>val all_units</i> : <b>unit -&gt; string list</b></p>
<p>Return the list of compilation units that form the main program together with those that have been dynamically loaded via <b>loadfile</b> (and not via <b>loadfile_private</b> ).</p>

<p><i>val allow_unsafe_modules</i> : <b>bool -&gt; unit</b></p>
<p>Govern whether unsafe object files are allowed to be dynamically linked. A compilation unit is 'unsafe' if it contains declarations of external functions, which can break type safety. By default, dynamic linking of unsafe object files is not allowed. In native code, this function does nothing; object files with external functions are always allowed to be dynamically linked.</p>

 <h3>Error reporting</h3>
<p><i>type linking_error</i> = private <br/> | Undefined_global <b>of</b> <b>string</b> <br/> | Unavailable_primitive <b>of</b> <b>string</b> <br/> | Uninitialized_global <b>of</b> <b>string</b></p>

<p><i>type error</i> = private <br/> | Not_a_bytecode_file <b>of</b> <b>string</b> <br/> | Inconsistent_import <b>of</b> <b>string</b> <br/> | Unavailable_unit <b>of</b> <b>string</b> <br/> | Unsafe_file <br/> | Linking_error <b>of</b> <b>string * linking_error</b> <br/> | Corrupted_interface <b>of</b> <b>string</b> <br/> | Cannot_open_dynamic_library <b>of</b> <b>exn</b> <br/> | Library's_module_initializers_failed <b>of</b> <b>exn</b> <br/> | Inconsistent_implementation <b>of</b> <b>string</b> <br/> | Module_already_loaded <b>of</b> <b>string</b> <br/> | Private_library_cannot_implement_interface <b>of</b> <b>string</b></p>

<p><i>exception Error</i> <b>of</b> <b>error</b></p>

<p>Errors in dynamic linking are reported by raising the <b>Error</b> exception with a description of the error. A common case is the dynamic library not being found on the system: this is reported via <b>Cannot_open_dynamic_library</b> (the enclosed exception may be platform-specific).</p>

<p><i>val error_message</i> : <b>error -&gt; string</b></p>
<p>Convert an error description to a printable message.</p>
