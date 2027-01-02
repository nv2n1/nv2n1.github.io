---
title: "Devel::Backtrace::Point(3)"
name: "devel-backtrace-point"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-backtrace-point/"
description: "Devel::Backtrace::Point – Object oriented access to the information caller() provides"
---

<p>Devel::Backtrace::Point – Object oriented access to the information caller() provides</p> <h2>SYNOPSIS</h2>
<pre><code>    print Devel::Backtrace::Point-&gt;new([caller(0)])-&gt;to_long_string;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a nice way to access all the information caller provides on a given level. It is used by Devel::Backtrace, which generates an array of all trace points.</p> <h2>METHODS</h2> <h3>$p-&gt;package, $p-&gt;filename, $p-&gt;line, $p-&gt;subroutine, $p-&gt;hasargs, $p-&gt;wantarray, $p-&gt;evaltext, $p-&gt;is_require, $p-&gt;hints, $p-&gt;bitmask, $p-&gt;hinthash</h3>
<p>See &quot;caller&quot; in perlfunc for documentation of these fields.</p>
<p>hinthash is only available in perl 5.9 and higher. When this module is loaded, it tests how many values caller returns. Depending on the result, it adds the necessary accessors. Thus, you should be able to find out if your perl supports hinthash by using &quot;can&quot; in UNIVERSAL:</p>

<pre>    Devel::Backtrace::Point-&gt;can('hinthash');
</pre> <h3>$p-&gt;level</h3>
<p>This is the level given to <b>new()</b>. It's intended to be the parameter that was given to <b>caller()</b>.</p> <h3>$p-&gt;called_package</h3>
<p>This returns the package that $p-&gt;subroutine is in.</p>
<p>If $p-&gt;subroutine does not contain '::', then '(unknown)' is returned. This is the case if $p-&gt;subroutine is '(eval)'.</p> <h3>$p-&gt;by_index($i)</h3>
<p>You may also access the fields by their index in the list that <b>caller()</b> returns. This may be useful if some future perl version introduces a new field for caller, and the author of this module doesn't react in time.</p> <h3>new([caller($i)])</h3>
<p>This constructs a Devel::Backtrace object. The argument must be a reference to an array holding the return values of <b>caller()</b>. This array must have either three or ten elements (or eleven if hinthash is supported) (see &quot;caller&quot; in perlfunc).</p>
<p>Optional additional parameters:</p>

<pre>    -format =&gt; 'formatstring',
    -level =&gt; $i
</pre>
<p>The format string will be used as a default for <b>to_string()</b>.</p>
<p>The level should be the parameter that was given to <b>caller()</b> to obtain the caller information.</p> <h3>$tracepoint-&gt;<b>to_string()</b></h3>
<p>Returns a string of the form &quot;Blah::subname called from main (foo.pl:17)&quot;. This means that the subroutine &quot;subname&quot; from package &quot;Blah&quot; was called by package &quot;main&quot; in &quot;foo.pl&quot; line 17.</p>
<p>If you print a &quot;Devel::Backtrace::Point&quot; object or otherwise treat it as a string, <b>to_string()</b> will be called automatically due to overloading.</p>
<p>Optional parameters: -format =&gt; 'formatstring'</p>
<p>The format string changes the appearance of the return value. It can contain %p (package), %c (called_package), %f (filename), %l (line), %s (subroutine), %a (hasargs), %e (evaltext), %r (is_require), %h (hints), %b (bitmask), %i (level), %I (level, see below).</p>
<p>The difference between %i and %I is that the former is the argument to <b>caller()</b> while the latter is actually the index in $backtrace-&gt;<b>points()</b>. %i and %I are different if &quot;-start&quot;, <b>skipme()</b> or <b>skipmysubs()</b> is used in Devel::Backtrace.</p>
<p>If no format string is given, the one passed to &quot;new&quot; will be used. If none was given to &quot;new&quot;, the format string defaults to 'default', which is an abbreviation for &quot;%s called from %p (%f:%l)&quot;.</p>
<p>Format strings have been added in Devel-Backtrace-0.10.</p> <h3>$tracepoint-&gt;<b>to_long_string()</b></h3>
<p>This returns a string which lists all available fields in a table that spans several lines.</p>
<p>Example:</p>

<pre>    package: main
    filename: /tmp/foo.pl
    line: 6
    subroutine: main::foo
    hasargs: 1
    wantarray: undef
    evaltext: undef
    is_require: undef
    hints: 0
    bitmask: \00\00\00\00\00\00\00\00\00\00\00\00
</pre>
<p>hinthash is not included in the output, as it is a hash.</p> <h3>FIELDS</h3>
<p>This constant contains a list of all the available field names. The number of fields depends on your perl version.</p> <h2>SEE ALSO</h2>
<p>Devel::Backtrace</p> <h2>AUTHOR</h2>
<p>Christoph Bussenius &lt;pepe@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This Perl module is in the public domain.</p>
<p>If your country's law does not allow this module being in the public domain or does not include the concept of public domain, you may use the module under the same terms as perl itself.</p>
