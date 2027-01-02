---
title: "Text::Hogan::Compiler(3)"
name: "text-hogan-compiler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-hogan-compiler/"
description: "Text::Hogan::Compiler – parse templates and output Perl code"
---

<p>Text::Hogan::Compiler – parse templates and output Perl code</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Hogan::Compiler;
    my $compiler = Text::Hogan::Compiler-&gt;new;
    my $text = "Hello, {{name}}!";
    my $tokens   = $compiler-&gt;scan($text);
    my $tree     = $compiler-&gt;parse($tokens, $text);
    my $template = $compiler-&gt;generate($tree, $text);
    say $template-&gt;render({ name =&gt; "Alex" });</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Takes nothing, returns a Compiler object.</p>

<pre>    my $compiler = Text::Hogan::Compiler-&gt;new;
</pre> <h3>scan</h3>
<p>Takes template text and returns an arrayref which is a list of tokens.</p>

<pre>    my $tokens = $compiler-&gt;scan(&quot;Hello, {{name}}!&quot;);
</pre>
<p>Optionally takes a hashref with options. 'delimiters' is a string which represents different delimiters, split by white-space. You should never need to pass this directly, it it used to implement the in-template delimiter-switching functionality.</p>

<pre>    # equivalent to the above call with mustaches
    my $tokens = Text::Hogan::Compiler-&gt;new-&gt;scan(&quot;Hello, &lt;% name %&gt;!&quot;, { delimiters =&gt; &quot;&lt;% %&gt;&quot; });
</pre>
<p>'allow_whitespace_before_hashmark' is a boolean. If true,tags are allowed to have space(s) between the delimiters and the opening sigil ('#', '/', '^', '&lt;', etc.).</p>

<pre>    my $tokens = Text::Hogan::Compiler-&gt;new-&gt;scan(&quot;Hello{{ # foo }}, again{{ / foo }}.&quot;, { allow_whitespace_before_hashmark =&gt; 1 });
</pre> <h3>parse</h3>
<p>Takes the tokens returned by scan, along with the original text, and returns a tree structure ready to be turned into Perl code.</p>

<pre>    my $tree = $compiler-&gt;parse($tokens, $text);
</pre>
<p>Optionally takes a hashref that can have a key called &quot;section_tags&quot; which should be an arrayref. I don't know what it does. Probably something internal related to recursive calls that you don't need to worry about.</p>
<p>Note that a lot of error checking on your input gets done in this method, and it is pretty much the only place exceptions might be thrown. Exceptions which may be thrown include: &quot;Closing tag without opener&quot;, &quot;Missing closing tag&quot;, &quot;Nesting error&quot; and &quot;Illegal content in &lt; super tag&quot;.</p> <h3>generate</h3>
<p>Takes the parsed tree and the original text and returns a Text::Hogan::Template object that you can call render on.</p>

<pre>    my $template = $compiler-&gt;generate($tree, $text);
</pre>
<p>Optionally takes a hashref that can have</p>
<p>- a key &quot;as_string&quot;. If that is passed then instead of getting a template object back you get some stringified Perl code that you can cache somewhere on disk as part of your build process.</p>

<pre>    my $perl_code_as_string = $compiler-&gt;generate($tree, $text, { 'as_string' =&gt; 1 });
</pre>
<p>- a key &quot;numeric_string_as_string&quot;. If that is passed output that looks like a number is NOT converted into a number (ie &quot;01234&quot; is NOT converted to &quot;1234&quot;)</p>

<pre>    my $perl_code_as_string = $compiler-&gt;generate($tree, $text, { 'numeric_string_as_string' =&gt; 1 });
</pre>
<p>The options hashref can have other keys which will be passed to Text::Hogan::Template::new among other places.</p> <h3>compile</h3>
<p>Takes a template string and calls scan, parse and generate on it and returns you the Text::Hogan::Template object.</p>

<pre>    my $template = $compiler-&gt;compile(&quot;Hello, {{name}}!&quot;);
</pre>
<p>Also caches templates by a sensible cache key, which can be useful if you're not stringifying and storing on disk or in memory anyway.</p>
<p>Optionally takes a hashref that will be passed on to scan, parse, and generate.</p>

<pre>    my $perl_code_as_string = $compiler-&gt;compile(
        $text,
        {
            delimiters =&gt; &quot;&lt;% %&gt;&quot;,
            as_string =&gt; 1,
            allow_whitespace_before_hashmark =&gt; 1,
        },
    );
</pre> <h2>ENCODING</h2>
<p>As long as you are consistent with your use of encoding in your template variables and your context variables, everything should just work. You can use byte strings or character strings and you'll get what you expect.</p>
<p>The only danger would be if you use byte strings of a multi-byte encoding and you happen to get a clash with your delimiters, eg. if your 4 byte kanji character happens to contain the ASCII '&lt;' and '%' characters next to each other. I have no idea what the likelihood of that is, but hopefully if you're working with non-ASCII character sets you're also using Perl's unicode character strings features.</p>
<p>Compiling long character string inputs with Text::Hogan used to be extremely slow but an optimisation added in version 2.00 has made the overhead much more manageable.</p> <h2>AUTHORS</h2>
<p>Started out statement-for-statement copied from hogan.js by Twitter!</p>
<p>Initial translation by Alex Balhatchet (alex@balhatchet.net)</p>
<p>Further improvements from:</p>
<p>Ed Freyfogle Mohammad S Anwar Ricky Morse Jerrad Pierce Tom Hukins Tony Finch Yanick Champoux</p>
