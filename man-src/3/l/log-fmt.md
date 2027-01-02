---
title: "Log::Fmt(3)"
name: "log-fmt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-fmt/"
description: "Log::Fmt – a little parser and emitter of structured log lines"
---

<p>Log::Fmt – a little parser and emitter of structured log lines</p> <h2>VERSION</h2>
<p>version 3.101</p> <h2>OVERVIEW</h2>
<p>This library primarily exists to service Log::Dispatchouli's &quot;log_event&quot; methods. It converts an arrayref of key/value pairs to a string that a human can scan tolerably well, and which a machine can parse about as well. It can also do that tolerably-okay parsing for you.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>format_event_string</h3>
<pre>  my $octets = Log::Fmt-&gt;format_event_string([
    key1 =&gt; $value1,
    key2 =&gt; $value2,
  ]);
</pre>
<p>Note especially that if any value to encode is a reference <i>to a reference</i>, then String::Flogger is used to encode the referenced value. This means you can embed, in your logfmt, a JSON dump of a structure by passing a reference to the structure, instead of passing the structure itself.</p>
<p>String values are assumed to be character strings, and will be UTF-8 encoded as part of the formatting process.</p> <h3>parse_event_string</h3>
<pre>  my $kv_pairs = Log::Fmt-&gt;parse_event_string($octets);
</pre>
<p>Given the kind of (byte) string emitted by &quot;format_event_string&quot;, this method returns a reference to an array of key/value pairs. After being unquoted, value strings will be UTF-8 decoded into character strings.</p>
<p>This isn't exactly a round trip. First off, the formatting can change illegal keys by replacing characters with question marks, or replacing empty strings with tildes. Secondly, the formatter will expand some values like arrayrefs and hashrefs into multiple keys, but the parser will not recombined those keys into structures. Also, there might be other asymmetric conversions. That said, the string escaping done by the formatter should correctly reverse.</p>
<p>If the input string is badly formed, hunks that don't appear to be value key/value pairs will be presented as values for the key &quot;junk&quot;.</p> <h3>parse_event_string_as_hash</h3>
<pre>    my $hashref = Log::Fmt-&gt;parse_event_string_as_hash($line);
</pre>
<p>This parses the given line as logfmt, then puts the key/value pairs into a hash and returns a reference to it.</p>
<p>Because nothing prevents a single key from appearing more than once, you should use this with the understanding that data could be lost. No guarantee is made of which value will be preserved.</p> <h2>SPECIFICATION</h2> <h3>The logfmt text format</h3>
<p>Although quite a few tools exist for managing &quot;logfmt&quot;, there is no spec-like document for it. Because you may require multiple implementations, a specification can be helpful.</p>
<p>Every logfmt event is a sequence of pairs in the form &quot;key=value&quot;. Pairs are separated by a single space.</p>

<pre>    event = pair *(WSP pair)
    pair  = key &quot;=&quot; value
    okchr = %x21 / %x23-3c / %x3e-5b / %x5d-7e ; VCHAR minus \ and &quot; and =
    key   = 1*(okchr)
    value = key / quoted
    quoted = DQUOTE *( escaped / quoted-ok / okchr / eightbit ) DQUOTE
    escaped         = escaped-special / escaped-hex
    escaped-special = &quot;\\&quot; / &quot;\n&quot; / &quot;\r&quot; / &quot;\t&quot; / (&quot;\&quot; DQUOTE)
    escaped-hex     = &quot;\x{&quot; 2HEXDIG &quot;}&quot; ; lowercase forms okay also
    quoted-ok       = SP / &quot;=&quot;
    eightbit        = %x80-ff
</pre>
<p>When formatting a value, if a value is already a valid &quot;key&quot; token, use it without further quoting.</p> <h3>Quoting a Unicode string</h3>
<p>It is preferable to build quoted values from a Unicode string, because it's possible to know whether a given codepoint is a non-ASCII unsafe character, like &quot;LINE SEPARATOR&quot;. Safe non-ASCII characters can be directly UTF-8 encoded, rather than quoted with &quot;\x{...}&quot;. In that way, viewing logfmt events with a standard terminal can show something like:</p>

<pre>    user.name=&quot;Jürgen&quot;
</pre>
<p>To generate a &quot;quoted&quot; from a Unicode string, for each codepoint:</p>
<ul> <li>convert &quot;\&quot; to &quot;\\&quot;</li> <li>convert &quot;&quot;&quot; to &quot;\&quot;&quot;</li> <li>convert a newline (U+000A) to &quot;\n&quot;</li> <li>convert a carriage return (U+000D) to &quot;\r&quot;</li> <li>convert a character tabulation (U+0009) to &quot;\t&quot;</li> <li>for any control character (by general category) or vertical newline:</li>
</ul> <ul> <li>encode the character into a UTF-8 bytestring</li> <li>convert each byte in the bytestring into &quot;\x{...}&quot; form</li> <li>use that sequence of &quot;\x{...}&quot; codes in place of the replaced character</li>
</ul> 
<p>Finally, UTF-8 encode the entire string and wrap it in double qoutes.</p>
<p><b>This Perl implementation assumes that all string values to be encoded are</b> <b>character strings!</b></p>
<p><i>Quoting a bytestring</i></p>
<p>Encoding a Unicode string is preferable, but may not be practical. In those cases when you have only a byte sequence, apply these steps.</p>
<p>For each byte (using ASCII conventions):</p>
<ul> <li>convert &quot;\&quot; to &quot;\\&quot;</li> <li>convert &quot;&quot;&quot; to &quot;\&quot;&quot;</li> <li>convert a newline (%0a) to &quot;\n&quot;</li> <li>convert a carriage return (%0d) to &quot;\r&quot;</li> <li>convert a character tabulation (%x09) to &quot;\t&quot;</li> <li>convert any control character (&quot;%x00-1f / %x7f&quot;) to the &quot;\x{...}&quot; form</li> <li>convert any non-ASCII byte (&quot;%x80-ff&quot;) to the &quot;\x{...}&quot; form</li>
</ul>
<p>Finally, wrap the string in double quotes.</p>
<p><i>Special values</i></p>
<p>There are no reserved or sentinel values for undefined values, null pointers, or the like. Convention is to use a single identifier surrounded by tildes to indicate such a value. For example, given a null pointer for the &quot;user.name&quot; value, a system might log:</p>

<pre>    user.name=~null~
</pre>
<p>If &quot;~null~&quot; was a valid username, there would be ambiguity here. The choice of exact sentinels is left to the implementing system.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
