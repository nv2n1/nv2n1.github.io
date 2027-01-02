---
title: "Params::Validate::Dummy(3)"
name: "params-validate-dummy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-validate-dummy/"
description: "Params::Validate::Dummy – Stub for Params::Validate"
---

<p>Params::Validate::Dummy – Stub for Params::Validate</p> <h2>SYNOPSIS</h2>
<pre><code>  use Params::Validate::Dummy qw();
  use Module::Optional qw(Params::Validate);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides stub routines for those who don't have Params::Validate installed.</p>
<p>For more details, please refer to the documentation for Params::Validate.</p>
<p>The code here is just stub routines which do NOTHING at all, passing through any arguments in the API and prototypes of Params::Validate. In particular, the dummy stubs do not do defaulting, validation, untainting or anything else that Params::Validate does. If you need this functionality, either provide it yourself in the surrounding code, or don't use this module and insist that the real Params::Validate is installed.</p> <h3>&quot;validate&quot;, &quot;validate_pos&quot;</h3>
<p>The parameter list is passed through as a return value.</p> <h3>&quot;validate_with&quot;</h3>
<p>Returns the value of the params option.</p> <h3>&quot;set_options&quot;, &quot;validation_options&quot;</h3>
<p>These do nothing at all.</p> <h3>Data types: &quot;SCALAR&quot;, &quot;SCALARREF&quot;, &quot;ARRAYREF&quot;, &quot;HASHREF&quot;, &quot;GLOB&quot;, &quot;GLOBREF&quot;, &quot;BOOLEAN&quot;, &quot;CODEREF&quot;, &quot;HANDLE&quot;, &quot;OBJECT&quot;, &quot;UNDEF&quot;, &quot;UNKNOWN&quot;</h3>
<p>In the Params::Validate module, these are constants implemented by subs that return numbers. This module implements the same functions.</p> <h2>SUPPORT</h2>
<p>See Module::Optional</p>
