---
title: "Mojolicious::Plugin::AssetPack::Pipe::Vuejs(3)"
name: "mojolicious-plugin-assetpack-pipe-vuejs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-pipe-vuejs/"
description: "Mojolicious::Plugin::AssetPack::Pipe::Vuejs – Process .vue files"
---

<p>Mojolicious::Plugin::AssetPack::Pipe::Vuejs – Process .vue files</p> <h2>DESCRIPTION</h2>
<p>This modules is EXPERIMENTAL and based on homebrewed regexes instead of running the code through an external nodejs binary!</p>
<p>This pipe could get pulled completely from the Mojolicious::Plugin::AssetPack distribution if the problem is too hard to solve.</p> <h2>SYNOPSIS</h2>
<p>Currently only "script" and "template" is supported. "style" is not yet supported.</p><p>Here is an example ".vue" file:</p><pre><code>  &lt;template&gt;
    &lt;h1 :id="id"&gt;Example&lt;/h1&gt;
    &lt;button @click="toggle" :disabled="loading"&gt;{{loading ? "loading" : "click me!"}}&lt;/button&gt;
  &lt;/template&gt;
  &lt;script&gt;
  var initial = false;
  module.exports = {
    data: function() {
      return {id: id, loading: initial}
    },
    methods: {
      toggle: function() {
        this.loading = !this.loading;
      }
    }
  };
  &lt;/script&gt;</code></pre><p>The vuejs file above produces this output:</p><pre><code>  (function(){
  var initial = false;
  Vue.component("example", {
    data: function() {
      return {id: id, loading: initial}
    },
    methods: {
      toggle: function() {
        this.loading = !this.loading;
      }
    },
  template: "
    Example
    {{loading ? \"loading\" : \"click me!\"}}
  "}))();</code></pre><h2>METHODS</h2> <h3>process</h3>
<p>See &quot;process&quot; in Mojolicious::Plugin::AssetPack::Pipe.</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack.</p>
