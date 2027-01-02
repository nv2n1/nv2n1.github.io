---
title: "Config::Model::models::Dpkg::Copyright::FillBlanks(3)"
name: "config-model-models-dpkg-copyright-fillblanks"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-copyright-fillblanks/"
description: "Config::Model::models::Dpkg::Copyright::FillBlanks – Configuration class Dpkg::Copyright::FillBlanks"
---

<p>Config::Model::models::Dpkg::Copyright::FillBlanks – Configuration class Dpkg::Copyright::FillBlanks</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>path - Perl pattern to match file path</h3>
<p>Patterns are matched from the beginning a path. I.e. &quot;share/websockify/&quot; pattern will match &quot;share/websockify/foo.rb&quot; but will not match &quot;web/share/websockify/foo.rb&quot;. See &quot;Filling the blanks&quot; in Dpkg::Copyright::Scanner for more details. <i> Optional. Type hash of node of class Dpkg::Copyright::FillBlanks::Pattern . </i></p> <h2>SEE ALSO</h2>
<ul> <li>cme</li> <li>Config::Model::models::Dpkg::Copyright::FillBlanks::Pattern</li>
</ul>
