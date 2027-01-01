---
title: "Attr_helper(3)"
name: "attr_helper"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attr_helper/"
description: "Attr_helper – Helpers for attributes"
---

<p>Attr_helper – Helpers for attributes</p> <h2>Module</h2>
<p>Module Attr_helper</p> <h2>Documentation</h2>
<p>Module <b>Attr_helper</b> <br/> : <b>sig end</b></p>

<p>Helpers for attributes</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type error</i> = <br/> | Multiple_attributes <b>of</b> <b>string</b> <br/> | No_payload_expected <b>of</b> <b>string</b></p>

<p><i>val get_no_payload_attribute</i> : <b>string -&gt; Parsetree.attributes -&gt; string Asttypes.loc option</b></p>
<p>The <b>string</b> argument of the following functions is the name of the attribute we are looking for. If the argument is <b>&quot;foo&quot;</b> , these functions will find attributes with the name <b>&quot;foo&quot;</b> or <b>&quot;ocaml.foo&quot;</b></p>

<p><i>val has_no_payload_attribute</i> : <b>string -&gt; Parsetree.attributes -&gt; bool</b></p>

<p><i>exception Error</i> <b>of</b> <b>Location.t * error</b></p>

<p><i>val report_error</i> : <b>error Format_doc.format_printer</b></p>

<p><i>val report_error_doc</i> : <b>error Format_doc.printer</b></p>
