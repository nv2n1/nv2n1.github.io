---
title: "Catmandu::Fix::validate(3)"
name: "catmandu-fix-validate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-validate/"
description: "Catmandu::Fix::validate – validate data and keep errors"
---

<p>Catmandu::Fix::validate – validate data and keep errors</p> <h2>SYNOPSIS</h2>
<pre><code>   # Check author field against a JSON Schema
   validate('author', JSONSchema, schema: 'my/schema.json')
   if exists(errors)
      ... # do something
   end
   # Check item against a custom validator, store in errors in 'warnings'
   validate('author', MyValidatorClass, error_field: warnings)</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix validates data with a Catmandu::Validator and stores errors in field &quot;errors&quot; for further inspection.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>error_field</dt> 
<dd>Path where to store errors. Set to &quot;errors&quot; by default.</dd>
</dl>
<p>Additional options are passed to the validator.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::valid</p>
