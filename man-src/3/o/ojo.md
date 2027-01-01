---
title: "ojo(3)"
name: "ojo"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ojo/"
description: "ojo – Fun one-liners with Mojo"
---

<p>ojo – Fun one-liners with Mojo</p> <h2>SYNOPSIS</h2>
<pre><code>  $ perl -Mojo -E 'say g("mojolicious.org")-&gt;dom-&gt;at("title")-&gt;text'</code></pre><h2>DESCRIPTION</h2>
<p>A collection of automatically exported functions for fun Perl one-liners. Ten redirects will be followed by default, you can change this behavior with the &quot;MOJO_MAX_REDIRECTS&quot; environment variable.</p>

<pre>  $ MOJO_MAX_REDIRECTS=0 perl -Mojo -E 'say g(&quot;example.com&quot;)-&gt;code'
</pre>
<p>Proxy detection is enabled by default, but you can disable it with the &quot;MOJO_PROXY&quot; environment variable.</p>

<pre>  $ MOJO_PROXY=0 perl -Mojo -E 'say g(&quot;example.com&quot;)-&gt;body'
</pre>
<p>TLS certificate verification can be disabled with the &quot;MOJO_INSECURE&quot; environment variable.</p>

<pre>  $ MOJO_INSECURE=1 perl -Mojo -E 'say g(&quot;https://127.0.0.1:3000&quot;)-&gt;body'
</pre>
<p>Every ojo one-liner is also a Mojolicious::Lite application.</p>

<pre>  $ perl -Mojo -E 'get &quot;/&quot; =&gt; {inline =&gt; &quot;%= time&quot;}; app-&gt;start' get /
</pre>
<p>On Perl 5.20+ subroutine signatures will be enabled automatically.</p>

<pre>  $ perl -Mojo -E 'a(sub ($c) { $c-&gt;render(text =&gt; &quot;Hello!&quot;) })-&gt;start' get /
</pre>
<p>If it is not already defined, the &quot;MOJO_LOG_LEVEL&quot; environment variable will be set to &quot;fatal&quot;.</p> <h2>FUNCTIONS</h2>
<p>ojo implements the following functions, which are automatically exported.</p> <h3>a</h3>
<pre>  my $app = a('/hello' =&gt; sub { $_-&gt;render(json =&gt; {hello =&gt; 'world'}) });
</pre>
<p>Create a route with &quot;any&quot; in Mojolicious::Lite and return the current Mojolicious::Lite object. The current controller object is also available to actions as $_. See also Mojolicious::Guides::Tutorial for more argument variations.</p>

<pre>  $ perl -Mojo -E 'a(&quot;/hello&quot; =&gt; {text =&gt; &quot;Hello Mojo!&quot;})-&gt;start' daemon
</pre> <h3>b</h3>
<pre>  my $stream = b('lalala');
</pre>
<p>Turn string into a Mojo::ByteStream object.</p>

<pre>  $ perl -Mojo -E 'b(g(&quot;mojolicious.org&quot;)-&gt;body)-&gt;html_unescape-&gt;say'
</pre> <h3>c</h3>
<pre>  my $collection = c(1, 2, 3);
</pre>
<p>Turn list into a Mojo::Collection object.</p> <h3>d</h3>
<pre>  my $res = d('example.com');
  my $res = d('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = d('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = d('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;DELETE&quot; request with &quot;delete&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>f</h3>
<pre>  my $path = f('/home/sri/foo.txt');
</pre>
<p>Turn string into a Mojo::File object.</p>

<pre>  $ perl -Mojo -E 'say r j f(&quot;hello.json&quot;)-&gt;slurp'
</pre> <h3>g</h3>
<pre>  my $res = g('example.com');
  my $res = g('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = g('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = g('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;GET&quot; request with &quot;get&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p>

<pre>  $ perl -Mojo -E 'say g(&quot;mojolicious.org&quot;)-&gt;dom(&quot;h1&quot;)-&gt;map(&quot;text&quot;)-&gt;join(&quot;\n&quot;)'
</pre> <h3>h</h3>
<pre>  my $res = h('example.com');
  my $res = h('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = h('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = h('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;HEAD&quot; request with &quot;head&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>j</h3>
<pre>  my $bytes = j([1, 2, 3]);
  my $bytes = j({foo =&gt; 'bar'});
  my $value = j($bytes);
</pre>
<p>Encode Perl data structure or decode JSON with &quot;j&quot; in Mojo::JSON.</p>

<pre>  $ perl -Mojo -E 'f(&quot;hello.json&quot;)-&gt;spew(j {hello =&gt; &quot;world!&quot;})'
</pre> <h3>l</h3>
<pre>  my $url = l('https://mojolicious.org');
</pre>
<p>Turn a string into a Mojo::URL object.</p>

<pre>  $ perl -Mojo -E 'say l(&quot;/perldoc&quot;)-&gt;to_abs(l(&quot;https://mojolicious.org&quot;))'
</pre> <h3>n</h3>
<pre>  n {...};
  n {...} 100;
</pre>
<p>Benchmark block and print the results to &quot;STDERR&quot;, with an optional number of iterations, which defaults to 1.</p>

<pre>  $ perl -Mojo -E 'n { say g(&quot;mojolicious.org&quot;)-&gt;code }'
</pre> <h3>o</h3>
<pre>  my $res = o('example.com');
  my $res = o('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = o('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = o('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;OPTIONS&quot; request with &quot;options&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>p</h3>
<pre>  my $res = p('example.com');
  my $res = p('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = p('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = p('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;POST&quot; request with &quot;post&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>r</h3>
<pre>  my $perl = r({data =&gt; 'structure'});
</pre>
<p>Dump a Perl data structure with &quot;dumper&quot; in Mojo::Util.</p>

<pre>  perl -Mojo -E 'say r g(&quot;example.com&quot;)-&gt;headers-&gt;to_hash'
</pre> <h3>t</h3>
<pre>  my $res = t('example.com');
  my $res = t('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = t('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = t('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;PATCH&quot; request with &quot;patch&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>u</h3>
<pre>  my $res = u('example.com');
  my $res = u('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; 'Hi!');
  my $res = u('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; form =&gt; {a =&gt; 'b'});
  my $res = u('http://example.com' =&gt; {Accept =&gt; '*/*'} =&gt; json =&gt; {a =&gt; 'b'});
</pre>
<p>Perform &quot;PUT&quot; request with &quot;put&quot; in Mojo::UserAgent and return resulting Mojo::Message::Response object.</p> <h3>x</h3>
<pre>  my $dom = x('&lt;div&gt;Hello!&lt;/div&gt;');
</pre>
<p>Turn HTML/XML input into Mojo::DOM object.</p>

<pre>  $ perl -Mojo -E 'say x(f(&quot;test.html&quot;)-&gt;slurp)-&gt;at(&quot;title&quot;)-&gt;text'
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
