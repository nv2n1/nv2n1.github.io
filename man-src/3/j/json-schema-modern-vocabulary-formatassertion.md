---
title: "JSON::Schema::Modern::Vocabulary::FormatAssertion(3)"
name: "json-schema-modern-vocabulary-formatassertion"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-vocabulary-formatassertion/"
description: "JSON::Schema::Modern::Vocabulary::FormatAssertion – Implementation of the JSON Schema Format-Assertion vocabulary"
---

<p>JSON::Schema::Modern::Vocabulary::FormatAssertion – Implementation of the JSON Schema Format-Assertion vocabulary</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>DESCRIPTION</h2>
<p>Implementation of the JSON Schema Draft 2020-12 &quot;Format-Assertion&quot; vocabulary, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2020-12/vocab/format-assertion&quot; and formally specified in &lt;https://json-schema.org/draft/2020-12/json-schema-validation.html#section-7&gt;.</p>
<p>Support is also provided for</p>
<ul> <li>the equivalent Draft 2019-09 keyword, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2019-09/vocab/format&quot; and formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-02#section-7&gt;.</li> <li>the equivalent Draft 7 keyword, as formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-01#section-7&gt;.</li> <li>the equivalent Draft 6 keyword, as formally specified in &lt;https://json-schema.org/draft-06/draft-wright-json-schema-validation-01#rfc.section.8&gt;.</li> <li>the equivalent Draft 4 keyword, as formally specified in &lt;https://json-schema.org/draft-04/draft-fge-json-schema-validation-00#rfc.section.7&gt;.</li>
</ul>
<p>Assertion behaviour can be enabled by &quot;/json-schema.org/draft/2020-12/json-schema-core.html#rfc.section.8.1.2/referencing this vocabulary explicitly&quot; in https: in a metaschema's $vocabulary keyword, or by toggling the &quot;validate_formats&quot; in JSON::Schema::Modern option.</p>
<p>When the Format-Annotation vocabulary is specified (which is the default for the draft2020-12 metaschema) and combined with the &quot;validate_formats&quot; option set to true, unimplemented formats will silently validate, but implemented formats will validate completely. Note that some formats require optional module dependencies, and the lack of these modules will generate an error.</p>
<p>When this vocabulary (the Format-Assertion vocabulary) is specified, unimplemented formats will generate an error on use.</p>
<p>Overrides to particular format implementations, or additions of new ones, can be done through &quot;format_validations&quot; in JSON::Schema::Modern.</p>
<p>Format &quot;uri-template&quot; is not yet implemented. Use of this format will always result in an error.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;Format Validation&quot; in JSON::Schema::Modern</li> <li>JSON::Schema::Modern::Vocabulary::FormatAnnotation</li>
</ul> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
