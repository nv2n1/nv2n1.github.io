---
title: "Mojolicious::Plugin::AssetPack::Guides::Cookbook(3)"
name: "mojolicious-plugin-assetpack-guides-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-guides-cookbook/"
description: "Mojolicious::Plugin::AssetPack::Guides::Cookbook – AssetPack recipes"
---

<p>Mojolicious::Plugin::AssetPack::Guides::Cookbook – AssetPack recipes</p> <h2>OVERVIEW</h2>
<p>This guide will provide recipes for cooking with Mojolicious::Plugin::AssetPack.</p> <h2>ASSETS FROM CUSTOM DOMAIN</h2>
<p>You might want to serve the assets from a domain different from where the main app is running. The reasons for that might be:</p>
<ul> <li>No cookies send on each request. This is especially useful when you use Mojolicious sessions as they are stored in cookies and clients send whole session with every request.</li> <li>More requests done in parallel. Browsers have limits for sending parallel request to one domain. With separate domain static files can be loaded in parallel.</li> <li>Serve files directly (by absolute url) from CDN (or Amazon S3).</li>
</ul> <h3>Synopsis</h3>
<p>You need to customize &quot;route&quot; in Mojolicious::Plugin::AssetPack to accomplish this:</p>

<pre>  $app-&gt;asset-&gt;route-&gt;to(base_url =&gt; &quot;http://cdn.example.com/my-assets/&quot;);
</pre> <h3>Caveat</h3>
<p>Many recent browsers blocks mixed content, meaning if your HTML is served over HTTPS, then you can't serve the assets over HTTP. One way to fix this is by using &quot;//&quot; instead of a scheme specific URL. Example:</p>

<pre>  base_url =&gt; &quot;//cdn.example.com/my-assets/&quot;
</pre>
<p>This will tell the browser to use the same scheme for fetching assets, as it did fetching the web page.</p> <h3>See also</h3>
<p>&lt;https://developers.google.com/speed/docs/best-practices/request#ServeFromCookielessDomain&gt;.</p> <h2>DYNAMIC ASSETS</h2>
<p>Any web asset with the hostname &quot;local&quot; will be routed to the current Mojolicious application. Example:</p>

<pre>  $ cat assetpack.def
  ! app.js
  &lt; http://local/some/resource.js
</pre>
<p>The above URL will make AssetPack issue a request to the current Mojolicious application, allowing it to render dynamic JavaScript. Example Mojolicious resource:</p>

<pre>  get &quot;/some/resource&quot; =&gt; [format =&gt; &quot;js&quot;], sub {
    my $c = shift;
    $c-&gt;render(text =&gt; sprintf &quot;rand = %s\n&quot;, rand);
  };
</pre> <h3>Sass</h3>
<p>Sass files can also be generated dynamically. Here is an example Sass file:</p>

<pre>  @import &quot;http://local/sass/dynamic&quot;;
  $color: red !default;
  body { color: $color; }
</pre>
<p>Normally, the @import statement would be left untouched, but AssetPack will (in the special case where the host is &quot;local&quot;) inline the result from that resource. This allow $color to be set from the application and override the default $color in the file above. Example:</p>

<pre>  get &quot;/sass/_dynamic&quot; =&gt; [format =&gt; &quot;scss&quot;], sub {
    my $c = shift;
    $c-&gt;render(text =&gt; &quot;\$color: black;\n&quot;);
  };
</pre>
<p>Note that this feature is EXPERIMENTAL and not compatible with standard Sass rules.</p> <h2>ONLINE ASSETS</h2>
<p>Instead of making custom AssetPack plugins, it is possible to simply include projects such as Bootstrap, FontAwesome or jQuery directly from the web instead.</p> <h3>Bootstrap</h3>
<p>The SASS version of &lt;http://getbootstrap.com&gt; can easily be included by defining it in the assetspack.def file:</p>

<pre>  $ cat - &gt; assets/assetpack.def
  ! app.css
  &lt; https://github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/_bootstrap.scss
</pre>
<p>After that, you might want to customize bootstrap. This can then be done by changing &quot;assetpack.def&quot; to:</p>

<pre>  ! app.css
  &lt;&lt; https://github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/_bootstrap.scss
  &lt; sass/main.scss
</pre>
<p>&quot;assets/sass/main.scss&quot; should then have a modified version of &lt;https://github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/_bootstrap.scss&gt;:</p>

<pre>  @import &quot;variables.scss&quot;;
  @import &quot;../cache/github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/bootstrap/mixins&quot;;
  @import &quot;../cache/github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/bootstrap/normalize&quot;;
  @import &quot;../cache/github.com/twbs/bootstrap-sass/raw/master/assets/stylesheets/bootstrap/print&quot;;
  ...
</pre>
<p>The file &quot;_variables.scss&quot; should also be copied to &quot;assets/sass&quot;.</p>
<p>(Note that the rest of the example file above is truncated)</p> <h3>Font awesome</h3>
<p>&lt;https://fortawesome.github.io/Font-Awesome/&gt; can be included with the snippet below:</p>

<pre>  $app-&gt;asset-&gt;process(
    &quot;app.css&quot; =&gt; (
      &quot;https://maxcdn.bootstrapcdn.com/font-awesome/4.5.0/css/font-awesome.min.css&quot;,
    )
  );
</pre>
<p>See also Mojolicious::Plugin::AssetPack::Pipe::Fetch for information about automatically fetching related font files.</p> <h3>Google fonts</h3>
<p>&lt;https://www.google.com/fonts&gt; can be included with this snippet:</p>

<pre>  $app-&gt;asset-&gt;process(
    &quot;app.css&quot; =&gt; (
      &quot;https://fonts.googleapis.com/css?family=Roboto:400,700&quot;,
      &quot;your-app.css&quot;,
    )
  );
</pre> <h3>JavaScript polyfills</h3>
<p>&lt;https://github.com/Modernizr/Modernizr&gt; contains a list of many shims which can be included. Here is just one example:</p>

<pre>  $app-&gt;asset-&gt;process(
    &quot;app.js&quot; =&gt; (
      &quot;http://cdnjs.cloudflare.com/ajax/libs/es5-shim/2.3.0/es5-shim.js&quot;,
      &quot;http://cdnjs.cloudflare.com/ajax/libs/es5-shim/2.3.0/es5-sham.js&quot;,
      &quot;your-app.js&quot;,
    )
  );
</pre> <h3>jQuery</h3>
<p>&lt;http://jquery.com&gt; can easily be included by referring to a CDN:</p>

<pre>  $app-&gt;asset-&gt;process(
    &quot;app.js&quot; =&gt; (
      &quot;http://code.jquery.com/jquery-1.12.0.js&quot;,
      &quot;your-app.js&quot;,
    )
  );
</pre> <h3>Materialize CSS</h3>
<p>&lt;http://materializecss.com/&gt; can be included by defining it in the assetspack.def file. Mojolicious::Plugin::AssetPack::Pipe::Sass will also discover all the &quot;@import&quot; files and download those recusively as well.</p>

<pre>  $ cat - &gt; assets/assetpack.def
  ! app.css
  &lt; https://raw.githubusercontent.com/Dogfalo/materialize/master/sass/materialize.scss
  &lt; https://fonts.googleapis.com/icon?family=Material+Icons
</pre>
<p>After that, you might want to customize Materialize. This can then be done by changing &quot;assetpack.def&quot; to:</p>

<pre>  ! app.css
  &lt;&lt; https://raw.githubusercontent.com/Dogfalo/materialize/master/sass/materialize.scss
  &lt; https://fonts.googleapis.com/icon?family=Material+Icons
  &lt; sass/main.scss
</pre>
<p>&quot;assets/sass/main.scss&quot; should then have a modified version of &lt;https://raw.githubusercontent.com/Dogfalo/materialize/master/sass/materialize.scss&gt;:</p>

<pre>  @charset &quot;UTF-8&quot;;
  @import &quot;../cache/raw.githubusercontent.com/Dogfalo/materialize/master/sass/components/prefixer&quot;;
  @import &quot;../cache/raw.githubusercontent.com/Dogfalo/materialize/master/sass/components/mixins&quot;;
  @import &quot;../cache/raw.githubusercontent.com/Dogfalo/materialize/master/sass/components/color&quot;;
  @import &quot;variables.scss&quot;;
  ...
</pre>
<p>The file &quot;_variables.scss&quot; should also be copied to &quot;assets/sass&quot;.</p>
<p>(Note that the rest of the example file above is truncated)</p> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack, Mojolicious::Plugin::AssetPack::Guides::Developing and Mojolicious::Plugin::AssetPack::Guides::Tutorial.</p>
