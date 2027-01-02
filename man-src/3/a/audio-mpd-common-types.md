---
title: "Audio::MPD::Common::Types(3)"
name: "audio-mpd-common-types"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common-types/"
description: "Audio::MPD::Common::Types – types used in the distribution"
---

<p>Audio::MPD::Common::Types – types used in the distribution</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>This module implements the specific types used by the distribution, and exports them (exporting is done by Moose::Util::TypeConstraints).</p>
<p>Current types defined:</p>
<dl> 
<dt>•</dt> 
<dd>State - a simple enumeration, allowing &quot;play&quot;, &quot;stop&quot; and &quot;pause&quot;.</dd>
</dl>
<p>It also defines a type coertion from &quot;Str&quot; to &quot;Audio::MPD::Common::Time&quot;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
