---
title: "String::Interpolate::Named(3)"
name: "string-interpolate-named"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-interpolate-named/"
description: "String::Interpolate::Named – Interpolated named arguments in string"
---

<p>String::Interpolate::Named – Interpolated named arguments in string</p> <h2>SYNOPSIS</h2>
<pre><code>    use String::Interpolate::Named;
    my $ctl = { args =&gt; { fn =&gt; "Johan", ln =&gt; "Bach" } };
    say interpolate( $ctl, "The famous %{fn} %{ln}." );
    # If you like object orientation.
    my $int = String::Interpolate::Named-&gt;new( { args =&gt; { ... } } );
    say $int-&gt;interpolate("The famous %{fn} %{ln}.");</code></pre><h2>DESCRIPTION</h2>
<p>String::Interpolate::Named provides a function to interpolate named <i>arguments</i> by <i>target texts</i> in a template string. The target texts are provided to the function via a hash, where the keys correspond to the named argument to be replaced, or a subroutine that performs the lookup.</p> <h3>Named Arguments</h3>
<p>The arguments to be replaced are marked in the template by enclosing them between &quot;%{&quot; and &quot;}&quot;. For example, the string &quot;The famous %{fn} %{ln}.&quot; contains two named arguments, &quot;fn&quot; and &quot;ln&quot;.</p>
<p>Note that the activator may be changed from &quot;%&quot; into something else, see below. Throughout this document we use the default value.</p> <h3>Basic Interpolation</h3>
<p>When interpolated, the keys &quot;fn&quot; and &quot;ln&quot; are looked up in the hash, and the corresponding values are substituted. If no value was found for a named argument, nothing is substituted and the &quot;%{...}&quot; is removed.</p>
<p>You can precede &quot;%&quot;, &quot;{&quot;, &quot;}&quot; (and &quot;|&quot;, see below) with a backslash &quot;\&quot; to hide their special meanings. For example, &quot;\}&quot; will <i>not</i> be considered closing an argument but yield a plain &quot;}&quot; in the text.</p> <h3>Conditional Interpolation</h3>
<p>It is possible to select replacement values depending on whether the named argument has a value or not:</p>

<pre>    &quot;This book has %{title|title %{title}}&quot;
    &quot;This book has %{title|title %{title}|no title}&quot;
</pre>
<p>These are considered &quot;%{if|then}&quot; and &quot;%{if|then|else}&quot; cases.</p>
<p>Assuming argument &quot;title&quot; has the value &quot;My Book&quot;, in the first example the text &quot;title My Book&quot;, the 'then' text, will be substituted, resulting in</p>

<pre>    &quot;This book has title My Title&quot;
</pre>
<p>If &quot;title&quot; does not have a value, the empty string is substituted. In the second example, the string &quot;no title&quot;, the 'else' text, will be substituted.</p>
<p>As can be seen, the replacement texts may contain interpolations as well. For convenience, you can use &quot;%{}&quot; to refer to the value of the named argument currently being examinated. The last example above can be written more shortly and elegantly as:</p>

<pre>    &quot;This book has %{title|title %{}|no title}&quot;
</pre> <h3>Testing Values</h3>
<p>Instead of testing for named variables to have a value, you can also test for specific values:</p>

<pre>    &quot;This takes %{days=1|%{} day|%{} days}&quot;
</pre> <h3>List Values</h3>
<p>The replacement values hash may be scalar (in general: strings and numbers) or lists of scalars. If a value is a list of scalars, it is possible to select a particular value from the list by appending an index (period and a number) to the named argument.</p>
<p>Assume &quot;customer&quot; has value &quot;[ &quot;Jones&quot;, &quot;Smith&quot; ]&quot;, then:</p>

<pre>    &quot;%{customer} will be Jones Smith&quot;
    &quot;%{customer.0} will be Jones Smith&quot;
    &quot;%{customer.1} will be Jones&quot;
    &quot;%{customer.2} will be Smith&quot;
