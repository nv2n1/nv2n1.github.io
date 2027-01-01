---
title: "Mojolicious::Renderer(3)"
name: "mojolicious-renderer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-renderer/"
description: "Mojolicious::Renderer – Generate dynamic content"
---

<p>Mojolicious::Renderer – Generate dynamic content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Renderer;
  my $renderer = Mojolicious::Renderer-&gt;new;
  push @{$renderer-&gt;classes}, 'MyApp::Controller::Foo';
  push @{$renderer-&gt;paths}, '/home/sri/templates';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Renderer is the standard Mojolicious renderer.</p>
<p>See Mojolicious::Guides::Rendering for more.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Renderer implements the following attributes.</p> <h3>cache</h3>
<pre>  my $cache = $renderer-&gt;cache;
  $renderer = $renderer-&gt;cache(Mojo::Cache-&gt;new);
</pre>
<p>Renderer cache, defaults to a Mojo::Cache object.</p> <h3>classes</h3>
<pre>  my $classes = $renderer-&gt;classes;
  $renderer   = $renderer-&gt;classes(['main']);
</pre>
<p>Classes to use for finding templates in &quot;DATA&quot; sections with Mojo::Loader, first one has the highest precedence, defaults to &quot;main&quot;. Only files with exactly two extensions will be used, like &quot;index.html.ep&quot;. Note that for templates to be detected, these classes need to have already been loaded and added before &quot;warmup&quot; is called, which usually happens automatically during application startup.</p>

<pre>  # Add another class with templates in DATA section
  push @{$renderer-&gt;classes}, 'Mojolicious::Plugin::Fun';
  # Add another class with templates in DATA section and higher precedence
  unshift @{$renderer-&gt;classes}, 'Mojolicious::Plugin::MoreFun';
</pre> <h3>compress</h3>
<pre>  my $bool  = $renderer-&gt;compress;
  $renderer = $renderer-&gt;compress($bool);
</pre>
<p>Try to negotiate compression for dynamically generated response content and &quot;gzip&quot; compress it automatically, defaults to true.</p> <h3>default_format</h3>
<pre>  my $default = $renderer-&gt;default_format;
  $renderer   = $renderer-&gt;default_format('html');
</pre>
<p>The default format to render if &quot;format&quot; is not set in the stash, defaults to &quot;html&quot;. Note that changing the default away from &quot;html&quot; is not recommended, as it has the potential to break, for example, plugins with bundled templates.</p> <h3>default_handler</h3>
<pre>  my $default = $renderer-&gt;default_handler;
  $renderer   = $renderer-&gt;default_handler('ep');
</pre>
<p>The default template handler to use for rendering in cases where auto-detection doesn't work, like for &quot;inline&quot; templates.</p> <h3>encoding</h3>
<pre>  my $encoding = $renderer-&gt;encoding;
  $renderer    = $renderer-&gt;encoding('koi8-r');
</pre>
<p>Will encode generated content if set, defaults to &quot;UTF-8&quot;. Note that many renderers such as Mojolicious::Plugin::EPRenderer also use this value to determine if template files should be decoded before processing.</p> <h3>handlers</h3>
<pre>  my $handlers = $renderer-&gt;handlers;
  $renderer    = $renderer-&gt;handlers({epl =&gt; sub {...}});
</pre>
<p>Registered handlers.</p> <h3>helpers</h3>
<pre>  my $helpers = $renderer-&gt;helpers;
  $renderer   = $renderer-&gt;helpers({url_for =&gt; sub {...}});
</pre>
<p>Registered helpers.</p> <h3>min_compress_size</h3>
<pre>  my $size  = $renderer-&gt;min_compress_size;
  $renderer = $renderer-&gt;min_compress_size(1024);
</pre>
<p>Minimum output size in bytes required for compression to be used if enabled, defaults to 860.</p> <h3>paths</h3>
<pre>  my $paths = $renderer-&gt;paths;
  $renderer = $renderer-&gt;paths(['/home/sri/templates']);
</pre>
<p>Directories to look for templates in, first one has the highest precedence.</p>

<pre>  # Add another &quot;templates&quot; directory
  push @{$renderer-&gt;paths}, '/home/sri/templates';
  # Add another &quot;templates&quot; directory with higher precedence
  unshift @{$renderer-&gt;paths}, '/home/sri/themes/blue/templates';
