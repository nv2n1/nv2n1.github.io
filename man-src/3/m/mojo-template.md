---
title: "Mojo::Template(3)"
name: "mojo-template"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-template/"
description: "Mojo::Template – Perl-ish templates"
---

<p>Mojo::Template – Perl-ish templates</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Template;
  # Use Perl modules
  my $mt = Mojo::Template-&gt;new;
  say $mt-&gt;render(&lt;&lt;'EOF');
  % use Time::Piece;
  &lt;div&gt;
    % my $now = localtime;
    Time: &lt;%= $now-&gt;hms %&gt;
  &lt;/div&gt;
  EOF
  # Render with arguments
  say $mt-&gt;render(&lt;&lt;'EOF', [1 .. 13], 'Hello World!');
  % my ($numbers, $title) = @_;
  &lt;div&gt;
    &lt;h1&gt;&lt;%= $title %&gt;&lt;/h1&gt;
    % for my $i (@$numbers) {
      Test &lt;%= $i %&gt;
    % }
  &lt;/div&gt;
  EOF
  # Render with named variables
  say $mt-&gt;vars(1)-&gt;render(&lt;&lt;'EOF', {title =&gt; 'Hello World!'});
  &lt;div&gt;
    &lt;h1&gt;&lt;%= $title %&gt;&lt;/h1&gt;
    %= 5 + 5
  &lt;/div&gt;
  EOF</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Template is a minimalistic, fast, and very Perl-ish template engine, designed specifically for all those small tasks that come up during big projects. Like preprocessing a configuration file, generating text from heredocs and stuff like that.</p>
<p>See Mojolicious::Guides::Rendering for information on how to generate content with the Mojolicious renderer.</p> <h2>SYNTAX</h2>
<p>For all templates strict, warnings, utf8 and Perl 5.16 features are automatically enabled.</p>

<pre>  &lt;% Perl code %&gt;
  &lt;%= Perl expression, replaced with result %&gt;
  &lt;%== Perl expression, replaced with XML escaped result %&gt;
  &lt;%# Comment, useful for debugging %&gt;
  &lt;%% Replaced with &quot;&lt;%&quot;, useful for generating templates %&gt;
  % Perl code line, treated as &quot;&lt;% line =%&gt;&quot; (explained later)
  %= Perl expression line, treated as &quot;&lt;%= line %&gt;&quot;
  %== Perl expression line, treated as &quot;&lt;%== line %&gt;&quot;
  %# Comment line, useful for debugging
  %% Replaced with &quot;%&quot;, useful for generating templates
</pre>
<p>Escaping behavior can be reversed with the &quot;auto_escape&quot; attribute, this is the default in Mojolicious &quot;.ep&quot; templates, for example.</p>

<pre>  &lt;%= Perl expression, replaced with XML escaped result %&gt;
  &lt;%== Perl expression, replaced with result %&gt;
</pre>
<p>Mojo::ByteStream objects are always excluded from automatic escaping.</p>

<pre>  % use Mojo::ByteStream qw(b);
  &lt;%= b('&lt;div&gt;excluded!&lt;/div&gt;') %&gt;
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
<p>You can capture whole template blocks for reuse later with the &quot;begin&quot; and &quot;end&quot; keywords. Just be aware that both keywords are part of the surrounding tag and not actual Perl code, so there can only be whitespace after &quot;begin&quot; and before &quot;end&quot;.</p>

<pre>  &lt;% my $block = begin %&gt;
    &lt;% my $name = shift; =%&gt;
    Hello &lt;%= $name %&gt;.
  &lt;% end %&gt;
  &lt;%= $block-&gt;('Baerbel') %&gt;
  &lt;%= $block-&gt;('Wolfgang') %&gt;
</pre>
<p>Perl lines can also be indented freely.</p>

<pre>  % my $block = begin
    % my $name = shift;
    Hello &lt;%= $name %&gt;.
  % end
  %= $block-&gt;('Baerbel')
  %= $block-&gt;('Wolfgang')
</pre>
<p>Mojo::Template templates get compiled to a Perl subroutine, that means you can access arguments simply via @_.</p>

<pre>  % my ($foo, $bar) = @_;
  % my $x = shift;
  test 123 &lt;%= $foo %&gt;
</pre>
<p>The compilation of templates to Perl code can make debugging a bit tricky, but Mojo::Template will return Mojo::Exception objects that stringify to error messages with context.</p>

