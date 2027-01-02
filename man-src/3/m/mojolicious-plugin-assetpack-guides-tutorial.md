---
title: "Mojolicious::Plugin::AssetPack::Guides::Tutorial(3)"
name: "mojolicious-plugin-assetpack-guides-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-assetpack-guides-tutorial/"
description: "Mojolicious::Plugin::AssetPack::Guides::Tutorial – AssetPack tutorial"
---

<p>Mojolicious::Plugin::AssetPack::Guides::Tutorial – AssetPack tutorial</p> <h2>OVERVIEW</h2>
<p>This guide will give detailed information about how to define assets and include them into your templates.</p>
<p>See &quot;DESCRIPTION&quot; in Mojolicious::Plugin::AssetPack for a short description of AssetPack.</p> <h2>GUIDE</h2> <h3>Loading the plugin</h3>
<p>The plugin needs to be installed an loaded before any assets can be defined:</p>

<pre>  $app-&gt;plugin(AssetPack =&gt; \%args);
</pre>
<p>Details about %args can be found under &quot;register&quot; in Mojolicious::Plugin::AssetPack, but there is one mandatory argument worth noting: &quot;pipes&quot;. &quot;pipes&quot; need to be a list of all the pipes you need to process your assets. Example:</p>

<pre>  $app-&gt;plugin(AssetPack =&gt; {pipes =&gt; [qw(Sass Css Combine)]});
</pre>
<p>Loading the plugin with the list above will enable AssetPack to process Sass and Css files, minify them and combine them into a single asset in production.</p> <h3>Optional dependencies</h3>
<p>AssetPack has only optional dependencies. The reason for that is that the dependencies should only be required while developing, and not for running the application. See &lt;https://github.com/jhthorsen/mojolicious-plugin-assetpack/blob/v2/cpanfile&gt; for a complete list, but here are the current list:</p>
<ul> <li>CSS::Minifier::XS 0.09 <p>Used to minify CSS.</p> </li> <li>CSS::Sass 3.3.0 <p>Used to process and minify CSS.</p> </li> <li>Imager::File::PNG 0.90 <p>TODO: Used to generate CSS sprites.</p> </li> <li>JavaScript::Minifier::XS 0.11 <p>Used to minify JavaScript.</p> </li>
</ul> <h3>Pipes</h3>
<p>AssetPack does not do any heavy lifting itself: All the processing is left to the pipe objects.</p>
<ul> <li>Mojolicious::Plugin::AssetPack::Pipe::CoffeeScript <p>Process CoffeeScript coffee files. Should be loaded before Mojolicious::Plugin::AssetPack::Pipe::JavaScript.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Combine <p>Combine multiple assets to one. Should be loaded last.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Css <p>Minify CSS.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Favicon <p>There is a special topic called &quot;favicon.ico&quot;, combined with the Mojolicious::Plugin::AssetPack::Pipe::Favicon pipe which can be used to describe favicons, touch icons and tile icons.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Fetch <p>Will look for &quot;url(...)&quot; in CSS files and download the related assets.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::JavaScript <p>Minify JavaScript.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Jpeg <p>Used to crush &quot;jpeg&quot; image files.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Less <p>Process Less CSS files. Should be loaded before Mojolicious::Plugin::AssetPack::Pipe::Css.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Png <p>Used to crush &quot;png&quot; image files.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Riotjs <p>Process &lt;http://riotjs.com/&gt; tag files. Should be loaded before Mojolicious::Plugin::AssetPack::Pipe::JavaScript.</p> </li> <li>Mojolicious::Plugin::AssetPack::Pipe::Sass <p>Process sass and scss files. Should be loaded before Mojolicious::Plugin::AssetPack::Pipe::Css.</p> </li>
</ul> <h3>Where to place source files</h3>
<p>The source/input files that make up a virtual asset (topic) can come from either...</p>
<p><i>On disk</i></p>
<p>AssetPack will look for source files in the &quot;assets&quot; directory, relative to the application home. Unlike the &quot;public&quot; directory, this directory is not shared on the internet, but the generated assets will still be available thanks to a custom route.</p>
<p>Mojolicious::Plugin::AssetPack::Store is a sub class of Mojolicious::Static, allowing it to find files relative to &quot;paths&quot; in Mojolicious::Static. For example, to change asset search paths, you can do:</p>

