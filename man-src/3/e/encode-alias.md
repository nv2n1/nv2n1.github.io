---
title: "Encode::Alias(3)"
name: "encode-alias"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-alias/"
description: "Encode::Alias – alias definitions to encodings"
---

<p>Encode::Alias – alias definitions to encodings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Encode;
  use Encode::Alias;
  define_alias( "newName" =&gt; ENCODING);
  define_alias( qr/.../ =&gt; ENCODING);
  define_alias( sub { return ENCODING if ...; } );</code></pre><h2>DESCRIPTION</h2>
<p>Allows newName to be used as an alias for ENCODING. ENCODING may be either the name of an encoding or an encoding object (as described in Encode).</p>
<p>Currently the first argument to <b>define_alias()</b> can be specified in the following ways:</p>
<dl> 
<dt>As a simple string.</dt> 
 
<dt>As a qr// compiled regular expression, e.g.:</dt> 
<dd> <pre>  define_alias( qr/^iso8859-(\d+)$/i =&gt; '&quot;iso-8859-$1&quot;' );
    </pre> <p>In this case, if <i>ENCODING</i> is not a reference, it is &quot;eval&quot;-ed in order to allow $1 etc. to be substituted. The example is one way to alias names as used in X11 fonts to the MIME names for the iso-8859-* family. Note the double quotes inside the single quotes.</p> <p>(or, you don't have to do this yourself because this example is predefined)</p> <p>If you are using a regex here, you have to use the quotes as shown or it won't work. Also note that regex handling is tricky even for the experienced. Use this feature with caution.</p> </dd> 
<dt>As a code reference, e.g.:</dt> 
<dd> <pre>  define_alias( sub {shift =~ /^iso8859-(\d+)$/i ? &quot;iso-8859-$1&quot; : undef } );
    </pre> <p>The same effect as the example above in a different way. The coderef takes the alias name as an argument and returns a canonical name on success or undef if not. Note the second argument is ignored if provided. Use this with even more caution than the regex version.</p> </dd>
</dl>
<p><i>Changes in code reference aliasing</i></p>
<p>As of Encode 1.87, the older form</p>

<pre>  define_alias( sub { return  /^iso8859-(\d+)$/i ? &quot;iso-8859-$1&quot; : undef } );
</pre>
<p>no longer works.</p>
<p>Encode up to 1.86 internally used &quot;local $_&quot; to implement this older form. But consider the code below;</p>

<pre>  use Encode;
  $_ = &quot;eeeee&quot; ;
  while (/(e)/g) {
    my $utf = decode('aliased-encoding-name', $1);
    print &quot;position:&quot;,pos,&quot;\n&quot;;
  }
</pre>
<p>Prior to Encode 1.86 this fails because of &quot;local $_&quot;.</p> <h3>Alias overloading</h3>
<p>You can override predefined aliases by simply applying <b>define_alias()</b>. The new alias is always evaluated first, and when necessary, <b>define_alias()</b> flushes the internal cache to make the new definition available.</p>

<pre>  # redirect SHIFT_JIS to MS/IBM Code Page 932, which is a
  # superset of SHIFT_JIS
  define_alias( qr/shift.*jis$/i  =&gt; '&quot;cp932&quot;' );
  define_alias( qr/sjis$/i        =&gt; '&quot;cp932&quot;' );
</pre>
<p>If you want to zap all predefined aliases, you can use</p>

<pre>  Encode::Alias-&gt;undef_aliases;
</pre>
<p>to do so. And</p>

<pre>  Encode::Alias-&gt;init_aliases;
</pre>
<p>gets the factory settings back.</p>
<p>Note that <b>define_alias()</b> will not be able to override the canonical name of encodings. Encodings are first looked up by canonical name before potential aliases are tried.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Supported</p>