<pre>  Bareword &quot;xx&quot; not allowed while &quot;strict subs&quot; in use at template line 4.
  Context:
    2: &lt;/head&gt;
    3: &lt;body&gt;
    4: % my $i = 2; xx
    5: %= $i * 2
    6: &lt;/body&gt;
  Traceback (most recent call first):
    File &quot;template&quot;, line 4, in &quot;Mojo::Template::Sandbox&quot;
    File &quot;path/to/Mojo/Template.pm&quot;, line 123, in &quot;Mojo::Template&quot;
    File &quot;path/to/myapp.pl&quot;, line 123, in &quot;main&quot;
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Template implements the following attributes.</p> <h3>auto_escape</h3>
<pre>  my $bool = $mt-&gt;auto_escape;
  $mt      = $mt-&gt;auto_escape($bool);
</pre>
<p>Activate automatic escaping.</p>

<pre>  # &quot;&amp;lt;html&amp;gt;&quot;
  Mojo::Template-&gt;new(auto_escape =&gt; 1)-&gt;render(&quot;&lt;%= '&lt;html&gt;' %&gt;&quot;);
</pre> <h3>append</h3>
<pre>  my $code = $mt-&gt;append;
  $mt      = $mt-&gt;append('warn &quot;Processed template&quot;');
</pre>
<p>Append Perl code to compiled template. Note that this code should not contain newline characters, or line numbers in error messages might end up being wrong.</p> <h3>capture_end</h3>
<pre>  my $end = $mt-&gt;capture_end;
  $mt     = $mt-&gt;capture_end('end');
</pre>
<p>Keyword indicating the end of a capture block, defaults to &quot;end&quot;.</p>

<pre>  &lt;% my $block = begin %&gt;
    Some data!
  &lt;% end %&gt;
</pre> <h3>capture_start</h3>
<pre>  my $start = $mt-&gt;capture_start;
  $mt       = $mt-&gt;capture_start('begin');
</pre>
<p>Keyword indicating the start of a capture block, defaults to &quot;begin&quot;.</p>

<pre>  &lt;% my $block = begin %&gt;
    Some data!
  &lt;% end %&gt;
</pre> <h3>code</h3>
<pre>  my $code = $mt-&gt;code;
  $mt      = $mt-&gt;code($code);
</pre>
<p>Perl code for template if available.</p> <h3>comment_mark</h3>
<pre>  my $mark = $mt-&gt;comment_mark;
  $mt      = $mt-&gt;comment_mark('#');
</pre>
<p>Character indicating the start of a comment, defaults to &quot;#&quot;.</p>

<pre>  &lt;%# This is a comment %&gt;
</pre> <h3>compiled</h3>
<pre>  my $compiled = $mt-&gt;compiled;
  $mt          = $mt-&gt;compiled($compiled);
</pre>
<p>Compiled template code if available.</p> <h3>encoding</h3>
<pre>  my $encoding = $mt-&gt;encoding;
  $mt          = $mt-&gt;encoding('UTF-8');
</pre>
<p>Encoding used for template files, defaults to &quot;UTF-8&quot;.</p> <h3>escape</h3>
<pre>  my $cb = $mt-&gt;escape;
  $mt    = $mt-&gt;escape(sub {...});
</pre>
<p>A callback used to escape the results of escaped expressions, defaults to &quot;xml_escape&quot; in Mojo::Util.</p>

<pre>  $mt-&gt;escape(sub ($str) { return reverse $str });
</pre> <h3>escape_mark</h3>
<pre>  my $mark = $mt-&gt;escape_mark;
  $mt      = $mt-&gt;escape_mark('=');
</pre>
<p>Character indicating the start of an escaped expression, defaults to &quot;=&quot;.</p>

<pre>  &lt;%== $foo %&gt;
</pre> <h3>expression_mark</h3>
<pre>  my $mark = $mt-&gt;expression_mark;
  $mt      = $mt-&gt;expression_mark('=');
</pre>
<p>Character indicating the start of an expression, defaults to &quot;=&quot;.</p>

<pre>  &lt;%= $foo %&gt;
</pre> <h3>line_start</h3>
<pre>  my $start = $mt-&gt;line_start;
  $mt       = $mt-&gt;line_start('%');
</pre>
<p>Character indicating the start of a code line, defaults to &quot;%&quot;.</p>

<pre>  % $foo = 23;
</pre> <h3>name</h3>
<pre>  my $name = $mt-&gt;name;
  $mt      = $mt-&gt;name('foo.mt');
</pre>
<p>Name of template currently being processed, defaults to &quot;template&quot;. Note that this value should not contain quotes or newline characters, or error messages might end up being wrong.</p> <h3>namespace</h3>
<pre>  my $namespace = $mt-&gt;namespace;
  $mt           = $mt-&gt;namespace('main');
</pre>
<p>Namespace used to compile templates, defaults to &quot;Mojo::Template::Sandbox&quot;. Note that namespaces should only be shared very carefully between templates, since functions and global variables will not be cleared automatically.</p> <h3>prepend</h3>
<pre>  my $code = $mt-&gt;prepend;
  $mt      = $mt-&gt;prepend('my $self = shift;');
