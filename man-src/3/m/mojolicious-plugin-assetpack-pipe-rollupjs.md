---
title: "Mojolicious::Plugin::AssetPack::Pipe::RollupJs(3)"
name: "mojolicious-plugin-assetpack-pipe-rollupjs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-rollupjs/"
description: "Mojolicious::Plugin::AssetPack::Pipe::RollupJs – Use Rollup.js module bundler"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::RollupJs – Use Rollup.js module bundler</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Lite;
  plugin AssetPack =&gt; {pipes =&gt; [qw(RollupJs)]};</code></pre><h2>DESCRIPTION</h2>
<p>Rollup is a module bundler for JavaScript which compiles small pieces of code into something larger and more complex, such as a library or application.</p>
<p>See &lt;https://rollupjs.org/&gt; for more details.</p> <h2>ATTRIBUTES</h2> <h3>external</h3>
<pre>  $array_ref = $self-&gt;external;
  $self = $self-&gt;external([&quot;vue&quot;]);
</pre>
<p>Comma-separate list of module IDs to exclude.</p> <h3>globals</h3>
<pre>  $hash_ref = $self-&gt;globals;
  $self = $self-&gt;globals({vue =&gt; &quot;Vue&quot;});
</pre>
<p>See &lt;https://rollupjs.org/guide/en#output-globals-g-globals&gt;.</p>
<p>Any module IDs defined here are added to &quot;external&quot;.</p> <h3>modules</h3>
<pre>  $array_ref = $self-&gt;modules;
  $self = $self-&gt;modules([&quot;vue&quot;]);
</pre>
<p>List of NPM modules that the JavaScript application depends on.</p> <h3>plugins</h3>
<pre>  $array_ref = $self-&gt;plugins;
  $self = $self-&gt;plugins([
            [$module_name, $import_statement, $import_function_args],
            [&quot;rollup-plugin-vue&quot;, &quot;VuePlugin&quot;],
            [&quot;rollup-plugin-node-resolve&quot;, &quot;resolve&quot;, {}],
            [&quot;rollup-plugin-commonjs&quot;, &quot;commonjs&quot;, {sourceMap =&gt; false}],
          ]);
</pre>
<p>List of NPM modules that should be loaded by Rollup.js.</p> <h2>METHODS</h2> <h3>add_global</h3>
<pre>  $self = $self-&gt;add_global($key =&gt; $value);
  $self = $self-&gt;add_global(qw(vue Vue));
</pre>
<p>Used to add a key/value pair to &quot;globals&quot;.</p> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
