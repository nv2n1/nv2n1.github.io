---
title: "Devel::DollarAt(3)"
name: "devel-dollarat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-dollarat/"
description: "Devel::DollarAt – Give magic abilities to $@"
---

<p>Devel::DollarAt – Give magic abilities to $@</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::DollarAt;
    eval "0/0";
    print $@, $@-&gt;backtrace;
    $@-&gt;redie;</code></pre><h2>DESCRIPTION</h2>
<p>Using eval {}, you may catch Perl exceptions almost like you do it with try {} in Java. However there are days when you miss some features of exceptions. The only thing you know about the error that occured is the string $@, which combines the error message and technical data like the line number.</p>
<p>The Devel::DollarAt module gives some functionality to the $@ scalar. Once you say &quot;use Devel::DollarAt&quot;, the module is active program-wide. If an exception occurs anywhere in any module, $@ will be globally set to an object of class Devel::DollarAt. Apart from performance, this shouldn't be a problem because $@ tries to be downwardly compatible to the normal $@. However using this package in CPAN modules or large software projects is discouraged.</p> <h2>DISCLAIMER</h2>
<p>Use this module only for debugging. Don't think of it as an exception framework for Perl or something like that. It just gives magic abilities to $@, that's all.</p> <h2>METHODS</h2>
<dl> 
<dt>backtrace</dt> 
<dd>Returns a Devel::Backtrace object, which lets you inspect the callers of the fatality.</dd> 
<dt>filename</dt> 
<dd>Returns the name of the file in which the error occured.</dd> 
<dt>inputhandle</dt> 
<dd>Returns the file handle which has most recently be read from at the time of the error.</dd> 
<dt>inputline</dt> 
<dd>Returns the line number of &quot;$@-&gt;inputhandle&quot; (which is $.) at the time of the error.</dd> 
<dt>line</dt> 
<dd>Returns the number of the line in which the error occured.</dd> 
<dt>redie</dt> 
<dd>Redispatches this exception to the next eval{}.</dd> 
<dt>redispatch_points</dt> 
<dd>Returns a list of objects with information about when this exception was redispatched. Each object has got the accessors &quot;package&quot;, &quot;filename&quot; and &quot;line&quot;. In string context, the objects will look like &quot;redispatched from FooPackage at file.pl:17\n&quot;.</dd> 
<dt>to_string</dt> 
<dd>Returns a string that looks quite like the normal $@, e. g. &quot;Illegal division by zero at foo.pl line 42, &lt;&gt; line 13.&quot; Devel::DollarAt overloads the &quot;&quot; (stringification) operator to this method.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A very simple (and pointless) way to use Devel::DollarAt is this oneliner:</p>

<pre>    perl -MDevel::DollarAt -e '0/0'
</pre>
<p>It bails out with &quot;Illegal division by zero at -e line 1.&quot; and an exit status of 1, just like it would have done if you hadn't supplied -MDevel::DollarAt. This is because the magically modified $@ variable gets stringified when perl prints it as exit reason. If you actually want to see the difference, use</p>

<pre>    perl -MDevel::DollarAt=frame -e '0/0'
</pre>
<p>This bails out with &quot;[[Illegal division by zero at -e line 1.]]&quot; so you can see that something has happened.</p> <h2>KNOWN PROBLEMS</h2>
<p>This module requires that no other code tampers with $SIG{__DIE__} or *CORE::GLOBAL::die.</p>
<p>A not widely known feature of Perl is that it can propagate $@. If you call <b>die()</b> without parameters or with an empty string or an undefined value, the error message will be &quot;Died&quot;. However, if $@ was set to some value before this, the previous error message will be used with &quot;\t...propagated&quot; appended:</p>

<pre>    perl -e '$@=&quot;7&quot;; die&quot;
    7       ...propagated at -e line 1.
</pre>
<p>Devel::DollarAt emulates this behaviour.</p>
<p>If you use the above example but leave out the double quotes, perl's behaviour is different as of version 5.8.8:</p>

<pre>    perl -e '$@=7; die'
    7 at -e line 1.
</pre>
<p>Devel::DollarAt does not emulate this behaviour:</p>

<pre>    perl -MDevel::DollarAt -e '$@=7; die'
    7       ...propagated at -e line 1.
</pre>
<p>If a previous $@ is propagated, inputhandle and inputline won't work. They won't be interpolated into the stringified $@, either.</p>
<p>If perl comes across syntax errors, $@ appears to be just a string as usual. Apparently $SIG{__DIE__} won't be called for syntax errors.</p> <h2>AUTHOR</h2>
<p>Christoph Bussenius &lt;pepe@cpan.org&gt;</p>
<p>If you use this module, I'll be glad if you drop me a note. You should mention this module's name in the subject of your mails, in order to make sure they won't get lost in all the spam.</p> <h2>LICENSE</h2>
<p>This module is in the public domain.</p>
<p>If your country's law does not allow this module being in the public domain or does not include the concept of public domain, you may use the module under the same terms as perl itself.</p>
