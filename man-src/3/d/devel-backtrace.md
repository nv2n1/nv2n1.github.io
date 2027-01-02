---
title: "Devel::Backtrace(3)"
name: "devel-backtrace"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-backtrace/"
description: "Devel::Backtrace – Object-oriented backtrace"
---

<p>Devel::Backtrace – Object-oriented backtrace</p> <h2>VERSION</h2>
<p>This is version 0.12.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $backtrace = Devel::Backtrace-&gt;new;
    print $backtrace; # use automatic stringification
                      # See EXAMPLES to see what the output might look like
    print $backtrace-&gt;point(0)-&gt;line;</code></pre><h2>METHODS</h2> <h3>Devel::Backtrace-&gt;<b>new()</b></h3>
<p>Optional parameters: -start =&gt; $start, -format =&gt; $format</p>
<p>If only one parameter is given, it will be used as $start.</p>
<p>Constructs a new &quot;Devel::Backtrace&quot; which is filled with all the information &quot;caller($i)&quot; provides, where $i starts from $start. If no argument is given, $start defaults to 0.</p>
<p>If $start is 1 (or higher), the backtrace won't contain the information that (and where) <b>Devel::Backtrace::new()</b> was called.</p> <h3>$backtrace-&gt;point($i)</h3>
<p>Returns the i'th tracepoint as a Devel::Backtrace::Point object (see its documentation for how to access every bit of information).</p>
<p>Note that the following code snippet will print the information of &quot;caller($start+$i)&quot;:</p>

<pre>    print Devel::Backtrace-&gt;new($start)-&gt;point($i)
</pre> <h3>$backtrace-&gt;<b>points()</b></h3>
<p>Returns a list of all tracepoints. In scalar context, the number of tracepoints is returned.</p> <h3>$backtrace-&gt;skipme([$package])</h3>
<p>This method deletes all leading tracepoints that contain information about calls within $package. Afterwards the $backtrace will look as though it had been created with a higher value of $start.</p>
<p>If the optional parameter $package is not given, it defaults to the calling package.</p>
<p>The effect is similar to what the Carp module does.</p>
<p>This module ships with an example &quot;skipme.pl&quot; that demonstrates how to use this method. See also &quot;EXAMPLES&quot;.</p> <h3>$backtrace-&gt;skipmysubs([$package])</h3>
<p>This method is like &quot;skipme&quot; except that it deletes calls <i>to</i> the package rather than calls <i>from</i> the package.</p>
<p>Before discarding those calls, &quot;skipme&quot; is called. This is because usually the topmost call in the stack is to Devel::Backtrace-&gt;new, which would not be catched by &quot;skipmysubs&quot; otherwise.</p>
<p>This means that skipmysubs usually deletes more lines than skipme would.</p>
<p>&quot;skipmysubs&quot; was added in Devel::Backtrace version 0.06.</p>
<p>See also &quot;EXAMPLES&quot; and the example &quot;skipme.pl&quot;.</p> <h3>$backtrace-&gt;<b>to_string()</b></h3>
<p>Returns a string that contains one line for each tracepoint. It will contain the information from &quot;Devel::Backtrace::Point&quot;'s <b>to_string()</b> method. To get more information, use the <b>to_long_string()</b> method.</p>
<p>Note that you don't have to call <b>to_string()</b> if you print a &quot;Devel::Backtrace&quot; object or otherwise treat it as a string, as the stringification operator is overloaded.</p>
<p>See &quot;EXAMPLES&quot;.</p> <h3>$backtrace-&gt;<b>to_long_string()</b></h3>
<p>Returns a very long string that contains several lines for each trace point. The result will contain every available bit of information. See &quot;to_long_string&quot; in Devel::Backtrace::Point for an example of what the result looks like.</p> <h2>EXAMPLES</h2>
<p>A sample stringification might look like this:</p>

<pre>    Devel::Backtrace::new called from MyPackage (foo.pl:30)
    MyPackage::test2 called from MyPackage (foo.pl:28)
    MyPackage::test1 called from main (foo.pl:18)
    main::bar called from main (foo.pl:6)
    main::foo called from main (foo.pl:13)
</pre>
<p>If MyPackage called skipme, the first two lines would be removed. If it called skipmysubs, the first three lines would be removed.</p>
<p>If you don't like the format, you can change it:</p>

<pre>    my $backtrace = Devel::Backtrace-&gt;new(-format =&gt; '%I. %s');
</pre>
<p>This would produce a stringification of the following form:</p>

<pre>    0. Devel::Backtrace::new
    1. MyPackage::test2
    2. MyPackage::test1
    3. main::bar
    4. main::foo
</pre> <h2>SEE ALSO</h2>
<p>Devel::StackTrace does mostly the same as this module. I'm afraid I hadn't noticed it until I uploaded this module.</p>
<p>Carp::Trace is a simpler module which gives you a backtrace in string form.</p>
<p>Devel::DollarAt comes with this distribution and is a nice application of this module. You can use it for debugging to get a backtrace out of $@.</p> <h2>AUTHOR</h2>
<p>Christoph Bussenius &lt;pepe@cpan.org&gt;</p>
<p>If you use this module, I'll be glad if you drop me a note. You should mention this module's name in the subject of your mails, in order to make sure they won't get lost in all the spam.</p> <h2>LICENSE</h2>
<p>This module is in the public domain.</p>
<p>If your country's law does not allow this module being in the public domain or does not include the concept of public domain, you may use the module under the same terms as perl itself.</p>
