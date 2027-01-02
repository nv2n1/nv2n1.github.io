---
title: "JSON::Schema::Modern::Vocabulary::FormatAnnotation(3)"
name: "json-schema-modern-vocabulary-formatannotation"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-vocabulary-formatannotation/"
description: "JSON::Schema::Modern::Vocabulary::FormatAnnotation – Implementation of the JSON Schema Format-Annotation vocabulary"
---

<p>JSON::Schema::Modern::Vocabulary::FormatAnnotation – Implementation of the JSON Schema Format-Annotation vocabulary</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>DESCRIPTION</h2>
<p>Implementation of the JSON Schema Draft 2020-12 &quot;Format-Annotation&quot; vocabulary, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2020-12/vocab/format-annotation&quot; and formally specified in &lt;https://json-schema.org/draft/2020-12/json-schema-validation.html#section-7&gt;.</p>
<p>Support is also provided for</p>
<ul> <li>the equivalent Draft 2019-09 keyword, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2019-09/vocab/format&quot; and formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-02#section-7&gt;.</li> <li>the equivalent Draft 7 keyword, as formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-01#section-7&gt;.</li> <li>the equivalent Draft 6 keyword, as formally specified in &lt;https://json-schema.org/draft-06/draft-wright-json-schema-validation-01#rfc.section.8&gt;.</li> <li>the equivalent Draft 4 keyword, as formally specified in &lt;https://json-schema.org/draft-04/draft-fge-json-schema-validation-00#rfc.section.7&gt;.</li>
</ul>
<p>It also implements format assertion behaviour in a relaxed mode, meaning the &quot;validate_formats&quot; in JSON::Schema::Modern option has been enabled, and unknown formats will not generate errors; this differs from the more strict behaviour in LJSON::Schema::Modern::Vocabulary::FormatAssertion&gt; which requires all formats used in the schema to be supported and defined.</p>
<p>When this vocabulary (the Format-Annotation vocabulary) is specified (which is the default for the draft2020-12 metaschema) and combined with the &quot;validate_formats&quot; option set to true, unimplemented formats will silently validate, but implemented formats will validate completely. Note that some formats require optional module dependencies, and the lack of these modules will generate an error.</p>
<p>When the Format-Assertion vocabulary is specified, unimplemented formats will generate an error on use.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;Format Validation&quot; in JSON::Schema::Modern</li> <li>JSON::Schema::Modern::Vocabulary::FormatAssertion</li>
</ul> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
