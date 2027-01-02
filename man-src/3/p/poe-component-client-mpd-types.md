---
title: "POE::Component::Client::MPD::Types(3)"
name: "poe-component-client-mpd-types"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-mpd-types/"
description: "POE::Component::Client::MPD::Types – types used in the distribution"
---

<p>POE::Component::Client::MPD::Types – types used in the distribution</p> <h2>VERSION</h2>
<p>version 2.001</p> <h2>DESCRIPTION</h2>
<p>This module implements the specific types used by the distribution, and exports them. It is using Sub::Exporter underneath, so you can use all the shenanigans to change the export names.</p>
<p>Current types defined and exported:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;Cooking&quot; - a simple enum to know what to do about that data</dd>
</dl> <ul> <li>&quot;raw&quot; - data should not be touched</li> <li>&quot;as_items&quot; - data is to be transformed as Audio::MPD::Common::Item</li> <li>&quot;as_kv&quot; - data is to be cooked as key/values (hash)</li> <li>&quot;strip_first&quot; - data should have its first field stripped</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;Transform&quot; - a simple enum to know what to do about the data, <b>after</b> it has been cooked. Possible values are:</dd>
</dl> <ul> <li>&quot;as_scalar&quot; - return the first element instead of the full list</li> <li>&quot;as_stats&quot; - transform the data from key/value to &quot;Audio::MPD::Common::Stats&quot;</li> <li>&quot;as_status&quot; - transform the data from key/value to &quot;Audio::MPD::Common::Status&quot;</li>
</ul>  <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
