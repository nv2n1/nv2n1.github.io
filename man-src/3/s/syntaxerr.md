---
title: "Syntaxerr(3)"
name: "syntaxerr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntaxerr/"
description: "Syntaxerr – Auxiliary type for reporting syntax errors"
---

<p>Syntaxerr – Auxiliary type for reporting syntax errors</p> <h2>Module</h2>
<p>Module Syntaxerr</p> <h2>Documentation</h2>
<p>Module <b>Syntaxerr</b> <br/> : <b>sig end</b></p>

<p>Auxiliary type for reporting syntax errors</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type invalid_package_type</i> = <br/> | Parameterized_types <br/> | Constrained_types <br/> | Private_types <br/> | Not_with_type <br/> | Neither_identifier_nor_with_type</p>

<p><i>type error</i> = <br/> | Unclosed <b>of</b> <b>Location.t * string * Location.t * string</b> <br/> | Expecting <b>of</b> <b>Location.t * string</b> <br/> | Not_expecting <b>of</b> <b>Location.t * string</b> <br/> | Applicative_path <b>of</b> <b>Location.t</b> <br/> | Variable_in_scope <b>of</b> <b>Location.t * string</b> <br/> | Other <b>of</b> <b>Location.t</b> <br/> | Ill_formed_ast <b>of</b> <b>Location.t * string</b> <br/> | Invalid_package_type <b>of</b> <b>Location.t * invalid_package_type</b> <br/> | Removed_string_set <b>of</b> <b>Location.t</b></p>

<p><i>exception Error</i> <b>of</b> <b>error</b></p>

<p><i>exception Escape_error</i></p>

<p><i>val location_of_error</i> : <b>error -&gt; Location.t</b></p>

<p><i>val ill_formed_ast</i> : <b>Location.t -&gt; string -&gt; 'a</b></p>
