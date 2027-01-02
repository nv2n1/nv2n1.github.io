---
title: "Log::Dispatch::Configurator(3)"
name: "log-dispatch-configurator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-configurator/"
description: "Log::Dispatch::Configurator – Abstract Configurator class"
---

<p>Log::Dispatch::Configurator – Abstract Configurator class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Log::Dispatch::Configurator::Foo;
  use base qw(Log::Dispatch::Configurator);
  # should implement
  sub get_attrs_global { }
  sub get_attrs        { }
  # optional
  sub reload       { }
  sub needs_reload { }</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatch::Configurator is an abstract class of config parser. If you make new configurator implementation, you should inherit from this class.</p>
<p>See &quot;PLUGGABLE CONFIGURATOR&quot; in Log::Dispatch::Config for details.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch::Config</p>
