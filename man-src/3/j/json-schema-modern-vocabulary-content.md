---
title: "JSON::Schema::Modern::Vocabulary::Content(3)"
name: "json-schema-modern-vocabulary-content"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-schema-modern-vocabulary-content/"
description: "JSON::Schema::Modern::Vocabulary::Content – Implementation of the JSON Schema Content vocabulary"
---

<p>JSON::Schema::Modern::Vocabulary::Content – Implementation of the JSON Schema Content vocabulary</p> <h2>VERSION</h2>
<p>version 0.642</p>
<p>I use a linearly-increasing version numbering scheme. No meaning should be presumed or inferred from the version being less than 1.0.</p> <h2>DESCRIPTION</h2>
<p>Implementation of the JSON Schema Draft 2020-12 &quot;Content&quot; vocabulary, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2020-12/vocab/content&quot; and formally specified in &lt;https://json-schema.org/draft/2020-12/json-schema-validation.html#section-8&gt;.</p>
<p>Support is also provided for</p>
<ul> <li>the equivalent Draft 2019-09 keywords, indicated in metaschemas with the URI &quot;https://json-schema.org/draft/2019-09/vocab/content&quot; and formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-02#section-8&gt;.</li> <li>the equivalent Draft 7 keywords that correspond to this vocabulary and are formally specified in &lt;https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-validation-01#section-8&gt;.</li>
</ul>
<p>Assertion behaviour can be enabled by toggling the &quot;validate_content_schemas&quot; in JSON::Schema::Modern option.</p>
<p>New handlers for &quot;contentEncoding&quot; and &quot;contentMediaType&quot; can be done through &quot;add_encoding&quot; in JSON::Schema::Modern and &quot;add_media_type&quot; in JSON::Schema::Modern.</p> <h2>GIVING THANKS</h2>
<p>If you found this module to be useful, please show your appreciation by adding a +1 in MetaCPAN &lt;https://metacpan.org/dist/JSON-Schema-Modern&gt; and a star in GitHub &lt;https://github.com/karenetheridge/JSON-Schema-Modern&gt;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through &lt;https://github.com/karenetheridge/JSON-Schema-Modern/issues&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p>
<p>You can also find me on the JSON Schema Slack server &lt;https://json-schema.slack.com&gt; and OpenAPI Slack server &lt;https://open-api.slack.com&gt;, which are also great resources for finding help.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>Some schema files have their own licence, in share/LICENSE.</p>