</pre>
<p>When the value exceeds the number of elements in the list, an empty value is returned. Index zero, or no index, will return all values concatenated.</p> <h3>Format modifiers</h3>
<p>A named variable may have <i>format modifiers</i> attached to perform formatting operations on the substituted value. Format modifiers start with a colon &quot;:&quot;.</p>
<p>Assuming argument &quot;title&quot; has the value &quot;My Book&quot;, then &quot;%{title:lc}&quot; will yield the title in lowercase &quot;my book&quot;.</p>
<p>The following format modifiers are available:</p>
<dl> 
<dt>&quot;:lc&quot;</dt> 
<dd>Yields the substituted value in all lower case. <p>Using the example above, this will be &quot;my book&quot;.</p> </dd> 
<dt>&quot;:uc&quot;</dt> 
<dd>Yields the substituted value in all upper case. <p>Using the example above, this will be &quot;MY BOOK&quot;.</p> </dd> 
<dt>&quot;:ic&quot;</dt> 
<dd>Yields the substituted value with initial caps, e.g. the first letter of each word is capitalized. <p>Using the example above, this will be &quot;My Book&quot;. Indeed, no difference since the value is already correctly cased.</p> <p>To enforce lower case before applying initial case, use format modifiers &quot;:lc:ic&quot;.</p> </dd> 
<dt>&quot;:sc&quot;</dt> 
<dd>Yields the substituted value with an initial cap and the rest lower case. <p>Using the example above, this will be &quot;My Book&quot;. Again, no difference since the value already has an initial capital.</p> <p>To enforce lower case before applying initial case, use format modifiers &quot;:lc:sc&quot;. Now the result will be &quot;My book&quot;.</p> </dd> 
<dt>&quot;:lpad(&quot;<i>N</i>&quot;)&quot; &quot;:lpad(&quot;<i>N</i>&quot;,&quot;<i>S</i>&quot;)&quot;</dt> 
<dd>Pads the value by repeatedly prepending the string <i>S</i> until the total width is <i>N</i>. <p>If <i>S</i> is omitted, uses spaces.</p> </dd> 
<dt>&quot;:rpad(&quot;<i>N</i>&quot;)&quot; &quot;:rpad(&quot;<i>N</i>&quot;,&quot;<i>S</i>&quot;)&quot;</dt> 
<dd>Pads the value by repeatedly appending the string <i>S</i> until the total width is <i>N</i>. <p>If <i>S</i> is omitted, uses spaces.</p> </dd> 
<dt>&quot;:replace(&quot;<i>SRC</i>&quot;,&quot;<i>DST</i>&quot;)&quot;</dt> 
<dd>Replaces all occurrences of <i>STR</i> by <i>DST</i>, <p>If <i>S</i> is omitted, uses spaces.</p> </dd> 
<dt>&quot;:%&quot;<i>fmt</i></dt> 
<dd>Apply standard <b>printf()</b> formatting, e.g. &quot;%{key:%03d}&quot; yields the numeric value of &quot;key&quot; as a 3-digit string, adding leading zeroes if necessary.</dd>
</dl>
<p>Note that, when combining formatting and conditional interpolation, you must check for the <i>formatted</i> value:</p>

<pre>    &quot;This takes %{days:%02d=01|%{} day|%{} days}&quot;
</pre>
<p>You can prevent a colon from splitting formatters with a backslash:</p>

<pre>     %{title:replace( ,\:)}
</pre> <h3>The Control Hash</h3>
<p>The interpolation process requires two parameters: a hash with settings and values for the named arguments, and the string to be used as a template for interpolation. The hash will be further referred to as the <i>control hash</i>.</p>
<p>The hash can have the following keys:</p>
<dl> 
<dt>args</dt> 
<dd>This is either a hash that contains replacement texts for the named variables, or a subroutine that gets called with a variable as argument and returns a replacement value. <p>This element should be considered mandatory.</p> </dd> 
<dt>separator</dt> 
<dd>The separator used to concatenate list values, see &quot;List Values&quot; above. <p>It defaults to Perl variable $&quot; that, on its turn, defaults to a single space.</p> </dd> 
<dt>activator</dt> 
<dd>This is a single character that activates interpolation. By default this is the percent &quot;%&quot; character.</dd> 
<dt>keypattern</dt> 
<dd>The pattern to match key names. Default is &quot;qr/\w+[-_\w.]*/&quot;.</dd> 
<dt>maxiter</dt> 
<dd>To enable nested substitutions and recursive replacement, the interpolation process is repeated until there are no more interpolations to be made. The maximun number of iterations is limited to the value of &quot;maxiter&quot;. <p>By default maxiter is 16.</p> </dd>
</dl>
<p>An example of a control hash:</p>

<pre>    my %ctl =
      ( args =&gt; {
          customer =&gt; [ &quot;Jones&quot;, &quot;Smith&quot; ],
          days     =&gt; 2,
          title    =&gt; &quot;My Title&quot;,
        },
        separator =&gt; &quot;, &quot;,
      );
</pre> <h3>Object Oriented API</h3>
<pre>    my $ii = String::Interpolate::Named-&gt;new;
    $ii-&gt;ctl(\%ctl);
    $result = $ii-&gt;interpolate($template);
</pre>
<p>For convenience, the control hash may be passed to the constructor:</p>

<pre>    my $ii = String::Interpolate::Named-&gt;new(\%ctl);
    $result = $ii-&gt;interpolate($template);
</pre> <h3>Functional API</h3>
<p>String::Interpolate::Named privides a single function, &quot;interpolate&quot;, which is exported by default.</p>
<p>The subroutine takes two arguments: a reference to a control hash and the template string.</p>

<pre>   $result = interpolate( \%ctl, $template );
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Constructs a new String::Interpolate::Named object.</p>

<pre>    my $ii = String::Interpolate::Named-&gt;new;
</pre>
<p>or</p>

<pre>    my $ii = String::Interpolate::Named-&gt;new(\%ctl);
</pre> <h3>ctl</h3>
<p>Associates a control has with an existing object.</p>

<pre>    $ii-&gt;ctl(\%ctl);
</pre> <h3>interpolate</h3>
<p>This routine performs the actual interpolations. It can be used as a method:</p>

<pre>    $ii-&gt;interpolate($template);
</pre>
<p>and functional:</p>

<pre>    interpolate( \%ctl, $template );
</pre> <h2>REQUIREMENTS</h2>
<p>Minimal Perl version 5.10.1.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>Development of this module takes place on GitHub: &lt;https://github.com/sciurius/perl-String-Interpolate-Named&gt;.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc String::Interpolate::Named
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many of the existing template / interpolate / substitute modules.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2018,2025 Johan Vromans, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
