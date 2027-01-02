---
title: "Menlo::Legacy(3)"
name: "menlo-legacy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menlo-legacy/"
description: "Menlo::Legacy – Legacy internal and client support for Menlo"
---

<p>Menlo::Legacy – Legacy internal and client support for Menlo</p> <h2>DESCRIPTION</h2>
<p>Menlo::Legacy is a package to install Menlo::CLI::Compat which is a compatibility library that implements the classic version of cpanminus internals and behavios. This is so that existing users of cpanm and API clients such as Carton, Carmel and App::cpm) can rely on the stable features and specific behaviors of cpanm.</p>
<p>This way Menlo can evolve and be refactored without the fear of breaking any downstream clients, including &quot;cpanm&quot; itself.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018- Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Menlo::CLI::Compat</p>
