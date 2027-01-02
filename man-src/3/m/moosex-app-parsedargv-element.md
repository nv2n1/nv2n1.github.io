---
title: "MooseX::App::ParsedArgv::Element(3)"
name: "moosex-app-parsedargv-element"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-parsedargv-element/"
description: "MooseX::App::ParsedArgv::Element – Parsed logical element from @ARGV"
---

<p>MooseX::App::ParsedArgv::Element – Parsed logical element from @ARGV</p> <h2>DESCRIPTION</h2>
<p>Every instance of this class represents a logical entity from @ARGV</p> <h2>METHODS</h2> <h3>key</h3>
<p>Parameter value or option key</p> <h3>value</h3>
<p>Arrayref of values. A value is represented by a MooseX::App::ParsedArgv::Value object.</p> <h3>add_value</h3>
<p>Append a value</p> <h3>all_scalar_values</h3>
<p>All values as scalars (in supplied order)</p> <h3>all_values</h3>
<p>All values as MooseX::App::ParsedArgv::Value objects (in supplied order)</p> <h3>last_value</h3>
<p>Last value as MooseX::App::ParsedArgv::Value object (as given by supplied order)</p> <h3>type</h3>
<p>Type of element. Can be 'option', 'parameter' or 'extra'</p> <h3>consumed</h3>
<p>Flag that indicates if element was already consumed</p> <h3>consume</h3>
<p>Consumes element. Dies if element is already consumed</p> <h3>serialize</h3>
<p>Serializes element (Does not procuce output that is identical with original @ARGV)</p> <h3>original</h3>
<p>Tries to re-create the original input</p>