<pre>    $app-&gt;asset-&gt;store-&gt;paths([&quot;/some/new/location&quot;, &quot;/other/location&quot;]);
</pre>
<p><i>DATA section</i></p>
<p>Mojolicious::Plugin::AssetPack::Store is a sub class of Mojolicious::Static, allowing it to look for files in DATA sections of &quot;classes&quot; in Mojolicious::Static.</p>
<p>The DATA section can also be used to lookup &quot;@import&quot; files. (Currently only supported by Mojolicious::Plugin::AssetPack::Pipe::Sass)</p>
<p><i>Web</i></p>
<p>Any file starting with &quot;http&quot; or &quot;https&quot; will be downloaded from web using &quot;ua&quot; in Mojolicious::Plugin::AssetPack.</p>
<p>It will also parse recursively &quot;@import&quot; files and download those as well. (Currently only supported by Mojolicious::Plugin::AssetPack::Pipe::Sass)</p>
<p>Assets from web will be cached locally to prevent downloading new and untested assets on each application startup.</p>
<p><i>Current Mojolicious application</i></p>
<p>See &quot;DYNAMIC ASSETS&quot; in Mojolicious::Plugin::Assets::Guides::Cookbook.</p> <h3>Process assets</h3>
<p>Assets should be defined when you application starts. This can either be done using a definition file or inside you application.</p>
<p><i>Defining assets in the application</i></p>
<p>Assets can be defined using the &quot;process&quot; in Mojolicious::Plugin::AssetPack method:</p>

<pre>  $app-&gt;asset-&gt;process(
    &quot;app.css&quot; =&gt; (
      &quot;sass/bar.scss&quot;,
      &quot;foo/bar.css&quot;,
      &quot;https://github.com/Dogfalo/materialize/blob/master/sass/materialize.scss&quot;,
    )
  );
</pre>
<p>In the example above we have defined a topic named &quot;app.css&quot; which later can be included in templates. The list of files following are the source files which will make up the final asset.</p>
<p><i>Defining assets in a definition file</i></p>
<p>Moving the definition to an external file can be useful for keeping the application code tidy. The definition file should be located in the assets directory, or optionally defined it in the &quot;DATA&quot; section. The default file is called &quot;assetpack.def&quot; and will be looked up if &quot;process&quot; in Mojolicious::Plugin::AssetPack is called without arguments. Example file:</p>

<pre>  ! app.css
  &lt; sass/bar.scss
  &lt;&lt; https://github.com/Dogfalo/materialize/blob/master/sass/materialize.scss
  &lt; sass/main.scss
</pre>
<p>Empty lines and lines starting with &quot;#&quot; will be skipped. Each line starting with &quot;!&quot; will be used to define a topic (virtual asset name), and &quot;&lt;&quot; will define a source file. This means that the file above will result in (almost) the same as in the example above.</p>
<p>The idea of the line starting with &quot;&lt;&lt;&quot; is to download an external (remote) file for your convenience, which can be imported in your SASS/LESS files. The downloaded file is not included in the output asset. For example, you have &quot;sass/main.scss&quot; which depends on &quot;materialize.scss&quot; (remote file) and you need this &quot;materialize.scss&quot; file locally available to be imported in &quot;sass/main.scss&quot;. If you want to include a remote file in your output asset, use '&lt;' insteaf of '&lt;&lt;'.</p>
<p>It is also possible to add conditions:</p>

<pre>  ! app.css
  &lt; development.css [mode==development] [minify==0]
  &lt; production.css  [mode!=development]
</pre>
<p>&quot;development.css&quot; will be processed if &quot;mode&quot; in Mojolicious is &quot;development&quot; and &quot;minify&quot; in Mojolicious::Plugin::AssetPack is &quot;0&quot;. &quot;production.css&quot; will be processed if &quot;mode&quot; in Mojolicious is something else than &quot;development&quot;. This is especially useful if you want to include a JavaScript with debug flags set while developing, but switch to a smaller version without debug in production.</p> <h3>Using assets</h3>
<p>Any processed asset can be accessed by referring to a topic.</p>
<p><i>Template</i></p>
<p>An asset can be included in a template using the &quot;asset&quot; in Mojolicious::Plugin::AssetPack helper:</p>

<pre>  &lt;head&gt;
    %= asset &quot;app.css&quot;
    %= asset &quot;app.js&quot;
  &lt;/head&gt;
