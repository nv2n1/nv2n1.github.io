---
title: "Mojolicious::Guides::Rendering(3)"
name: "mojolicious-guides-rendering"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-rendering/"
description: "Mojolicious::Guides::Rendering – Rendering content"
---

<p>Mojolicious::Guides::Rendering – Rendering content</p> <h2>OVERVIEW</h2>
<p>This document explains content generation with the Mojolicious renderer.</p> <h2>CONCEPTS</h2>
<p>Essentials every Mojolicious developer should know.</p> <h3>Renderer</h3>
<p>The renderer is a tiny black box turning stash data into actual responses utilizing multiple template systems and data encoding modules.</p>

<pre>  {text =&gt; 'Hello.'}                 -&gt; 200 OK, text/html, 'Hello.'
  {json =&gt; {x =&gt; 3}}                 -&gt; 200 OK, application/json, '{&quot;x&quot;:3}'
  {text =&gt; 'Oops.', status =&gt; '410'} -&gt; 410 Gone, text/html, 'Oops.'
</pre>
<p>Templates can be automatically detected if enough information is provided by the developer or routes. Template names are expected to follow the &quot;template.format.handler&quot; scheme, with &quot;template&quot; defaulting to &quot;controller/action&quot; or the route name, &quot;format&quot; defaulting to &quot;html&quot; and &quot;handler&quot; to &quot;ep&quot;.</p>

<pre>  {controller =&gt; 'users', action =&gt; 'list'} -&gt; 'users/list.html.ep'
  {template =&gt; 'foo', format =&gt; 'txt'}      -&gt; 'foo.txt.ep'
  {template =&gt; 'foo', handler =&gt; 'epl'}     -&gt; 'foo.html.epl'
</pre>
<p>The &quot;controller&quot; value gets converted from &quot;CamelCase&quot; to &quot;snake_case&quot; using &quot;decamelize&quot; in Mojo::Util and &quot;-&quot; characters replaced with &quot;/&quot;.</p>

<pre>  {controller =&gt; 'My::Users', action =&gt; 'add'} -&gt; 'my/users/add.html.ep'
  {controller =&gt; 'my-users', action =&gt; 'show'} -&gt; 'my/users/show.html.ep'
</pre>
<p>All templates should be in the &quot;templates&quot; directories of the application, which can be customized with &quot;paths&quot; in Mojolicious::Renderer, or one of the the &quot;DATA&quot; sections from &quot;classes&quot; in Mojolicious::Renderer.</p>

<pre>  __DATA__
  @@ time.html.ep
  % use Time::Piece;
  % my $now = localtime;
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Time&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;The time is &lt;%= $now-&gt;hms %&gt;.&lt;/body&gt;
  &lt;/html&gt;
  @@ hello.txt.ep
  ...
</pre>
<p>The renderer can be easily extended to support additional template systems with plugins, but more about that later.</p> <h3>Embedded Perl</h3>
<p>Mojolicious includes a minimalistic but very powerful template system out of the box called Embedded Perl or &quot;ep&quot; for short. It is based on Mojo::Template and allows the embedding of Perl code right into actual content using a small set of special tags and line start characters. For all templates strict, warnings, utf8 and Perl 5.16 features are automatically enabled.</p>

<pre>  &lt;% Perl code %&gt;
  &lt;%= Perl expression, replaced with XML escaped result %&gt;
  &lt;%== Perl expression, replaced with result %&gt;
  &lt;%# Comment, useful for debugging %&gt;
  &lt;%% Replaced with &quot;&lt;%&quot;, useful for generating templates %&gt;
  % Perl code line, treated as &quot;&lt;% line =%&gt;&quot; (explained later)
  %= Perl expression line, treated as &quot;&lt;%= line %&gt;&quot;
  %== Perl expression line, treated as &quot;&lt;%== line %&gt;&quot;
  %# Comment line, useful for debugging
  %% Replaced with &quot;%&quot;, useful for generating templates
</pre>
<p>Tags and lines work pretty much the same, but depending on context one will usually look a bit better. Semicolons get automatically appended to all expressions.</p>

<pre>  &lt;% my $i = 10; %&gt;
  &lt;ul&gt;
    &lt;% for my $j (1 .. $i) { %&gt;
      &lt;li&gt;
        &lt;%= $j %&gt;
      &lt;/li&gt;
    &lt;% } %&gt;
  &lt;/ul&gt;
  % my $i = 10;
  &lt;ul&gt;
    % for my $j (1 .. $i) {
      &lt;li&gt;
        %= $j
      &lt;/li&gt;
    % }
  &lt;/ul&gt;
</pre>
<p>Aside from differences in whitespace handling, both examples generate similar Perl code, a naive translation could look like this.</p>

<pre>  my $output = '';
  my $i = 10;
  $output .= '&lt;ul&gt;';
  for my $j (1 .. $i) {
    $output .= '&lt;li&gt;';
    $output .= xml_escape scalar + $j;
    $output .= '&lt;/li&gt;';
  }
  $output .= '&lt;/ul&gt;';
  return $output;
</pre>
<p>An additional equal sign can be used to disable escaping of the characters &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot;, &quot;'&quot; and &quot;&quot;&quot; in results from Perl expressions, which is the default to prevent XSS attacks against your application.</p>

<pre>  &lt;%= 'I ♥ Mojolicious!' %&gt;
  &lt;%== '&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;' %&gt;
</pre>
<p>Only Mojo::ByteStream objects are excluded from automatic escaping.</p>

<pre>  &lt;%= b('&lt;p&gt;I ♥ Mojolicious!&lt;/p&gt;') %&gt;
</pre>
<p>Whitespace characters around tags can be trimmed by adding an additional equal sign to the end of a tag.</p>

<pre>  &lt;% for (1 .. 3) { %&gt;
    &lt;%= 'Trim all whitespace characters around this expression' =%&gt;
  &lt;% } %&gt;
</pre>
<p>Newline characters can be escaped with a backslash.</p>

<pre>  This is &lt;%= 1 + 1 %&gt; a\
  single line
</pre>
<p>And a backslash in front of a newline character can be escaped with another backslash.</p>

<pre>  This will &lt;%= 1 + 1 %&gt; result\\
  in multiple\\
  lines
</pre>
<p>A newline character gets appended automatically to every template, unless the last character is a backslash. And empty lines at the end of a template are ignored.</p>

<pre>  There is &lt;%= 1 + 1 %&gt; no newline at the end here\
</pre>
<p>At the beginning of the template, stash values that don't have invalid characters in their name get automatically initialized as normal variables, and the controller object as both $self and $c.</p>

<pre>  $c-&gt;stash(name =&gt; 'tester');
  Hello &lt;%= $name %&gt; from &lt;%= $c-&gt;tx-&gt;remote_address %&gt;.
</pre>
<p>A prefix like &quot;myapp.*&quot; is commonly used for stash values that you don't want to expose in templates.</p>

<pre>  $c-&gt;stash('myapp.name' =&gt; 'tester');
</pre>
<p>There are also many helper functions available, but more about that later.</p>

