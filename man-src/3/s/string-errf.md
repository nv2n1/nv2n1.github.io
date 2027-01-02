---
title: "String::Errf(3)"
name: "string-errf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-errf/"
description: "String::Errf – a simple sprintf-like dialect"
---

<p>String::Errf – a simple sprintf-like dialect</p> <h2>VERSION</h2>
<p>version 0.009</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::Errf qw(errf);
  print errf "This process was started at %{start}t with %{args;argument}n.\n",
    { start =&gt; $^T, args =&gt; 0 + @ARGV };</code></pre><p>...might print something like:</p><pre><code>  This process was started at 2010-10-17 14:05:29 with 0 arguments.</code></pre><h2>DESCRIPTION</h2>
<p>String::Errf provides &quot;errf&quot;, a simple string formatter that works something like &quot;sprintf&quot;. It is implemented using String::Formatter and Sub::Exporter. Their documentation may be useful in understanding or extending String::Errf. The &quot;errf&quot; subroutine is only available when imported. Calling String::Errf::errf will not do what you want.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>DIFFERENCES FROM SPRINTF</h2>
<p>The data passed to &quot;errf&quot; should be organized in a single hashref, not a list.</p>
<p>Formatting codes require named parameters, and the available codes are different. See &quot;FORMATTING CODES&quot; below.</p>
<p>As with most String::Formatter formatters, &quot;%&quot; is not a format code. If you want a literal &quot;%&quot;, do not put anything between the two percent signs, just write &quot;%%&quot;.</p> <h3>UNDEF HANDLING</h3>
<p>By default, formatting codes tend to treat &quot;undef&quot; like Perl does: coercing it to an empty string or zero. This was a bad initial decision and will probably change. A &quot;on_undef&quot; handler can be provided when importing &quot;errf&quot; to setup a callback for how undefs should be handled. These two possibilities seem useful:</p>

<pre>  # Very lax; undefs always turn into the same string:
  use String::Errf errf =&gt; { on_undef =&gt; sub { '(undef)' } };
  # Strict; undefs are never valid:
  use String::Errf errf =&gt; { on_undef =&gt; sub {
    Carp::croak(&quot;undef passed to $_[1]{literal}&quot;) } };
  } };
</pre> <h3>FORMATTING CODES</h3>
<p>&quot;errf&quot; formatting codes <i>require</i> a set of arguments between the &quot;%&quot; and the formatting code letter. These arguments are placed in curly braces and separated by semicolons. The first argument is the name of the data to look for in the format data. For example, this is a valid use of &quot;errf&quot;:</p>

<pre>  errf &quot;The current time in %{tz}s is %{now;local}t.&quot;, {
    tz  =&gt; $ENV{TZ},
    now =&gt; time,
  };
</pre>
<p>The second argument, if present, may be a compact form for multiple named arguments. The rest of the arguments will be named values in the form &quot;name=value&quot;. The examples below should help clarify how arguments are passed. When an argument appears in both a compact and named form, the named form trumps the compact form.</p>
<p>The specific codes and their arguments are:</p>
<p><i>s for string</i></p>
<p>The &quot;s&quot; format code is for any string, and takes no arguments. It just includes the named item from the input data.</p>

<pre>  errf &quot;%{name}s&quot;, { name =&gt; 'John Smith' }; # returns &quot;John Smith&quot;
</pre>
<p>Remember, &quot;errf&quot; does <i>not</i> have any of the left- or right-padding formatting that &quot;sprintf&quot; provides. It is not meant for building tables, only strings.</p>
<p><i>i for integer</i></p>
<p>The &quot;i&quot; format code is used for integers. It takes one optional argument, &quot;prefix&quot;, which defaults to the empty string. &quot;prefix&quot; may be given as the compact argument, standing alone. &quot;prefix&quot; is used to prefix non-negative integers. It may only be a plus sign.</p>

<pre>  errf &quot;%{x}i&quot;,    { x =&gt; 10 }; # returns &quot;10&quot;
  errf &quot;%{x;+}i&quot;,  { x =&gt; 10 }; # returns &quot;+10&quot;
  errf &quot;%{x;prefix=+}i&quot;,  { x =&gt; 10 }; # returns &quot;+10&quot;
</pre>
<p>The rounding behavior for non-integer values <i>is not currently specified</i>.</p>
<p><i>f for float (or fractional)</i></p>
<p>The &quot;f&quot; format code is for numbers with sub-integer precision. It works just like &quot;i&quot;, but adds a &quot;precision&quot; argument which specifies how many decimal places of precision to display. The compact argument may be just the prefix or the prefix followed by a period followed by the precision.</p>

