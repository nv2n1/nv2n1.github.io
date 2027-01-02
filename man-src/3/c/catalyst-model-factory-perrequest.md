---
title: "Catalyst::Model::Factory::PerRequest(3)"
name: "catalyst-model-factory-perrequest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-model-factory-perrequest/"
description: "Catalyst::Model::Factory::PerRequest – use a plain class as a Catalyst model, instantiating it once per Catalyst request"
---

<p>Catalyst::Model::Factory::PerRequest – use a plain class as a Catalyst model, instantiating it once per Catalyst request</p> <h2>SYNOPSIS</h2>
<pre><code>This module works just like Catalyst::Model::Factory, except that a fresh instance of your adapted class is once per Catalyst request, not every time you ask for the object via "$c-&gt;model".</code></pre><h2>CUSTOMIZING</h2>
<p>You can customize your subclass just like Catalyst::Model::Adaptor. Instead of $app, though, you'll get $c, the current request context.</p> <h2>METHODS</h2>
<p>These methods are called by Catalyst, not by you:</p> <h3>COMPONENT</h3>
<p>Load your class</p> <h3>ACCEPT_CONTEXT</h3>
<p>Create an instance of your class and return it.</p> <h2>SEE ALSO</h2>
<p>For all the critical documentation, see Catalyst::Model::Adaptor.</p>