<pre>  &lt;%= dumper {foo =&gt; 'bar'} %&gt;
</pre> <h2>BASICS</h2>
<p>Most commonly used features every Mojolicious developer should know about.</p> <h3>Automatic rendering</h3>
<p>The renderer can be manually started by calling the method &quot;render&quot; in Mojolicious::Controller, but that's usually not necessary, because it will get automatically called if nothing has been rendered after the router finished its work. This also means you can have routes pointing only to templates without actual actions.</p>

<pre>  $c-&gt;render;
</pre>
<p>There is one big difference though, by calling it manually you can make sure that templates use the current controller object, and not the default controller specified with the attribute &quot;controller_class&quot; in Mojolicious.</p>

<pre>  $c-&gt;render_later;
</pre>
<p>You can also disable automatic rendering with the method &quot;render_later&quot; in Mojolicious::Controller, which can be very useful to delay rendering when a non-blocking operation has to be performed first.</p> <h3>Rendering templates</h3>
<p>The renderer will always try to detect the right template, but you can also use the &quot;template&quot; stash value to render a specific one. Everything before the last slash will be interpreted as the subdirectory path in which to find the template.</p>

<pre>  # foo/bar/baz.*.*
  $c-&gt;render(template =&gt; 'foo/bar/baz');
</pre>
<p>Choosing a specific &quot;format&quot; and &quot;handler&quot; is just as easy.</p>

<pre>  # foo/bar/baz.txt.epl
  $c-&gt;render(template =&gt; 'foo/bar/baz', format =&gt; 'txt', handler =&gt; 'epl');
</pre>
<p>Because rendering a specific template is the most common task it also has a shortcut.</p>

<pre>  $c-&gt;render('foo/bar/baz');
</pre>
<p>If you're not sure in advance if a template actually exists, you can also use the method &quot;render_maybe&quot; in Mojolicious::Controller to try multiple alternatives.</p>

<pre>  $c-&gt;render_maybe('localized/baz') or $c-&gt;render('foo/bar/baz');
</pre> <h3>Rendering to strings</h3>
<p>Sometimes you might want to use the rendered result directly instead of generating a response, for example, to send emails, this can be done with &quot;render_to_string&quot; in Mojolicious::Controller.</p>

<pre>  my $html = $c-&gt;render_to_string('mail');
</pre>
<p>No encoding will be performed, making it easy to reuse the result in other templates or to generate binary data.</p>

<pre>  my $pdf = $c-&gt;render_to_string('invoice', format =&gt; 'pdf');
  $c-&gt;render(data =&gt; $pdf, format =&gt; 'pdf');
</pre>
<p>All arguments passed will get localized automatically and are only available during this render operation.</p> <h3>Template variants</h3>
<p>To make your application look great on many different devices you can also use the &quot;variant&quot; stash value to choose between different variants of your templates.</p>

<pre>  # foo/bar/baz.html+phone.ep
  # foo/bar/baz.html.ep
  $c-&gt;render('foo/bar/baz', variant =&gt; 'phone');
</pre>
<p>This can be done very liberally since it only applies when a template with the correct name actually exists and falls back to the generic one otherwise.</p> <h3>Rendering inline templates</h3>
<p>Some renderers such as &quot;ep&quot; allow templates to be passed &quot;inline&quot;.</p>

<pre>  $c-&gt;render(inline =&gt; 'The result is &lt;%= 1 + 1 %&gt;.');
</pre>
<p>Since auto-detection depends on a path you might have to supply a &quot;handler&quot; too.</p>

<pre>  $c-&gt;render(inline =&gt; &quot;&lt;%= shift-&gt;param('foo') %&gt;&quot;, handler =&gt; 'epl');
</pre> <h3>Rendering text</h3>
<p>Characters can be rendered to bytes with the &quot;text&quot; stash value, the given content will be automatically encoded with &quot;encoding&quot; in Mojolicious::Renderer.</p>

<pre>  $c-&gt;render(text =&gt; 'I ♥ Mojolicious!');
</pre> <h3>Rendering data</h3>
<p>Bytes can be rendered with the &quot;data&quot; stash value, no encoding will be performed.</p>

<pre>  $c-&gt;render(data =&gt; $bytes);
</pre> <h3>Rendering JSON</h3>
<p>The &quot;json&quot; stash value allows you to pass Perl data structures to the renderer which get directly encoded to JSON with Mojo::JSON.</p>

<pre>  $c-&gt;render(json =&gt; {foo =&gt; [1, 'test', 3]});
</pre> <h3>Status code</h3>
<p>Response status codes can be changed with the &quot;status&quot; stash value.</p>

<pre>  $c-&gt;render(text =&gt; 'Oops.', status =&gt; 500);
</pre> <h3>Content type</h3>
<p>The &quot;Content-Type&quot; header of the response is actually based on the MIME type mapping of the &quot;format&quot; stash value.</p>

<pre>  # Content-Type: text/plain
  $c-&gt;render(text =&gt; 'Hello.', format =&gt; 'txt');
  # Content-Type: image/png
  $c-&gt;render(data =&gt; $bytes, format =&gt; 'png');
</pre>
<p>These mappings can be easily extended or changed with &quot;types&quot; in Mojolicious.</p>

<pre>  # Add new MIME type
  $app-&gt;types-&gt;type(md =&gt; 'text/markdown');
</pre> <h3>Stash data</h3>
<p>Any of the native Perl data types can be passed to templates as references through the &quot;stash&quot; in Mojolicious::Controller.</p>

<pre>  $c-&gt;stash(description =&gt; 'web framework');
  $c-&gt;stash(frameworks  =&gt; ['Catalyst', 'Mojolicious', 'mojo.js']);
  $c-&gt;stash(spinoffs    =&gt; {minion =&gt; 'job queue'});
  %= $description
  %= $frameworks-&gt;[1]
  %= $spinoffs-&gt;{minion}
</pre>
<p>Since everything is just Perl normal control structures just work.</p>

<pre>  % for my $framework (@$frameworks) {
    &lt;%= $framework %&gt; is a &lt;%= $description %&gt;.
  % }
  % if (my $description = $spinoffs-&gt;{minion}) {
    Minion is a &lt;%= $description %&gt;.
  % }
</pre>
<p>For templates that might get rendered in different ways and where you're not sure if a stash value will actually be set, you can just use the helper &quot;stash&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  % if (my $spinoffs = stash 'spinoffs') {
    Minion is a &lt;%= $spinoffs-&gt;{minion} %&gt;.
  % }
</pre> <h3>Helpers</h3>
<p>Helpers are little functions you can use in templates as well as application and controller code.</p>

<pre>  # Template
  %= dumper [1, 2, 3]
  # Application
  my $serialized = $app-&gt;dumper([1, 2, 3]);
  # Controller
  my $serialized = $c-&gt;dumper([1, 2, 3]);
</pre>
<p>We differentiate between default helpers, which are more general purpose like &quot;dumper&quot; in Mojolicious::Plugin::DefaultHelpers, and tag helpers like &quot;link_to&quot; in Mojolicious::Plugin::TagHelpers, which are template specific and mostly used to generate HTML tags.</p>