</pre>
<p>Prepend Perl code to compiled template. Note that this code should not contain newline characters, or line numbers in error messages might end up being wrong.</p> <h3>replace_mark</h3>
<pre>  my $mark = $mt-&gt;replace_mark;
  $mt      = $mt-&gt;replace_mark('%');
</pre>
<p>Character used for escaping the start of a tag or line, defaults to &quot;%&quot;.</p>

<pre>  &lt;%% my $foo = 23; %&gt;
</pre> <h3>tag_start</h3>
<pre>  my $start = $mt-&gt;tag_start;
  $mt       = $mt-&gt;tag_start('&lt;%');
</pre>
<p>Characters indicating the start of a tag, defaults to &quot;&lt;%&quot;.</p>

<pre>  &lt;% $foo = 23; %&gt;
</pre> <h3>tag_end</h3>
<pre>  my $end = $mt-&gt;tag_end;
  $mt     = $mt-&gt;tag_end('%&gt;');
</pre>
<p>Characters indicating the end of a tag, defaults to &quot;%&gt;&quot;.</p>

<pre>  &lt;%= $foo %&gt;
</pre> <h3>tree</h3>
<pre>  my $tree = $mt-&gt;tree;
  $mt      = $mt-&gt;tree([['text', 'foo'], ['line']]);
</pre>
<p>Template in parsed form if available. Note that this structure should only be used very carefully since it is very dynamic.</p> <h3>trim_mark</h3>
<pre>  my $mark = $mt-&gt;trim_mark;
  $mt      = $mt-&gt;trim_mark('-');
</pre>
<p>Character activating automatic whitespace trimming, defaults to &quot;=&quot;.</p>

<pre>  &lt;%= $foo =%&gt;
</pre> <h3>unparsed</h3>
<pre>  my $unparsed = $mt-&gt;unparsed;
  $mt          = $mt-&gt;unparsed('&lt;%= 1 + 1 %&gt;');
</pre>
<p>Raw unparsed template if available.</p> <h3>vars</h3>
<pre>  my $bool = $mt-&gt;vars;
  $mt      = $mt-&gt;vars($bool);
</pre>
<p>Instead of a list of values, use a hash reference with named variables to pass data to templates.</p>

<pre>  # &quot;works!&quot;
  Mojo::Template-&gt;new(vars =&gt; 1)-&gt;render('&lt;%= $test %&gt;!', {test =&gt; 'works'});
</pre> <h2>METHODS</h2>
<p>Mojo::Template inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>parse</h3>
<pre>  $mt = $mt-&gt;parse('&lt;%= 1 + 1 %&gt;');
</pre>
<p>Parse template into &quot;tree&quot;.</p> <h3>process</h3>
<pre>  my $output = $mt-&gt;process;
  my $output = $mt-&gt;process(@args);
  my $output = $mt-&gt;process({foo =&gt; 'bar'});
</pre>
<p>Process previously parsed template and return the result, or a Mojo::Exception object if rendering failed.</p>

<pre>  # Parse and process
  say Mojo::Template-&gt;new-&gt;parse('Hello &lt;%= $_[0] %&gt;')-&gt;process('Bender');
  # Reuse template (for much better performance)
  my $mt = Mojo::Template-&gt;new;
  say $mt-&gt;render('Hello &lt;%= $_[0] %&gt;!', 'Bender');
  say $mt-&gt;process('Fry');
  say $mt-&gt;process('Leela');
</pre> <h3>render</h3>
<pre>  my $output = $mt-&gt;render('&lt;%= 1 + 1 %&gt;');
  my $output = $mt-&gt;render('&lt;%= shift() + shift() %&gt;', @args);
  my $output = $mt-&gt;render('&lt;%= $foo %&gt;', {foo =&gt; 'bar'});
</pre>
<p>Render template and return the result, or a Mojo::Exception object if rendering failed.</p>

<pre>  # Longer version
  my $output = $mt-&gt;parse('&lt;%= 1 + 1 %&gt;')-&gt;process;
  # Render with arguments
  say Mojo::Template-&gt;new-&gt;render('&lt;%= $_[0] %&gt;', 'bar');
  # Render with named variables
  say Mojo::Template-&gt;new(vars =&gt; 1)-&gt;render('&lt;%= $foo %&gt;', {foo =&gt; 'bar'});
</pre> <h3>render_file</h3>
<pre>  my $output = $mt-&gt;render_file('/tmp/foo.mt');
  my $output = $mt-&gt;render_file('/tmp/foo.mt', @args);
  my $output = $mt-&gt;render_file('/tmp/bar.mt', {foo =&gt; 'bar'});
</pre>
<p>Same as &quot;render&quot;, but renders a template file.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_TEMPLATE_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_TEMPLATE_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
