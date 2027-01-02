---
title: "Rex::Template(3)"
name: "rex-template"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-template/"
description: "Rex::Template – simple template engine"
---

<p>Rex::Template – simple template engine</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Template;
 my $template = Rex::Template-&gt;new;
 print $template-&gt;parse($content, \%template_vars);
 print $template-&gt;parse($content, @template_vars);</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple template engine for configuration files. It is included mostly for backwards compatibility, and it is recommended to use Rex::Template::NG instead (for better control of chomping new lines, and better diagnostics if things go wrong).</p> <h3>SYNTAX</h3>
<p>The following syntax is recognized:</p>
<ul> <li>anything between &quot;&lt;%&quot; and &quot;%&gt;&quot; markers are considered as a template directive, which is treated as Perl code</li> <li>if the opening marker is followed by an equal sign (&quot;&lt;%=&quot;) or a plus sign (&quot;&lt;%+&quot;), then the directive is replaced with the value it evaluates to</li> <li>if the closing marker is prefixed with a minus sign (&quot;-%&gt;&quot;), then any trailing newlines are chomped for that directive</li>
</ul>
<p>The built-in template support is intentionally kept basic and simple. For anything more sophisticated, please use your favorite template engine.</p> <h3>EXAMPLES</h3>
<p>Plain text is unchanged:</p>

<pre> my $result = $template-&gt;parse( 'one two three', {} );
 # $result is 'one two three'
</pre>
<p>Variable interpolation:</p>

<pre> my $result = template-&gt;parse( 'Hello, this is &lt;%= $::name %&gt;', { name =&gt; 'foo' } ); # original format
 my $result = template-&gt;parse( 'Hello, this is &lt;%+ $::name %&gt;', { name =&gt; 'foo' } ); # alternative format with + sign
 my $result = template-&gt;parse( 'Hello, this is &lt;%= $name %&gt;',   { name =&gt; 'foo' } ); # local variables
 my $result = template-&gt;parse( 'Hello, this is &lt;%= $name %&gt;',     name =&gt; 'foo'   ); # array of variables, instead of hashref
 # $result is 'Hello, this is foo' for all cases above
</pre>
<p>Simple evaluation:</p>

<pre> my $result = $template-&gt;parse( '&lt;%= join(&quot;/&quot;, @{$elements} ) %&gt;', elements =&gt; [qw(one two three)] );
 # $result is 'one/two/three'
</pre>
<p>Embedded code blocks:</p>

<pre> my $content = '&lt;% if ($logged_in) { %&gt;
 Logged in!
 &lt;% } else { %&gt;
 Logged out!
 &lt;% } %&gt;';
 my $result = $template-&gt;parse( $content, logged_in =&gt; 1 );
 # $result is &quot;\nLogged in!\n&quot;
</pre> <h2>DIAGNOSTICS</h2>
<p>Not much, mainly due to the internal approach of the module.</p>
<p>If there was a problem, it prints an &quot;INFO&quot; level <i>&quot;syntax error at ...&quot;</i>, followed by a &quot;WARN&quot; about <i>&quot;It seems that there was an error processing the template because the result is empty.&quot;</i>, and finally <i>&quot;Error processing template at ...&quot;</i>.</p>
<p>The beginning of the reported syntax error might give some clue where the error happened in the template, but that's it.</p>
<p>Use Rex::Template::NG instead for better diagnostics.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>If $Rex::Template::BE_LOCAL is set to a true value, then local template variables are supported instead of only global ones ($foo vs $::foo). The default value is 1 since Rex-0.41. It can be disabled with the no_local_template_vars feature flag.</p>
<p>If $Rex::Template::DO_CHOMP is set to a true value, then any trailing new line character resulting from template directives are chomped. Defaults to 0.</p>
<p>This module does not support any environment variables.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>parse($content, $variables)</h3>
<p>Parse $content as a template, using $variables hash reference to pass name-value pairs of variables to make them available for the template function.</p>
<p>Alternatively, the variables may be passed as an array instead of a hash reference.</p> <h3>is_defined($variable, $default_value)</h3>
<p>This function will check if $variable is defined. If yes, it will return the value of $variable, otherwise it will return $default_value.</p>
<p>You can use this function inside your templates, for example:</p>

<pre> ServerTokens &lt;%= is_defined( $::server_tokens, 'Prod' ) %&gt;
</pre>   <h2>BUGS AND LIMITATIONS</h2>
<p>It might not be able to chomp new line characters resulting from templates in every case.</p>
<p>It can't report useful diagnostic messages upon errors.</p>
<p>Use Rex::Template::NG instead.</p>