<pre>  %= link_to Mojolicious =&gt; 'https://mojolicious.org'
</pre>
<p>In controllers you can also use the method &quot;helpers&quot; in Mojolicious::Controller to fully qualify helper calls and ensure that they don't conflict with existing methods you may already have.</p>

<pre>  my $serialized = $c-&gt;helpers-&gt;dumper([1, 2, 3]);
</pre>
<p>A list of all built-in helpers can be found in Mojolicious::Plugin::DefaultHelpers and Mojolicious::Plugin::TagHelpers.</p> <h3>Static files</h3>
<p>Static files are automatically served from the &quot;public&quot; directories of the application, which can be customized with &quot;paths&quot; in Mojolicious::Static, or one of the &quot;DATA&quot; sections from &quot;classes&quot; in Mojolicious::Static. And if that's not enough you can also serve them manually with &quot;reply-&gt;static&quot; in Mojolicious::Plugin::DefaultHelpers and &quot;reply-&gt;file&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    $c-&gt;reply-&gt;static('index.html');
  };
  get '/some_download' =&gt; sub ($c) {
    $c-&gt;res-&gt;headers-&gt;content_disposition('attachment; filename=bar.png;');
    $c-&gt;reply-&gt;static('foo/bar.png');
  };
  get '/leak' =&gt; sub ($c) {
    $c-&gt;reply-&gt;file('/etc/passwd');
  };
  app-&gt;start;
</pre>
<p>By default static files do not use a prefix and are simply served with a higher precedence than routes. This can be changed with &quot;prefix&quot; in Mojolicious::Static.</p>

<pre>  # Serve static files only with a &quot;/static&quot; prefix
  $app-&gt;static-&gt;prefix('/static');
</pre>
<p>To allow for the prefix to be configured dynamically, you can use &quot;url_for_file&quot; in Mojolicious::Controller to generate URLs with it. Many tag helpers will also use the prefix automatically when it makes sense.</p> <h3>Static assets</h3>
<p>While Mojolicious does not have any special support for frontend frameworks like Vue.js &lt;https://vuejs.org&gt; and React &lt;https://reactjs.org&gt;, the &quot;public/assets&quot; directory is reserved for static assets created by bundlers like Webpack &lt;https://webpack.js.org&gt; and Rollup.js &lt;https://rollupjs.org&gt; ahead of time. Asset files can be of any type, they just have to follow the &quot;[name].[checksum].[extensions]&quot; naming scheme, like &quot;myapp.ab1234cd5678ef.js&quot;. You can then use &quot;url_for_asset&quot; in Mojolicious::Controller or &quot;asset_tag&quot; in Mojolicious::Plugin::TagHelpers to generate URLs without having to know the checksum.</p>

<pre>  # &quot;/assets/myapp.ab1234cd5678ef.js&quot;
  $c-&gt;url_for_asset('/myapp.js');
  # &quot;&lt;script src=&quot;/assets/myapp.ab1234cd5678ef.js&quot;&gt;&lt;/script&gt;&quot;
  $c-&gt;asset_tag('/myapp.js');
</pre>
<p>If your application runs in &quot;development&quot; mode, all assets will be served with a &quot;Cache-Control: no-cache&quot; header, to speed up development by preventing browser caching. Additionally all assets following the &quot;[name].development.[extensions]&quot; naming scheme, like &quot;myapp.development.js&quot;, have a higher precedence than assets with checksums. That way you can just overwrite your assets during development, instead of having to manually delete them each time they are rebuilt with a different checksum.</p>

<pre>  # &quot;/assets/foo/bar.development.js&quot;
  $c-&gt;url_for_asset('/foo/bar.js');
</pre>
<p>Webpack configuration &lt;https://webpack.js.org/configuration/&gt; example (&quot;webpack.config.js&quot;):</p>

<pre>  import Path from '@mojojs/path';
  const isDev = process.env.MOJO_MODE === 'development';
  export default {
    output: {
      filename: isDev ? '[name].development.js' : '[name].[chunkhash].js',
      path: Path.currentFile().sibling('public', 'assets').toString(),
      publicPath: ''
    },
    // Add your own rules and entry point here
  };
</pre>
<p>Rollup configuration &lt;https://rollupjs.org/guide/en/#configuration-files&gt; example (&quot;rollup.config.js&quot;):</p>

<pre>  import Path from '@mojojs/path';
  const isDev = process.env.MOJO_MODE === 'development';
  export default {
    output: {
      entryFileNames: isDev ? '[name].development.[ext]' : '[name].[hash].[ext]',
      dir: Path.currentFile().sibling('public', 'assets').toString(),
      format: 'iife'
    },
    // Add your own rules and entry point here
  };
</pre>
<p>Everything else is up to your bundler of choice, so you need to consult its documentation for further information. And where you keep your asset sources, such as &quot;.vue&quot; and &quot;.jsx&quot; files, is not important, as long as your bundler can find them. Using a directory named &quot;assets&quot; or &quot;frontend&quot; in your application root directory is a good best practice though.</p> <h3>Content negotiation</h3>
<p>For resources with different representations and that require truly RESTful content negotiation you can also use &quot;respond_to&quot; in Mojolicious::Plugin::DefaultHelpers instead of &quot;render&quot; in Mojolicious::Controller.</p>

<pre>  # /hello (Accept: application/json) -&gt; &quot;json&quot;
  # /hello (Accept: application/xml)  -&gt; &quot;xml&quot;
  # /hello.json                       -&gt; &quot;json&quot;
  # /hello.xml                        -&gt; &quot;xml&quot;
  # /hello?_format=json               -&gt; &quot;json&quot;
  # /hello?_format=xml                -&gt; &quot;xml&quot;
  $c-&gt;respond_to(
    json =&gt; {json =&gt; {hello =&gt; 'world'}},
    xml  =&gt; {text =&gt; '&lt;hello&gt;world&lt;/hello&gt;'}
  );
</pre>
<p>The best possible representation will be automatically selected from the &quot;_format&quot; &quot;GET&quot;/&quot;POST&quot; parameter, &quot;format&quot; stash value or &quot;Accept&quot; request header and stored in the &quot;format&quot; stash value. To change MIME type mappings for the &quot;Accept&quot; request header or the &quot;Content-Type&quot; response header you can use &quot;types&quot; in Mojolicious.</p>

<pre>  $c-&gt;respond_to(
    json =&gt; {json =&gt; {hello =&gt; 'world'}},
    html =&gt; sub {
      $c-&gt;content_for(head =&gt; '&lt;meta name=&quot;author&quot; content=&quot;sri&quot;&gt;');
      $c-&gt;render(template =&gt; 'hello', message =&gt; 'world')
    }
  );
</pre>
<p>Callbacks can be used for representations that are too complex to fit into a single render call.</p>

<pre>  # /hello (Accept: application/json) -&gt; &quot;json&quot;
  # /hello (Accept: text/html)        -&gt; &quot;html&quot;
  # /hello (Accept: image/png)        -&gt; &quot;any&quot;
  # /hello.json                       -&gt; &quot;json&quot;
  # /hello.html                       -&gt; &quot;html&quot;
  # /hello.png                        -&gt; &quot;any&quot;
  # /hello?_format=json                -&gt; &quot;json&quot;
  # /hello?_format=html                -&gt; &quot;html&quot;
  # /hello?_format=png                 -&gt; &quot;any&quot;
  $c-&gt;respond_to(
    json =&gt; {json =&gt; {hello =&gt; 'world'}},
    html =&gt; {template =&gt; 'hello', message =&gt; 'world'},
    any  =&gt; {text =&gt; '', status =&gt; 204}
  );