</pre> <h2>METHODS</h2>
<p>Mojolicious::Renderer inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>accepts</h3>
<pre>  my $all  = $renderer-&gt;accepts(Mojolicious::Controller-&gt;new);
  my $best = $renderer-&gt;accepts(Mojolicious::Controller-&gt;new, 'html', 'json');
</pre>
<p>Select best possible representation for Mojolicious::Controller object from &quot;format&quot; &quot;GET&quot;/&quot;POST&quot; parameter, &quot;format&quot; stash value, or &quot;Accept&quot; request header, defaults to returning the first extension if no preference could be detected.</p> <h3>add_handler</h3>
<pre>  $renderer = $renderer-&gt;add_handler(epl =&gt; sub {...});
</pre>
<p>Register a handler.</p>

<pre>  $renderer-&gt;add_handler(foo =&gt; sub ($renderer, $c, $output, $options) {
    ...
    $$output = 'Hello World!';
  });
</pre> <h3>add_helper</h3>
<pre>  $renderer = $renderer-&gt;add_helper(url_for =&gt; sub {...});
</pre>
<p>Register a helper.</p>

<pre>  $renderer-&gt;add_helper(foo =&gt; sub ($c, @args) {
    ...
  });
</pre> <h3>get_data_template</h3>
<pre>  my $template = $renderer-&gt;get_data_template({
    template       =&gt; 'foo/bar',
    format         =&gt; 'html',
    handler        =&gt; 'epl'
  });
</pre>
<p>Return a &quot;DATA&quot; section template from &quot;classes&quot; for an options hash reference with &quot;template&quot;, &quot;format&quot;, &quot;variant&quot; and &quot;handler&quot; values, or &quot;undef&quot; if no template could be found, usually used by handlers.</p> <h3>get_helper</h3>
<pre>  my $helper = $renderer-&gt;get_helper('url_for');
</pre>
<p>Get a helper by full name, generate a helper dynamically for a prefix, or return &quot;undef&quot; if no helper or prefix could be found. Generated helpers return a proxy object containing the current controller object and on which nested helpers can be called.</p> <h3>render</h3>
<pre>  my ($output, $format) = $renderer-&gt;render(Mojolicious::Controller-&gt;new);
</pre>
<p>Render output through one of the renderers. See &quot;render&quot; in Mojolicious::Controller for a more user-friendly interface.</p> <h3>respond</h3>
<pre>  my $bool = $renderer-&gt;respond(Mojolicious::Controller-&gt;new, $output, $format);
  my $bool = $renderer-&gt;respond(
    Mojolicious::Controller-&gt;new, $output, $format, $status);
</pre>
<p>Finalize dynamically generated response content and &quot;compress&quot; it if possible.</p> <h3>template_for</h3>
<pre>  my $name = $renderer-&gt;template_for(Mojolicious::Controller-&gt;new);
</pre>
<p>Return default template name for Mojolicious::Controller object, or &quot;undef&quot; if no name could be generated.</p> <h3>template_handler</h3>
<pre>  my $handler = $renderer-&gt;template_handler({
    template =&gt; 'foo/bar',
    format   =&gt; 'html'
  });
</pre>
<p>Return handler for an options hash reference with &quot;template&quot;, &quot;format&quot; and &quot;variant&quot; values, or &quot;undef&quot; if no handler could be found.</p> <h3>template_name</h3>
<pre>  my $template = $renderer-&gt;template_name({
    template =&gt; 'foo/bar',
    format   =&gt; 'html',
    handler  =&gt; 'epl'
  });
</pre>
<p>Return a template name for an options hash reference with &quot;template&quot;, &quot;format&quot;, &quot;variant&quot; and &quot;handler&quot; values, or &quot;undef&quot; if no template could be found, usually used by handlers.</p> <h3>template_path</h3>
<pre>  my $path = $renderer-&gt;template_path({
    template =&gt; 'foo/bar',
    format   =&gt; 'html',
    handler  =&gt; 'epl'
  });
</pre>
<p>Return the full template path for an options hash reference with &quot;template&quot;, &quot;format&quot;, &quot;variant&quot; and &quot;handler&quot; values, or &quot;undef&quot; if the file does not exist in &quot;paths&quot;, usually used by handlers.</p> <h3>warmup</h3>
<pre>  $renderer-&gt;warmup;
</pre>
<p>Prepare templates from &quot;classes&quot; for future use.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
