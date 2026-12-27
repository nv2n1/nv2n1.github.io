---
title: "autodie::exception(3)"
name: "autodie-exception"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie-exception/"
description: "autodie::exception – Exceptions from autodying functions."
---

<p>autodie::exception – Exceptions from autodying functions.</p> <h2>SYNOPSIS</h2>
<pre><code>    eval {
        use autodie;
        open(my $fh, '&lt;', 'some_file.txt');
        ...
    };
    if (my $E = $@) {
        say "Ooops!  ",$E-&gt;caller," had problems: $@";
    }</code></pre><h2>DESCRIPTION</h2>
<p>When an autodie enabled function fails, it generates an &quot;autodie::exception&quot; object. This can be interrogated to determine further information about the error that occurred.</p>
<p>This document is broken into two sections; those methods that are most useful to the end-developer, and those methods for anyone wishing to subclass or get very familiar with &quot;autodie::exception&quot;.</p> <h3>Common Methods</h3>
<p>These methods are intended to be used in the everyday dealing of exceptions.</p>
<p>The following assume that the error has been copied into a separate scalar:</p>

<pre>    if ($E = $@) {
        ...
    }
</pre>
<p>This is not required, but is recommended in case any code is called which may reset or alter $@.</p>
<p><i>args</i></p>

<pre>    my $array_ref = $E-&gt;args;
</pre>
<p>Provides a reference to the arguments passed to the subroutine that died.</p>
<p><i>function</i></p>

<pre>    my $sub = $E-&gt;function;
</pre>
<p>The subroutine (including package) that threw the exception.</p>
<p><i>file</i></p>

<pre>    my $file = $E-&gt;file;
</pre>
<p>The file in which the error occurred (eg, &quot;myscript.pl&quot; or &quot;MyTest.pm&quot;).</p>
<p><i>package</i></p>

<pre>    my $package = $E-&gt;package;
</pre>
<p>The package from which the exceptional subroutine was called.</p>
<p><i>caller</i></p>

<pre>    my $caller = $E-&gt;caller;
</pre>
<p>The subroutine that <i>called</i> the exceptional code.</p>
<p><i>line</i></p>

<pre>    my $line = $E-&gt;line;
</pre>
<p>The line in &quot;$E-&gt;file&quot; where the exceptional code was called.</p>
<p><i>context</i></p>

<pre>    my $context = $E-&gt;context;
</pre>
<p>The context in which the subroutine was called by autodie; usually the same as the context in which you called the autodying subroutine. This can be 'list', 'scalar', or undefined (unknown). It will never be 'void', as &quot;autodie&quot; always captures the return value in one way or another.</p>
<p>For some core functions that always return a scalar value regardless of their context (eg, &quot;chown&quot;), this may be 'scalar', even if you used a list context.</p>
<p><i>return</i></p>

<pre>    my $return_value = $E-&gt;return;
</pre>
<p>The value(s) returned by the failed subroutine. When the subroutine was called in a list context, this will always be a reference to an array containing the results. When the subroutine was called in a scalar context, this will be the actual scalar returned.</p>
<p><i>errno</i></p>

<pre>    my $errno = $E-&gt;errno;
</pre>
<p>The value of $! at the time when the exception occurred.</p>
<p><b>NOTE</b>: This method will leave the main &quot;autodie::exception&quot; class and become part of a role in the future. You should only call &quot;errno&quot; for exceptions where $! would reasonably have been set on failure.</p>
<p><i>eval_error</i></p>

<pre>    my $old_eval_error = $E-&gt;eval_error;
</pre>
<p>The contents of $@ immediately after autodie triggered an exception. This may be useful when dealing with modules such as Text::Balanced that set (but do not throw) $@ on error.</p>
<p><i>matches</i></p>

<pre>    if ( $e-&gt;matches('open') ) { ... }
    if ( 'open' ~~ $e ) { ... }