</pre>
<p>And if no viable representation could be found, the &quot;any&quot; fallback will be used or an empty 204 response rendered automatically.</p>

<pre>  # /hello                      -&gt; &quot;html&quot;
  # /hello (Accept: text/html)  -&gt; &quot;html&quot;
  # /hello (Accept: text/xml)   -&gt; &quot;xml&quot;
  # /hello (Accept: text/plain) -&gt; undef
  # /hello.html                 -&gt; &quot;html&quot;
  # /hello.xml                  -&gt; &quot;xml&quot;
  # /hello.txt                  -&gt; undef
  # /hello?_format=html          -&gt; &quot;html&quot;
  # /hello?_format=xml           -&gt; &quot;xml&quot;
  # /hello?_format=txt           -&gt; undef
  if (my $format = $c-&gt;accepts('html', 'xml')) {
    ...
  }
</pre>
<p>For even more advanced negotiation logic you can also use the helper &quot;accepts&quot; in Mojolicious::Plugin::DefaultHelpers.</p> <h3>Rendering &quot;exception&quot; and &quot;not_found&quot; pages</h3>
<p>By now you've probably already encountered the built-in 404 (Not Found) and 500 (Server Error) pages, that get rendered automatically when you make a mistake. Those are fallbacks for when your own exception handling fails, which can be especially helpful during development. You can also render them manually with the helpers &quot;reply-&gt;exception&quot; in Mojolicious::Plugin::DefaultHelpers and &quot;reply-&gt;not_found&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Scalar::Util qw(looks_like_number);
  get '/divide/:dividend/by/:divisor' =&gt; sub ($c) {
    my $dividend = $c-&gt;param('dividend');
    my $divisor  = $c-&gt;param('divisor');
    # 404
    return $c-&gt;reply-&gt;not_found unless looks_like_number $dividend &amp;&amp; looks_like_number $divisor;
    # 500
    return $c-&gt;reply-&gt;exception('Division by zero!') if $divisor == 0;
    # 200
    $c-&gt;render(text =&gt; $dividend / $divisor);
  };
  app-&gt;start;
</pre>
<p>You can change the templates of those pages, since you most likely want to show your users something more closely related to your application in production. The renderer will always try to find &quot;exception.$mode.$format.*&quot; or &quot;not_found.$mode.$format.*&quot; before falling back to the built-in default templates.</p>

<pre>  use Mojolicious::Lite;
  get '/dies' =&gt; sub { die 'Intentional error' };
  app-&gt;start;
  __DATA__
  @@ exception.production.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Server error&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
      &lt;h1&gt;Exception&lt;/h1&gt;
      &lt;p&gt;&lt;%= $exception-&gt;message %&gt;&lt;/p&gt;
      &lt;h1&gt;Stash&lt;/h1&gt;
      &lt;pre&gt;&lt;%= dumper $snapshot %&gt;&lt;/pre&gt;
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The default exception format is &quot;html&quot;, but that can be changed at application and controller level. By default there are handlers for &quot;html&quot;, &quot;txt&quot; and &quot;json&quot; available. There are also various exception helpers in Mojolicious::Plugin::DefaultHelpers for you to overload to change the default behavior.</p>

<pre>  use Mojolicious::Lite -signatures;
  app-&gt;exception_format('json');
  get '/json' =&gt; sub ($c) {
    die 'Just a test';
  };
  get '/txt' =&gt; sub ($c) {
    $c-&gt;exception_format('txt');
    die 'Just a test';
  };
  app-&gt;start;
</pre>
<p>The hook &quot;before_render&quot; in Mojolicious makes even more advanced customizations possible by allowing you to intercept and modify the arguments passed to the renderer.</p>

<pre>  use Mojolicious::Lite -signatures;
  hook before_render =&gt; sub ($c, $args) {
    # Make sure we are rendering the exception template
    return unless my $template = $args-&gt;{template};
    return unless $template eq 'exception';
    # Switch to JSON rendering if content negotiation allows it
    return unless $c-&gt;accepts('json');
    $args-&gt;{json} = {exception =&gt; $c-&gt;stash('exception')};
  };
  get '/' =&gt; sub { die &quot;This sho...ALL GLORY TO THE HYPNOTOAD!\n&quot; };
  app-&gt;start;
</pre> <h3>Layouts</h3>
<p>Most of the time when using &quot;ep&quot; templates you will want to wrap your generated content in an HTML skeleton, thanks to layouts that's absolutely trivial.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; {template =&gt; 'foo/bar'};
  app-&gt;start;
  __DATA__
  @@ foo/bar.html.ep
  % layout 'mylayout';
  Hello World!
  @@ layouts/mylayout.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;MyApp&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>You just select the right layout template with the helper &quot;layout&quot; in Mojolicious::Plugin::DefaultHelpers and place the result of the current template with the helper &quot;content&quot; in Mojolicious::Plugin::DefaultHelpers. You can also pass along normal stash values to the &quot;layout&quot; helper.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; {template =&gt; 'foo/bar'};
  app-&gt;start;
  __DATA__
  @@ foo/bar.html.ep
  % layout 'mylayout', title =&gt; 'Hi there';
  Hello World!
  @@ layouts/mylayout.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;&lt;%= $title %&gt;&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>Instead of the &quot;layout&quot; helper you could also just use the &quot;layout&quot; stash value, or call &quot;render&quot; in Mojolicious::Controller with the &quot;layout&quot; argument.</p>

<pre>  $c-&gt;render(template =&gt; 'mytemplate', layout =&gt; 'mylayout');
</pre>
<p>To set a &quot;layout&quot; stash value application-wide you can use &quot;defaults&quot; in Mojolicious.</p>

<pre>  $app-&gt;defaults(layout =&gt; 'mylayout');
</pre>
<p>Layouts can also be used with &quot;render_to_string&quot; in Mojolicious::Controller, but the &quot;layout&quot; value needs to be passed as a render argument (not a stash value).</p>

<pre>  my $html = $c-&gt;render_to_string('reminder', layout =&gt; 'mail');
</pre> <h3>Partial templates</h3>
<p>You can break up bigger templates into smaller, more manageable chunks. These partial templates can also be shared with other templates. Just use the helper &quot;include&quot; in Mojolicious::Plugin::DefaultHelpers to include one template into another.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; {template =&gt; 'foo/bar'};
  app-&gt;start;
  __DATA__
  @@ foo/bar.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    %= include '_header', title =&gt; 'Howdy'
    &lt;body&gt;Bar&lt;/body&gt;
  &lt;/html&gt;
  @@ _header.html.ep
  &lt;head&gt;&lt;title&gt;&lt;%= $title %&gt;&lt;/title&gt;&lt;/head&gt;
