---
title: "JSON::Schema::Modern::Vocabulary::Applicator(3)"
name: "json-schema-modern-vocabulary-applicator"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-vocabulary-applicator/"
description: "JSON::Schema::Modern::Vocabulary::Applicator – Implementation of the JSON Schema Applicator vocabulary"
---

<p>JSON::Schema::Modern::Vocabulary::Applicator – Implementation of the JSON Schema Applicator vocabulary</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>DESCRIPTION</h2>
<p>Implementation of the JSON Schema Draft 2020-12 &quot;Applicator&quot; vocabulary, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2020-12/vocab/applicator&quot; and formally specified in &lt;https://json-schema.org/draft/2020-12/json-schema-core.html#section-10&gt;.</p>
<p>Support is also provided for</p>
<ul> <li>the equivalent Draft 2019-09 keywords, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2019-09/vocab/applicator&quot; and formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-02#section-9&gt; (except for the &quot;unevaluatedItems&quot; and &quot;unevaluatedProperties&quot; keywords, which are implemented in JSON::Schema::Modern::Vocabulary::Unevaluated);</li> <li>the equivalent Draft 7 keywords that correspond to this vocabulary and are formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-01#section-6&gt;.</li> <li>the equivalent Draft 6 keywords that correspond to this vocabulary and are formally specified in &lt;https://json-schema.org/draft-06/draft-wright-json-schema-validation-01#rfc.section.6&gt;.</li> <li>the equivalent Draft 4 keywords that correspond to this vocabulary and are formally specified in &lt;https://json-schema.org/draft-04/draft-fge-json-schema-validation-00#rfc.section.5&gt;.</li>
</ul> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