</pre>
<p>&quot;matches&quot; is used to determine whether a given exception matches a particular role.</p>
<p>An exception is considered to match a string if:</p>
<ul> <li>For a string not starting with a colon, the string exactly matches the package and subroutine that threw the exception. For example, &quot;MyModule::log&quot;. If the string does not contain a package name, &quot;CORE::&quot; is assumed.</li> <li>For a string that does start with a colon, if the subroutine throwing the exception <i>does</i> that behaviour. For example, the &quot;CORE::open&quot; subroutine does &quot;:file&quot;, &quot;:io&quot; and &quot;:all&quot;. <p>See &quot;CATEGORIES&quot; in autodie for further information.</p> <p>On Perl 5.10 and above, using smart-match (&quot;~~&quot;) with an &quot;autodie::exception&quot; object will use &quot;matches&quot; underneath. This module used to recommend using smart-match with the exception object on the left hand side, but in future Perls that is likely to stop working. The smart-match facility of this class should only be used with the exception object on the right hand side. Having the exception object on the right is both future-proof and portable to older Perls, back to 5.10. Beware that this facility can only be relied upon when it is certain that the exception object actually is an &quot;autodie::exception&quot; object; it is no more capable than an explicit call to the &quot;matches&quot; method.</p> </li>
</ul> <h3>Advanced methods</h3>
<p>The following methods, while usable from anywhere, are primarily intended for developers wishing to subclass &quot;autodie::exception&quot;, write code that registers custom error messages, or otherwise work closely with the &quot;autodie::exception&quot; model.</p>
<p><i>register</i></p>

<pre>    autodie::exception-&gt;register( 'CORE::open' =&gt; \&amp;mysub );
</pre>
<p>The &quot;register&quot; method allows for the registration of a message handler for a given subroutine. The full subroutine name including the package should be used.</p>
<p>Registered message handlers will receive the &quot;autodie::exception&quot; object as the first parameter.</p>
<p><i>add_file_and_line</i></p>

<pre>    say &quot;Problem occurred&quot;,$@-&gt;add_file_and_line;
</pre>
<p>Returns the string &quot; at %s line %d&quot;, where %s is replaced with the filename, and %d is replaced with the line number.</p>
<p>Primarily intended for use by format handlers.</p>
<p><i>stringify</i></p>

<pre>    say &quot;The error was: &quot;,$@-&gt;stringify;
</pre>
<p>Formats the error as a human readable string. Usually there's no reason to call this directly, as it is used automatically if an &quot;autodie::exception&quot; object is ever used as a string.</p>
<p>Child classes can override this method to change how they're stringified.</p>
<p><i>format_default</i></p>

<pre>    my $error_string = $E-&gt;format_default;
</pre>
<p>This produces the default error string for the given exception, <i>without using any registered message handlers</i>. It is primarily intended to be called from a message handler when they have been passed an exception they don't want to format.</p>
<p>Child classes can override this method to change how default messages are formatted.</p>
<p><i>new</i></p>

<pre>    my $error = autodie::exception-&gt;new(
        args =&gt; \@_,
        function =&gt; &quot;CORE::open&quot;,
        errno =&gt; $!,
        context =&gt; 'scalar',
        return =&gt; undef,
    );
</pre>
<p>Creates a new &quot;autodie::exception&quot; object. Normally called directly from an autodying function. The &quot;function&quot; argument is required, its the function we were trying to call that generated the exception. The &quot;args&quot; parameter is optional.</p>
<p>The &quot;errno&quot; value is optional. In versions of &quot;autodie::exception&quot; 1.99 and earlier the code would try to automatically use the current value of $!, but this was unreliable and is no longer supported.</p>
<p>Atrributes such as package, file, and caller are determined automatically, and cannot be specified.</p> <h2>SEE ALSO</h2>
<p>autodie, autodie::exception::system</p> <h2>LICENSE</h2>
<p>Copyright (C)2008 Paul Fenwick</p>
<p>This is free software. You may modify and/or redistribute this code under the same terms as Perl 5.10 itself, or, at your option, any later version of Perl 5.</p> <h2>AUTHOR</h2>
<p>Paul Fenwick &lt;pjf@perltraining.com.au&gt;</p>