</pre>
<p>You can name partial templates however you like, but a leading underscore is a commonly used naming convention.</p> <h3>Reusable template blocks</h3>
<p>It's never fun to repeat yourself, that's why you can build reusable template blocks in &quot;ep&quot; that work very similar to normal Perl functions, with the &quot;begin&quot; and &quot;end&quot; keywords. Just be aware that both keywords are part of the surrounding tag and not actual Perl code, so there can only be whitespace after &quot;begin&quot; and before &quot;end&quot;.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; 'welcome';
  app-&gt;start;
  __DATA__
  @@ welcome.html.ep
  &lt;% my $block = begin %&gt;
    % my $name = shift;
    Hello &lt;%= $name %&gt;.
  &lt;% end %&gt;
  &lt;%= $block-&gt;('Wolfgang') %&gt;
  &lt;%= $block-&gt;('Baerbel') %&gt;
</pre>
<p>A naive translation of the template to Perl code could look like this.</p>

<pre>  my $output = '';
  my $block  = sub ($name) {
    my $output = '';
    $output .= 'Hello ';
    $output .= xml_escape scalar + $name;
    $output .= '.';
    return Mojo::ByteStream-&gt;new($output);
  };
  $output .= xml_escape scalar + $block-&gt;('Wolfgang');
  $output .= xml_escape scalar + $block-&gt;('Baerbel');
  return $output;
</pre>
<p>While template blocks cannot be shared between templates, they are most commonly used to pass parts of a template to helpers.</p> <h3>Adding helpers</h3>
<p>You should always try to keep your actions small and reuse as much code as possible. Helpers make this very easy, they get passed the current controller object as first argument, and you can use them to do pretty much anything an action could do.</p>

<pre>  use Mojolicious::Lite -signatures;
  helper debug =&gt; sub ($c, $str) {
    $c-&gt;app-&gt;log-&gt;debug($str);
  };
  get '/' =&gt; sub ($c) {
    $c-&gt;debug('Hello from an action!');
  } =&gt; 'index';
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  % debug 'Hello from a template!';
</pre>
<p>Helpers can also accept template blocks as last argument, this for example, allows very pleasant to use tag helpers and filters. Wrapping the helper result into a Mojo::ByteStream object can prevent accidental double escaping.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::ByteStream;
  helper trim_newline =&gt; sub ($c, $block) {
    my $result = $block-&gt;();
    $result =~ s/\n//g;
    return Mojo::ByteStream-&gt;new($result);
  };
  get '/' =&gt; 'index';
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  %= trim_newline begin
    Some text.
    %= 1 + 1
    More text.
  % end
</pre>
<p>Similar to stash values, you can use a prefix like &quot;myapp.*&quot; to keep helpers from getting exposed in templates as functions, and to organize them into namespaces as your application grows. Every prefix automatically becomes a helper that returns a proxy object containing the current controller object and on which you can call the nested helpers.</p>

<pre>  use Mojolicious::Lite -signatures;
  helper 'cache_control.no_caching'   =&gt; sub ($c) { $c-&gt;res-&gt;headers-&gt;cache_control('private, max-age=0, no-cache') };
  helper 'cache_control.five_minutes' =&gt; sub ($c) { $c-&gt;res-&gt;headers-&gt;cache_control('public, max-age=300') };
  get '/news' =&gt; sub ($c) {
    $c-&gt;cache_control-&gt;no_caching;
    $c-&gt;render(text =&gt; 'Always up to date.');
  };
  get '/some_older_story' =&gt; sub ($c) {
    $c-&gt;cache_control-&gt;five_minutes;
    $c-&gt;render(text =&gt; 'This one can be cached for a bit.');
  };
  app-&gt;start;
</pre>
<p>While helpers can also be redefined, this should only be done very carefully to avoid conflicts.</p> <h3>Content blocks</h3>
<p>The helper &quot;content_for&quot; in Mojolicious::Plugin::DefaultHelpers allows you to pass whole blocks of content from one template to another. This can be very useful when your layout has distinct sections, such as sidebars, where content should be inserted by the template.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; 'foo';
  app-&gt;start;
  __DATA__
  @@ foo.html.ep
  % layout 'mylayout';
  % content_for header =&gt; begin
    &lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;text/html&quot;&gt;
  % end
  &lt;div&gt;Hello World!&lt;/div&gt;
  % content_for header =&gt; begin
    &lt;meta http-equiv=&quot;Pragma&quot; content=&quot;no-cache&quot;&gt;
  % end
  @@ layouts/mylayout.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;%= content 'header' %&gt;&lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>Forms</h3>
