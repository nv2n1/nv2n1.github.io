---
title: "App::Sqitch::X(3)"
name: "app-sqitch-x"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-x/"
description: "App::Sqitch::X – Sqitch Exception class"
---

<p>App::Sqitch::X - Sqitch Exception class</p> <h2>Synopsis</h2>
<pre><code>  use Locale::TextDomain;
  use App::Sqitch::X qw(hurl);
  open my $fh, '&gt;', 'foo.txt' or hurl {
      ident   =&gt; 'io',
      message =&gt; __x 'Cannot open {file}: {err}", file =&gt; 'foo.txt', err =&gt; $!,
  };</code></pre><p>Developer:</p><pre><code>  hurl 'Odd number of arguments passed to burf()' if @_ % 2;</code></pre><h2>Description</h2>
<p>This module provides implements Sqitch exceptions. Exceptions may be thrown by any part of the code, and, as long as a command is running, they will be handled, showing the error message to the user.</p> <h2>Interface</h2> <h3>Function</h3>
<p><i>&quot;hurl&quot;</i><i></i></p>
<p>Throws an exception. Pass the parameters as a hash reference, like so:</p>

<pre>  use App::Sqitch::X qw(hurl);
  open my $fh, '&gt;', 'foo.txt' or hurl {
      ident   =&gt; 'io',
      message =&gt; __x 'Cannot open {file}: {err}&quot;, file =&gt; 'foo.txt', err =&gt; $!,
  };
</pre>
<p>More simply, if all you need to pass are the &quot;ident&quot; and &quot;message&quot; parameters, you can pass them as the only arguments to hurl():</p>

<pre>  open my $fh, '&gt;', 'foo.txt'
    or hurl io =&gt; __x 'Cannot open {file}: {err}&quot;, file =&gt; 'foo.txt', err =&gt; $!
</pre>
<p>For errors that should only happen during development (e.g., an invalid parameter passed by some other library that should know better), you can omit the &quot;ident&quot;:</p>

<pre>  hurl 'Odd number of arguments passed to burf()' if @_ % 2;
</pre>
<p>In this case, the &quot;ident&quot; will be &quot;DEV&quot;, which you should not otherwise use. Sqitch will emit a more detailed error message, including a stack trace, when it sees &quot;DEV&quot; exceptions.</p>
<p>The supported parameters are:</p>
<dl> 
<dt>&quot;ident&quot;</dt> 
<dd>A non-localized string identifying the type of exception.</dd> 
<dt>&quot;message&quot;</dt> 
<dd>The exception message. Use Locale::TextDomain to craft localized messages.</dd> 
<dt>&quot;exitval&quot;</dt> 
<dd>Suggested exit value to use. Defaults to 2. This will be used if Sqitch handles an exception while a command is running.</dd>
</dl> <h3>Methods</h3>
<p><i>&quot;as_string&quot;</i><i></i></p>

<pre>  my $errstr = $x-&gt;as_string;
</pre>
<p>Returns the stringified representation of the exception. This value is also used for string overloading of the exception object, which means it is the output shown for uncaught exceptions. Its contents are the concatenation of the exception message, the previous exception (if any), and the stack trace.</p>
<p><i>&quot;details_string&quot;</i><i></i></p>

<pre>  my $errstr = $x-&gt;details;
</pre>
<p>Returns the the stringified version of the previous exception (if any), and the stack trace.</p> <h2>Handling Exceptions</h2>
<p>use Try::Tiny to do exception handling, like so:</p>

<pre>  use Try::Tiny;
  try {
      # ...
  } catch {
      die $_ unless eval { $_-&gt;isa('App::Sqitch::X') };
      $sqitch-&gt;vent($x_-&gt;message);
      if ($_-&gt;ident eq 'DEV') {
          $sqitch-&gt;vent($_-&gt;stack_trace-&gt;as_string);
      } else {
          $sqitch-&gt;debug($_-&gt;stack_trace-&gt;as_string);
      }
      exit $_-&gt;exitval;
  };
</pre>
<p>Use the &quot;ident&quot; attribute to determine what category of exception it is, and take changes as appropriate.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
