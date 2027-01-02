---
title: "Text::MicroMason::Debug(3)"
name: "text-micromason-debug"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-debug/"
description: "Text::MicroMason::Debug – Provide developer info via warn"
---

<p>Text::MicroMason::Debug – Provide developer info via warn</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>  use Text::MicroMason;
  my $mason = Text::MicroMason-&gt;new( -Debug );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>  print $mason-&gt;compile( text=&gt;$template )-&gt;( @%args );
  print $mason-&gt;execute( text=&gt;$template, @args );</code></pre><p>You'll see lots of warning output on STDERR:</p><pre><code>  MicroMason Debug create: Text::MicroMason::Base::AUTO::Debug...
  MicroMason Debug source: q(Hello &lt;% $noun %&gt;!)
  MicroMason Debug lex: text, q(Hello ), expr, q( $noun ), text, q(!)
  MicroMason Debug eval: sub { my @OUT; my $_out = sub { push ...</code></pre><h2>DESCRIPTION</h2>
<p>This package provides numerous messages via warn for developer use when debugging templates built with Text::MicroMason.</p> <h3>Supported Attributes</h3>
<dl> 
<dt>debug</dt> 
<dd>Activates debugging messages for many methods. Defaults to logging everything. <p>Can be set to 0 or 1 to log nothing or everything.</p> <p>Alternately, set this to a hash reference containing values for the steps you are interested in to only log this items:</p>  <pre>  debug =&gt; { source =&gt; 1, eval =&gt; 1 }
    </pre> <p>You can also selectively suppress some warnings:</p>  <pre>  debug =&gt; { default =&gt; 1, source =&gt; 0, eval =&gt; 0 }
    </pre> </dd>
</dl> <h3>Private Methods</h3>
<dl> 
<dt>debug_msg</dt> 
<dd>Called to provide a debugging message for developer reference. No output is produced unless the object's 'debug' flag is true.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>