<pre>  errf &quot;%{x}f&quot;,     { x =&gt; 10.1234 }; # returns &quot;10&quot;;
  errf &quot;%{x;+}f&quot;,   { x =&gt; 10.1234 }; # returns &quot;+10&quot;;
  errf &quot;%{x;.2}f&quot;,  { x =&gt; 10.1234 }; # returns  &quot;10.12&quot;;
  errf &quot;%{x;+.2}f&quot;, { x =&gt; 10.1234 }; # returns &quot;+10.12&quot;;
  errf &quot;%{x;precision=.2}f&quot;,          { x =&gt; 10.1234 }; # returns  &quot;10.12&quot;;
  errf &quot;%{x;prefix=+;precision=.2}f&quot;, { x =&gt; 10.1234 }; # returns &quot;+10.12&quot;;
</pre>
<p><i>t for time</i></p>
<p>The &quot;t&quot; format code is used to format timestamps provided in epoch seconds. It can be given two arguments: &quot;type&quot; and &quot;tz&quot;.</p>
<p>&quot;type&quot; can be either date, time, or datetime, and indicates what part of the timestamp should be displayed. The default is datetime. &quot;tz&quot; requests that the timestamp be displayed in either UTC or the local time zone. The default is local.</p>
<p>The compact form is just &quot;type&quot; alone.</p>

<pre>  # Assuming our local time zone is America/New_York...
  errf &quot;%{x}t&quot;,               { x =&gt; 1280530906 }; # &quot;2010-07-30 19:01:46&quot;
  errf &quot;%{x;type=date}t&quot;,     { x =&gt; 1280530906 }; # &quot;2010-07-30&quot;
  errf &quot;%{x;type=time}t&quot;,     { x =&gt; 1280530906 }; # &quot;19:01:46&quot;
  errf &quot;%{x;type=datetime}t&quot;, { x =&gt; 1280530906 }; # &quot;2010-07-30 19:01:46&quot;
  errf &quot;%{x;tz=UTC}t&quot;,               { x =&gt; 1280530906 }; # &quot;2010-07-30 23:01:46 UTC&quot;
  errf &quot;%{x;tz=UTC;type=date}t&quot;,     { x =&gt; 1280530906 }; # &quot;2010-07-30 UTC&quot;
  errf &quot;%{x;tz=UTC;type=time}t&quot;,     { x =&gt; 1280530906 }; # &quot;23:01:46 UTC&quot;
  errf &quot;%{x;tz=UTC;type=datetime}t&quot;, { x =&gt; 1280530906 }; # &quot;2010-07-30 23:01:46 UTC&quot;
</pre>
<p><i>n and N for numbered</i></p>
<p>The &quot;n&quot; and &quot;N&quot; format codes are for picking words based on number. It takes two of its own arguments, &quot;singular&quot; and &quot;plural&quot;, as well as &quot;prefix&quot; and &quot;precision&quot; which may be used for formatting the number itself.</p>
<p>If the value being formatted is 1, the singular word is used. Otherwise, the plural form is used.</p>

<pre>  errf &quot;%{x;singular=dog;plural=dogs}n&quot;, { x =&gt; 0 }; # 0 dogs
  errf &quot;%{x;singular=dog;plural=dogs}n&quot;, { x =&gt; 1 }; # 1 dog
  errf &quot;%{x;singular=dog;plural=dogs}n&quot;, { x =&gt; 2 }; # 2 dogs
  errf &quot;%{x;singular=dog;plural=dogs}n&quot;, { x =&gt; 1.4 }; # 1.4 dogs
  errf &quot;%{x;singular=dog;plural=dogs;precision=1}n&quot;, { x =&gt; 1.4 }; # 1.4 dogs
  errf &quot;%{x;singular=dog;plural=dogs;precision=0}n&quot;, { x =&gt; 1.4 }; # 1 dog
</pre>
<p>If &quot;N&quot; is used instead of &quot;n&quot;, the number will not be included, only the chosen word.</p>

<pre>  errf &quot;%{x;singular=is;plural=are}N&quot;, { x =&gt; 0 }; # are
  errf &quot;%{x;singular=is;plural=are}N&quot;, { x =&gt; 1 }; # is
  errf &quot;%{x;singular=is;plural=are}N&quot;, { x =&gt; 2 }; # are
  errf &quot;%{x;singular=is;plural=are}N&quot;, { x =&gt; 1.4 }; # 1.4 are
  errf &quot;%{x;singular=is;plural=are;precision=1}N&quot;, { x =&gt; 1.4 }; # 1.4 are
  errf &quot;%{x;singular=is;plural=are;precision=0}N&quot;, { x =&gt; 1.4 }; # 1 is
</pre>
<p>The compact form may take any of the following forms:</p>

<pre>  word          - equivalent to singular=word
  word+suffix   - equivalent to singular=word;plural=wordsuffix
  word1/word2   - equivalent to singular=word;plural=word2
</pre>
<p>If no singular form is given, an exception is thrown. If no plural form is given, one will be generated according to some basic rules of English noun orthography.</p>
<p><i></i></p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Pedro Melo &lt;melo@simplicidade.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