</pre>
<p>The &quot;asset&quot; in Mojolicious::Plugin::AssetPack helper takes additional arguments which will be passed on directly to either the &quot;javascript&quot; in Mojolicious::Plugin::TagHelpers helper or &quot;stylesheet&quot; in Mojolicious::Plugin::TagHelpers helper. Example:</p>

<pre>    %= asset &quot;app.css&quot;, media =&gt; &quot;print&quot;
</pre>
<p>In production mode, the helper above will just result in one &quot;link&quot; tag. On the other hand, if you are in &quot;development&quot; mode, it will result in on &quot;link&quot; tag per source asset.</p>
<p><i>Asset objects</i></p>
<p>It is also possible to retrieve the processed asset objects. The example below will retrieve a Mojo::Collection object holding zero or more Mojolicious::Plugin::AssetPack::Asset objects:</p>

<pre>  my $collection = $app-&gt;asset-&gt;processed(&quot;app.css&quot;);
  print $collection-&gt;map(&quot;checksum&quot;)-&gt;join(&quot;, &quot;);
</pre>
<p>This can also be used to inline assets in a template:</p>

<pre>  %= stylesheet sub { asset-&gt;processed('app.css')-&gt;map('content')-&gt;join }
</pre> <h3>Application mode</h3>
<p>The application mode will define if the assets should be combined and minified. The &quot;minify&quot; in Mojolicious::Plugin::AssetPack attribute can also be set manually if you have special needs.</p>
<p><i>Development</i></p>
<p>The assets will be processed, but not minified/combined if MOJO_MODE or &quot;mode&quot; in Mojolicious is set to &quot;development&quot;. This is to make it easier to map JavaScript or CSS bugs to a specific file and line. &quot;development&quot; is the default mode while running morbo:</p>

<pre>  $ morbo -w assets/ -w lib/ -w templates/ script/myapp
</pre>
<p><i>Any other mode</i></p>
<p>Any &quot;production&quot; mode will result in one combined and minified asset. This will save bandwidth and roundtrip time to the server.</p> <h3>Caching</h3>
<p>Processed assets will be cached to disk when possible. The process step is run so if such a processed asset exists, the process step will not be run again. Again, the external tools (less, coffee, ...) and modules (JavaScript::Minifier::XS, CSS::Sass) will only be required while developing, but can be skipped when installing an already built application.</p> <h3>Assets without topics</h3>
<p>One nifty feature is to use Mojolicious::Plugin::AssetPack for assets which do not have any pipe to process them. The reason why this comes in handy is to avoid cache issues, since changing the file on disk will generate a new URL.</p>
<p>These assets can also be defined directly in the templates, without having to be defined in the application startup process. Examples:</p>

<pre>  # &lt;img src=&quot;/asset/52e98718f0/foo.gif&quot;&gt;
  %= asset &quot;/image/foo.gif&quot;
  # &lt;img src=&quot;/asset/87652910af/baz.svg&quot;&gt;
  %= asset &quot;/image/baz.svg&quot;
  # &lt;link rel=&quot;icon&quot; href=&quot;/asset/65428718f1/bar.ico&quot;&gt;
  %= asset &quot;/image/bar.ico&quot;
  # &lt;source src=&quot;/asset/87652718f0/baz.mp3&quot; type=&quot;audio/mpeg&quot;&gt;
  %= asset &quot;/audio/baz.mp3&quot;
  # &lt;source src=&quot;/asset/52e87652f0/foo.mp4&quot; type=&quot;video/mp4&quot;&gt;
  %= asset &quot;/video/foo.mp4&quot;
  # &lt;source src=&quot;/asset/52eaz7613a/bar.ogg&quot; type=&quot;audio/ogg&quot;&gt;
  %= asset &quot;/audio/bar.ogg&quot;
  # &lt;source src=&quot;/asset/baf72618f1/foo.ogv&quot; type=&quot;audio/ogv&quot;&gt;
  %= asset &quot;/video/foo.ogv&quot;
  # &lt;source src=&quot;/asset/92118711f0/bar.webm&quot; type=&quot;audio/webm&quot;&gt;
  %= asset &quot;/video/bar.webm&quot;
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious::Plugin::AssetPack, Mojolicious::Plugin::AssetPack::Guides::Developing and Mojolicious::Plugin::AssetPack::Guides::Cookbook.</p>
