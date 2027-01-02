---
title: "Parse::Method::Signatures::Sig(3)"
name: "parse-method-signatures-sig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-method-signatures-sig/"
description: "Parse::Method::Signatures::Sig – Method Signature"
---

<p>Parse::Method::Signatures::Sig – Method Signature</p> <h2>DESCRIPTION</h2>
<p>Represents the parsed method signature.</p> <h2>ATTRIBUTES</h2> <h3>invocant</h3> <h3>named_params</h3>
<p>A ParamCollection representing the name parameters of this signature.</p> <h3>positional_params</h3>
<p>A ParamCollection representing the positional parameters of this signature.</p> <h2>METHODS</h2> <h3>has_named_params</h3>
<p>Predicate returning true if this signature has named parameters.</p> <h3>has_positional_params</h3>
<p>Predicate returning true if this signature has positional parameters.</p> <h3>named_param</h3>
<p>Returns the Param with the specified name.</p> <h3>to_string</h3>
<p>Returns a string representation of this signature.</p> <h2>LICENSE</h2>
<p>Licensed under the same terms as Perl itself.</p>
