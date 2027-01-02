---
title: "Commandable::Invocation(3)"
name: "commandable-invocation"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commandable-invocation/"
description: "\"Commandable::Invocation\" – represents one invocation of a CLI command"
---

<p>&quot;Commandable::Invocation&quot; – represents one invocation of a CLI command</p> <h2>SYNOPSIS</h2>
<pre><code>   my %commands = (
      exit  =&gt; sub { exit },
      print =&gt; sub { print $_[0]-&gt;peek_remaining },
      ...
   );
   while(1) {
      my $inv = Commmandable::Invocation-&gt;new( scalar &lt;STDIN&gt; );
      $commands{ $inv-&gt;pull_token }-&gt;( $inv );
   }</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class represent the text of a single invocation of a CLI command, allowing it to be incrementally parsed and broken into individual tokens during dispatch and invocation.</p> <h3>Tokens</h3>
<p>When parsing for the next token, strings quoted using quote marks (&quot;&quot;) will be retained as a single token. Otherwise, tokens are split on (non-preserved) whitespace.</p>
<p>Quote marks and backslashes may be escaped using &quot;\&quot; characters.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $inv = Commandable::Invocation-&gt;new( $text )
</pre>
<p>Constructs a new instance, initialised to contain the given text string.</p> <h3>new_from_tokens</h3>
<pre>   $inv = Commandable::Invocation-&gt;new_from_tokens( @tokens )
</pre>
<p><i>Since version 0.03.</i></p>
<p>Constructs a new instance, initialised to contain text from the given tokens, such that subsequent calls to &quot;pull_token&quot; will yield the given list of tokens. This may be handy for constructing instances from @ARGV or similar cases where text has already been parsed and split into tokens.</p> <h2>METHODS</h2> <h3>peek_token</h3>
<pre>   $token = $inv-&gt;peek_token;
</pre>
<p>Looks at, but does not remove, the next token in the text string. Subsequent calls to this method will yield the same string, as will the next call to &quot;pull_token&quot;.</p> <h3>pull_token</h3>
<pre>   $token = $inv-&gt;pull_token;
</pre>
<p>Removes the next token from the text string and returns it.</p> <h3>peek_remaining</h3>
<pre>   $text = $inv-&gt;peek_remaining;
</pre>
<p><i>Since version 0.04.</i></p>
<p>Returns the entire unparsed content of the rest of the text string.</p> <h3>putback_tokens</h3>
<pre>   $inv-&gt;putback_tokens( @tokens );
</pre>
<p><i>Since version 0.02.</i></p>
<p>Prepends text back onto the stored text string such that subsequent calls to &quot;pull_token&quot; will yield the given list of tokens once more. This takes care to quote tokens with spaces inside, and escape any embedded backslashes or quote marks.</p>
<p>This method is intended to be used, for example, around a commandline option parser which handles mixed options and arguments, to put back the non-option positional arguments after the options have been parsed and removed from it.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