<p>To build HTML forms more efficiently you can use tag helpers like &quot;form_for&quot; in Mojolicious::Plugin::TagHelpers, which can automatically select a request method for you if a route name is provided. And since most browsers only allow forms to be submitted with &quot;GET&quot; and &quot;POST&quot;, but not request methods like &quot;PUT&quot; or &quot;DELETE&quot;, they are spoofed with an &quot;_method&quot; query parameter.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; 'form';
  # PUT  /nothing
  # POST /nothing?_method=PUT
  put '/nothing' =&gt; sub ($c) {
    # Prevent double form submission with redirect
    my $value = $c-&gt;param('whatever');
    $c-&gt;flash(confirmation =&gt; &quot;We did nothing with your value ($value).&quot;);
    $c-&gt;redirect_to('form');
  };
  app-&gt;start;
  __DATA__
  @@ form.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;body&gt;
      % if (my $confirmation = flash 'confirmation') {
        &lt;p&gt;&lt;%= $confirmation %&gt;&lt;/p&gt;
      % }
      %= form_for nothing =&gt; begin
        %= text_field whatever =&gt; 'I ♥ Mojolicious!'
        %= submit_button
      % end
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>The helpers &quot;flash&quot; in Mojolicious::Plugin::DefaultHelpers and &quot;redirect_to&quot; in Mojolicious::Plugin::DefaultHelpers are often used together to prevent double form submission, allowing users to receive a confirmation message that will vanish if they decide to reload the page they've been redirected to.</p> <h3>Form validation</h3>
<p>You can use &quot;validation&quot; in Mojolicious::Plugin::DefaultHelpers to validate &quot;GET&quot; and &quot;POST&quot; parameters submitted to your application. All unknown fields will be ignored by default, so you have to decide which should be required or optional before you can perform checks on their values. Every check is performed right away, so you can use the results immediately to build more advanced validation logic with methods like &quot;is_valid&quot; in Mojolicious::Validator::Validation.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    # Check if parameters have been submitted
    my $v = $c-&gt;validation;
    return $c-&gt;render('index') unless $v-&gt;has_data;
    # Validate parameters (&quot;pass_again&quot; depends on &quot;pass&quot;)
    $v-&gt;required('user')-&gt;size(1, 20)-&gt;like(qr/^[a-z0-9]+$/);
    $v-&gt;required('pass_again')-&gt;equal_to('pass') if $v-&gt;optional('pass')-&gt;size(7, 500)-&gt;is_valid;
    # Check if validation failed
    return $c-&gt;render('index') if $v-&gt;has_error;
    # Render confirmation
    $c-&gt;render('thanks');
  };
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;
      &lt;style&gt;
        label.field-with-error { color: #dd7e5e }
        input.field-with-error { background-color: #fd9e7e }
      &lt;/style&gt;
    &lt;/head&gt;
    &lt;body&gt;
      %= form_for index =&gt; begin
        %= label_for user =&gt; 'Username (required, 1-20 characters, a-z/0-9)'
        &lt;br&gt;
        %= text_field 'user', id =&gt; 'user'
        %= submit_button
        &lt;br&gt;
        %= label_for pass =&gt; 'Password (optional, 7-500 characters)'
        &lt;br&gt;
        %= password_field 'pass', id =&gt; 'pass'
        &lt;br&gt;
        %= label_for pass_again =&gt; 'Password again (equal to the value above)'
        &lt;br&gt;
        %= password_field 'pass_again', id =&gt; 'pass_again'
      % end
    &lt;/body&gt;
  &lt;/html&gt;
  @@ thanks.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;&lt;body&gt;Thank you &lt;%= validation-&gt;param('user') %&gt;.&lt;/body&gt;&lt;/html&gt;
</pre>
<p>Form elements generated with tag helpers from Mojolicious::Plugin::TagHelpers will automatically remember their previous values and add the class &quot;field-with-error&quot; for fields that failed validation to make styling with CSS easier.</p>

<pre>  &lt;label class=&quot;field-with-error&quot; for=&quot;user&quot;&gt;
    Username (required, only characters e-t)
  &lt;/label&gt;
  &lt;input class=&quot;field-with-error&quot; type=&quot;text&quot; name=&quot;user&quot; value=&quot;sri&quot;&gt;
</pre>
<p>For a full list of available checks see also &quot;CHECKS&quot; in Mojolicious::Validator.</p> <h3>Adding form validation checks</h3>
<p>Validation checks can be registered with &quot;add_check&quot; in Mojolicious::Validator and return a false value if they were successful. A true value may be used to pass along additional information which can then be retrieved with &quot;error&quot; in Mojolicious::Validator::Validation.</p>

<pre>  use Mojolicious::Lite -signatures;
  # Add &quot;range&quot; check
  app-&gt;validator-&gt;add_check(range =&gt; sub ($v, $name, $value, $min, $max) {
    return $value &lt; $min || $value &gt; $max;
  });
  get '/' =&gt; 'form';
  post '/test' =&gt; sub ($c) {
    # Validate parameters with custom check
    my $v = $c-&gt;validation;
    $v-&gt;required('number')-&gt;range(3, 23);
    # Render form again if validation failed
    return $c-&gt;render('form') if $v-&gt;has_error;
    # Prevent double form submission with redirect
    $c-&gt;flash(number =&gt; $v-&gt;param('number'));
    $c-&gt;redirect_to('form');
  };
  app-&gt;start;
  __DATA__
  @@ form.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;body&gt;
      % if (my $number = flash 'number') {
        &lt;p&gt;Thanks, the number &lt;%= $number %&gt; was valid.&lt;/p&gt;
      % }
      %= form_for test =&gt; begin
        % if (my $err = validation-&gt;error('number')) {
          &lt;p&gt;
            %= 'Value is required.' if $err-&gt;[0] eq 'required'
            %= 'Value needs to be between 3 and 23.' if $err-&gt;[0] eq 'range'
          &lt;/p&gt;
        % }
        %= text_field 'number'
        %= submit_button
      % end
    &lt;/body&gt;
  &lt;/html&gt;
</pre> <h3>Cross-site request forgery</h3>
<p>CSRF is a very common attack on web applications that trick your logged in users to submit forms they did not intend to send, with something as mundane as a link. All you have to do, to protect your users from this, is to add an additional hidden field to your forms with &quot;csrf_field&quot; in Mojolicious::Plugin::TagHelpers, and validate it with &quot;csrf_protect&quot; in Mojolicious::Validator::Validation.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; {template =&gt; 'target'};
  post '/' =&gt; sub ($c) {
    # Check CSRF token
    my $v = $c-&gt;validation;
    return $c-&gt;render(text =&gt; 'Bad CSRF token!', status =&gt; 403) if $v-&gt;csrf_protect-&gt;has_error('csrf_token');
    my $city = $v-&gt;required('city')-&gt;param('city');
    $c-&gt;render(text =&gt; &quot;Low orbit ion cannon pointed at $city!&quot;) unless $v-&gt;has_error;
  } =&gt; 'target';
  app-&gt;start;
  __DATA__
  @@ target.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;body&gt;
      %= form_for target =&gt; begin
        %= csrf_field
        %= label_for city =&gt; 'Which city to point low orbit ion cannon at?'
        %= text_field 'city', id =&gt; 'city'
        %= submit_button
      %= end
    &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>For Ajax requests and the like, you can also generate a token directly with the helper &quot;csrf_token&quot; in Mojolicious::Plugin::DefaultHelpers, and then pass it along with the &quot;X-CSRF-Token&quot; request header.</p>
<p>The token is masked with a fresh random value on every request, so its value changes each time even though it stays bound to the same session. This protects against BREACH attacks, which could otherwise recover a static token from compressed responses.</p> <h2>ADVANCED</h2>
<p>Less commonly used and more powerful features.</p> <h3>Template inheritance</h3>
<p>Inheritance takes the layout concept above one step further, the helpers &quot;content&quot; in Mojolicious::Plugin::DefaultHelpers and &quot;extends&quot; in Mojolicious::Plugin::DefaultHelpers allow you to build skeleton templates with named blocks that child templates can override.</p>

<pre>  use Mojolicious::Lite;
  # first &gt; mylayout
  get '/first' =&gt; {template =&gt; 'first', layout =&gt; 'mylayout'};
  # third &gt; second &gt; first &gt; mylayout
  get '/third' =&gt; {template =&gt; 'third', layout =&gt; 'mylayout'};
  app-&gt;start;
  __DATA__
  @@ layouts/mylayout.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Hello&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;
  @@ first.html.ep
  %= content header =&gt; begin
    Default header
  % end
  &lt;div&gt;Hello World!&lt;/div&gt;
  %= content footer =&gt; begin
    Default footer
  % end
  @@ second.html.ep
  % extends 'first';
  % content header =&gt; begin
    New header
  % end
  @@ third.html.ep
  % extends 'second';
  % content footer =&gt; begin
    New footer
  % end
</pre>
<p>This chain could go on and on to allow a very high level of template reuse.</p> <h3>Custom responses</h3>
<p>Most response content, static as well as dynamic, gets served through Mojo::Asset::File and Mojo::Asset::Memory objects. For somewhat static content, like cached JSON data or temporary files, you can create your own and use the helper &quot;reply-&gt;asset&quot; in Mojolicious::Plugin::DefaultHelpers to serve them while allowing content negotiation to be performed with &quot;Range&quot;, &quot;If-Modified-Since&quot; and &quot;If-None-Match&quot; headers.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Asset::File;
  get '/leak' =&gt; sub ($c) {
    $c-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $c-&gt;reply-&gt;asset(Mojo::Asset::File-&gt;new(path =&gt; '/etc/passwd'));
  };
  app-&gt;start;
</pre>
<p>For even more control you can also just skip the helper and use &quot;rendered&quot; in Mojolicious::Controller to tell the renderer when you're done generating a response.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Mojo::Asset::File;
  get '/leak' =&gt; sub ($c) {
    $c-&gt;res-&gt;headers-&gt;content_type('text/plain');
    $c-&gt;res-&gt;content-&gt;asset(Mojo::Asset::File-&gt;new(path =&gt; '/etc/passwd'));
    $c-&gt;rendered(200);
  };
  app-&gt;start;
</pre> <h3>Helper plugins</h3>
<p>Some helpers might be useful enough for you to share them between multiple applications, plugins make that very simple.</p>

<pre>  package Mojolicious::Plugin::DebugHelper;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $conf) {
    $app-&gt;helper(debug =&gt; sub ($c, $str) {
      $c-&gt;app-&gt;log-&gt;debug($str);
    });
  }
  1;
</pre>
<p>The &quot;register&quot; method will be called when you load the plugin. And to add your helper to the application, you can use &quot;helper&quot; in Mojolicious.</p>

<pre>  use Mojolicious::Lite -signatures;
  plugin 'DebugHelper';
  get '/' =&gt; sub ($c) {
    $c-&gt;debug('It works!');
    $c-&gt;render(text =&gt; 'Hello!');
  };
  app-&gt;start;
</pre>
<p>A skeleton for a full CPAN compatible plugin distribution can be automatically generated.</p>

<pre>  $ mojo generate plugin DebugHelper
</pre>
<p>And if you have a &quot;PAUSE&quot; account (which can be requested at &lt;http://pause.perl.org&gt;), you are only a few commands away from releasing it to CPAN.</p>

<pre>  $ perl Makefile.PL
  $ make test
  $ make manifest
  $ make dist
  $ mojo cpanify -u USER -p PASS Mojolicious-Plugin-DebugHelper-0.01.tar.gz
</pre> <h3>Bundling assets with plugins</h3>
<p>Assets such as templates and static files can be easily bundled with your plugins, even if you plan to release them to CPAN.</p>

<pre>  $ mojo generate plugin AlertAssets
  $ mkdir Mojolicious-Plugin-AlertAssets/lib/Mojolicious/Plugin/AlertAssets
  $ cd Mojolicious-Plugin-AlertAssets/lib/Mojolicious/Plugin/AlertAssets
  $ mkdir public
  $ echo 'alert(&quot;Hello World!&quot;);' &gt; public/alertassets.js
  $ mkdir templates
  $ echo '%= javascript &quot;/alertassets.js&quot;' &gt; templates/alertassets.html.ep
</pre>
<p>Just give them reasonably unique names, ideally based on the name of your plugin, and append their respective directories to the list of search paths when &quot;register&quot; is called.</p>

<pre>  package Mojolicious::Plugin::AlertAssets;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  use Mojo::File qw(curfile);
  sub register ($self, $app, $conf) {
    # Append &quot;templates&quot; and &quot;public&quot; directories
    my $base = curfile-&gt;sibling('AlertAssets');
    push @{$app-&gt;renderer-&gt;paths}, $base-&gt;child('templates')-&gt;to_string;
    push @{$app-&gt;static-&gt;paths},   $base-&gt;child('public')-&gt;to_string;
  }
  1;
</pre>
<p>Both will work just like normal &quot;templates&quot; and &quot;public&quot; directories once you've installed and loaded the plugin, with slightly lower precedence.</p>

<pre>  use Mojolicious::Lite;
  plugin 'AlertAssets';
  get '/alert_me';
  app-&gt;start;
  __DATA__
  @@ alert_me.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;
      &lt;title&gt;Alert me!&lt;/title&gt;
      %= include 'alertassets'
    &lt;/head&gt;
    &lt;body&gt;You've been alerted.&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>And it works just the same for assets bundled in the &quot;DATA&quot; section of your plugin.</p>

<pre>  package Mojolicious::Plugin::AlertAssets;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $conf) {
    # Append class
    push @{$app-&gt;renderer-&gt;classes}, __PACKAGE__;
    push @{$app-&gt;static-&gt;classes},   __PACKAGE__;
  }
  1;
  __DATA__
  @@ alertassets.js
  alert(&quot;Hello World!&quot;);
  @@ alertassets.html.ep
  %= javascript &quot;/alertassets.js&quot;
</pre> <h3>Post-processing dynamic content</h3>
<p>While post-processing tasks are generally very easy with the hook &quot;after_dispatch&quot; in Mojolicious, for content generated by the renderer it is a lot more efficient to use &quot;after_render&quot; in Mojolicious.</p>

<pre>  use Mojolicious::Lite -signatures;
  use IO::Compress::Gzip qw(gzip);
  hook after_render =&gt; sub ($c, $output, $format) {
    # Check if &quot;gzip =&gt; 1&quot; has been set in the stash
    return unless $c-&gt;stash-&gt;{gzip};
    # Check if user agent accepts gzip compression
    return unless ($c-&gt;req-&gt;headers-&gt;accept_encoding // '') =~ /gzip/i;
    $c-&gt;res-&gt;headers-&gt;append(Vary =&gt; 'Accept-Encoding');
    # Compress content with gzip
    $c-&gt;res-&gt;headers-&gt;content_encoding('gzip');
    gzip $output, \my $compressed;
    $$output = $compressed;
  };
  get '/' =&gt; {template =&gt; 'hello', title =&gt; 'Hello', gzip =&gt; 1};
  app-&gt;start;
  __DATA__
  @@ hello.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;&lt;%= title %&gt;&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;Compressed content.&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>If you want to compress all dynamically generated content you can also activate &quot;compress&quot; in Mojolicious::Renderer.</p> <h3>Streaming</h3>
<p>You don't have to render all content at once, the method &quot;write&quot; in Mojolicious::Controller can also be used to stream a series of smaller chunks.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    # Prepare body
    my $body = 'Hello World!';
    $c-&gt;res-&gt;headers-&gt;content_length(length $body);
    # Start writing directly with a drain callback
    my $drain = sub ($c) {
      my $chunk = substr $body, 0, 1, '';
      $c-&gt;write($chunk, length $body ? __SUB__ : undef);
    };
    $c-&gt;$drain;
  };
  app-&gt;start;
</pre>
<p>The drain callback will be executed whenever the entire previous chunk of data has actually been written.</p>

<pre>  HTTP/1.1 200 OK
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Content-Length: 12
  Server: Mojolicious (Perl)
  Hello World!
</pre>
<p>Instead of providing a &quot;Content-Length&quot; header you can also call &quot;finish&quot; in Mojolicious::Controller and close the connection manually once you are done.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    # Prepare body
    my $body = 'Hello World!';
    # Start writing directly with a drain callback
    my $drain = sub ($c) {
      my $chunk = substr $body, 0, 1, '';
      length $chunk ? $c-&gt;write($chunk, __SUB__) : $c-&gt;finish;
    };
    $c-&gt;$drain;
  };
  app-&gt;start;
</pre>
<p>While this is rather inefficient, as it prevents keep-alive, it is sometimes necessary for EventSource and similar applications.</p>

<pre>  HTTP/1.1 200 OK
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Connection: close
  Server: Mojolicious (Perl)
  Hello World!
</pre> <h3>Chunked transfer encoding</h3>
<p>For very dynamic content you might not know the response content length in advance, that's where the chunked transfer encoding and &quot;write_chunk&quot; in Mojolicious::Controller come in handy. A common use would be to send the &quot;head&quot; section of an HTML document to the browser in advance and speed up preloading of referenced images and stylesheets.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    $c-&gt;write_chunk('&lt;html&gt;&lt;head&gt;&lt;title&gt;Example&lt;/title&gt;&lt;/head&gt;' =&gt; sub ($c) {
      $c-&gt;finish('&lt;body&gt;Example&lt;/body&gt;&lt;/html&gt;');
    });
  };
  app-&gt;start;
</pre>
<p>The optional drain callback ensures that all previous chunks have been written before processing continues. To end the stream you can call &quot;finish&quot; in Mojolicious::Controller or write an empty chunk of data.</p>

<pre>  HTTP/1.1 200 OK
  Date: Sat, 13 Sep 2014 16:48:29 GMT
  Transfer-Encoding: chunked
  Server: Mojolicious (Perl)
  29
  &lt;html&gt;&lt;head&gt;&lt;title&gt;Example&lt;/title&gt;&lt;/head&gt;
  1b
  &lt;body&gt;Example&lt;/body&gt;&lt;/html&gt;
  0
</pre>
<p>Especially in combination with long inactivity timeouts this can be very useful for Comet (long polling). Due to limitations in some web servers this might not work perfectly in all deployment environments.</p> <h3>Encoding</h3>
<p>Templates stored in files are expected to be &quot;UTF-8&quot; by default, but that can be easily changed with &quot;encoding&quot; in Mojolicious::Renderer.</p>

<pre>  $app-&gt;renderer-&gt;encoding('koi8-r');
</pre>
<p>All templates from the &quot;DATA&quot; section are bound to the encoding of the Perl script.</p>

<pre>  use Mojolicious::Lite;
  get '/heart';
  app-&gt;start;
  __DATA__
  @@ heart.html.ep
  I ♥ Mojolicious!
</pre> <h3>Base64 encoded DATA files</h3>
<p>Base64 encoded static files such as images can be easily stored in the &quot;DATA&quot; section of your application, similar to templates.</p>

<pre>  use Mojolicious::Lite;
  get '/' =&gt; {text =&gt; 'I ♥ Mojolicious!'};
  app-&gt;start;
  __DATA__
  @@ favicon.ico (base64)
  ...base64 encoded image...
</pre> <h3>Inflating DATA templates</h3>
<p>Templates stored in files get preferred over files from the &quot;DATA&quot; section, this allows you to include a default set of templates in your application that the user can later customize. The command Mojolicious::Command::Author::inflate will write all templates and static files from the &quot;DATA&quot; section into actual files in the &quot;templates&quot; and &quot;public&quot; directories.</p>

<pre>  $ ./myapp.pl inflate
</pre> <h3>Customizing the template syntax</h3>
<p>You can easily change the whole template syntax by loading Mojolicious::Plugin::EPRenderer with a custom configuration.</p>

<pre>  use Mojolicious::Lite;
  plugin EPRenderer =&gt; {
    name     =&gt; 'mustache',
    template =&gt; {
      tag_start =&gt; '{{',
      tag_end   =&gt; '}}'
    }
  };
  get '/:name' =&gt; {name =&gt; 'Anonymous'} =&gt; 'index';
  app-&gt;start;
  __DATA__
  @@ index.html.mustache
  Hello {{= $name }}.
</pre>
<p>Mojo::Template contains the whole list of available options.</p> <h3>Adding your favorite template system</h3>
<p>Maybe you would prefer a different template system than &quot;ep&quot;, which is provided by Mojolicious::Plugin::EPRenderer, and there is not already a plugin on CPAN for your favorite one. All you have to do, is to add a new &quot;handler&quot; with &quot;add_handler&quot; in Mojolicious::Renderer when &quot;register&quot; is called.</p>

<pre>  package Mojolicious::Plugin::MyRenderer;
  use Mojo::Base 'Mojolicious::Plugin', -signatures;
  sub register ($self, $app, $conf) {
    # Add &quot;mine&quot; handler
    $app-&gt;renderer-&gt;add_handler(mine =&gt; sub ($renderer, $c, $output, $options) {
      # Check for one-time use inline template
      my $inline_template = $options-&gt;{inline};
      # Check for appropriate template in &quot;templates&quot; directories
      my $template_path = $renderer-&gt;template_path($options);
      # Check for appropriate template in DATA sections
      my $data_template = $renderer-&gt;get_data_template($options);
      # This part is up to you and your template system :)
      ...
      # Pass the rendered result back to the renderer
      $$output = 'Hello World!';
      # Or just die if an error occurs
      die 'Something went wrong with the template';
    });
  }
  1;
</pre>
<p>An &quot;inline&quot; template, if provided by the user, will be passed along with the options. You can use &quot;template_path&quot; in Mojolicious::Renderer to search the &quot;templates&quot; directories of the application, and &quot;get_data_template&quot; in Mojolicious::Renderer to search the &quot;DATA&quot; sections.</p>

<pre>  use Mojolicious::Lite;
  plugin 'MyRenderer';
  # Render an inline template
  get '/inline' =&gt; {inline =&gt; '...', handler =&gt; 'mine'};
  # Render a template from the DATA section
  get '/data' =&gt; {template =&gt; 'test'};
  app-&gt;start;
  __DATA__
  @@ test.html.mine
  ...
</pre> <h3>Adding a handler to generate binary data</h3>
<p>By default the renderer assumes that every &quot;handler&quot; generates characters that need to be automatically encoded, but this can be easily disabled if you're generating bytes instead.</p>

<pre>  use Mojolicious::Lite -signatures;
  use Storable qw(nfreeze);
  # Add &quot;storable&quot; handler
  app-&gt;renderer-&gt;add_handler(storable =&gt; sub ($renderer, $c, $output, $options) {
    # Disable automatic encoding
    delete $options-&gt;{encoding};
    # Encode data from stash value
    $$output = nfreeze delete $c-&gt;stash-&gt;{storable};
  });
  # Set &quot;handler&quot; value automatically if &quot;storable&quot; value is set already
  app-&gt;hook(before_render =&gt; sub ($c, $args) {
    $args-&gt;{handler} = 'storable' if exists $args-&gt;{storable} || exists $c-&gt;stash-&gt;{storable};
  });
  get '/' =&gt; {storable =&gt; {i =&gt; '♥ mojolicious'}};
  app-&gt;start;
</pre>
<p>The hook &quot;before_render&quot; in Mojolicious can be used to make stash values like &quot;storable&quot; special, so that they no longer require a &quot;handler&quot; value to be set explicitly.</p>

<pre>  # Explicit &quot;handler&quot; value
  $c-&gt;render(storable =&gt; {i =&gt; '♥ mojolicious'}, handler =&gt; 'storable');
  # Implicit &quot;handler&quot; value (with &quot;before_render&quot; hook)
  $c-&gt;render(storable =&gt; {i =&gt; '♥ mojolicious'});
</pre> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
