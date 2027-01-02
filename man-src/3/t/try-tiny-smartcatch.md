---
title: "Try::Tiny::SmartCatch(3)"
name: "try-tiny-smartcatch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-try-tiny-smartcatch/"
description: "Try::Tiny::SmartCatch – lightweight Perl module for powerful exceptions handling"
---

<p>Try::Tiny::SmartCatch – lightweight Perl module for powerful exceptions handling</p> <h2>VERSION</h2>
<p>Version 0.5</p> <h2>SYNOPSIS</h2>
<pre><code>    use Try::Tiny::SmartCatch;
    try sub {}, # at least one try block
    catch_when 'ExceptionName' =&gt; sub {}, # zero or more catch_when blocks
    catch_when 'exception message' =&gt; sub {},
    catch_when qr/exception  message regexp/ =&gt; sub {},
    catch_default sub {}, # zero or one catch_default block
    then sub {}, # if no exception is raised, execute then block
    finally sub {}; #zero or more finally blocks
    
    use Try::Tiny::SmartCatch qw/throw/; # import only throw
    # You can import also all function at once:
    # use Try::Tiny::SmartCatch qw/:all/;
    throw('some exception');
    throw(SomeException-&gt;new ('message'));</code></pre><h2>DESCRIPTION</h2>
<p>Goals are mostly the same as Try::Tiny module, but there are few changes to it's specification. Main difference is possibility to catch just some kinds of exceptions in place of catching everything. Another one is slightly changed syntax.</p>
<p>When raised exception is an object, Try::Tiny::SmartCatch will test for exception type (using &quot;UNIVERSAL::isa&quot;). When raised exception is just a text message (like: &quot;die ('message')&quot;), there can be specified part of message to test for.</p>
<p>There are also explicit &quot;sub&quot; blocks. In opposite to &quot;Try::Tiny&quot;, every block in &quot;Try::Tiny::SmartCatch&quot;: &quot;try&quot;, &quot;catch_when&quot;, &quot;catch_default&quot;, &quot;then&quot; and &quot;finally&quot; must have explicit subroutines specified. Thanks to trick with function prototype, calling &quot;Try::Tiny::try&quot; or &quot;Try::Tiny::catch&quot; creates implicit subroutines:</p>

<pre>    sub test_function {
        try {
            # yes, here is implicit subroutine!
            # return statement here exits just from try block,
            # not from test_function!
            return 1;
        };
    
        say 'Hello!';
    }
    
    test_function();
</pre>
<p>Above snippet produces us text on STDOUT: &quot;Hello!&quot;</p>
<p>But more obvious would be no output... (by &quot;return&quot; statement). This is because of implicit subroutine created with braces: &quot;{}&quot; after &quot;try&quot;, <br/> &quot;catch&quot; or &quot;finally&quot; from &quot;Try::Tiny&quot;. &quot;Try::Tiny::SmartCatch&quot; is more explicit - you must always use &quot;sub&quot; when defining blocks (look at [Syntax](#Syntax) above).</p>
<p>An exception object or message is passed to defined blocks in two ways: * in $_ variable * as function arguments, so through @_ array.</p>
<p>Try::Tiny::SmartCatch defines also &quot;throw&quot; function (not imported by default). Currently it is an alias for &quot;die&quot;, but is more explicit then &quot;die&quot; :)</p>
<p>It can be imported separately:</p>

<pre>    use Try::Tiny::SmartCatch qw/throw/;
</pre>
<p>Or with rest of functions:</p>

<pre>    use Try::Tiny::SmartCatch qw/:all/;
</pre> <h2>EXPORT</h2>
<p>By default exported are functions:</p>
<dl> 
<dt>try</dt> 
 
<dt>catch_when</dt> 
 
<dt>catch_default</dt> 
 
<dt>then</dt> 
 
<dt>finally</dt> 

</dl>
<p>You can also explicit import &quot;throw&quot; function:</p>

<pre>    use Try::Tiny::SmartCatch qw/throw/;
</pre>
<p>Or all functions at all:</p>

<pre>    use Try::Tiny::SmartCatch qw/:all/;
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>try($;@)</h3>
<p>Works like Try::Tiny &quot;try&quot; subroutine, here is nothing to add :)</p>
<p>The only difference is that here must be given evident sub reference, not anonymous block:</p>

<pre>    try sub {
        # some code
    };
</pre> <h3>catch_when($$;@)</h3>
<p>Intended to be used in the second argument position of &quot;try&quot;.</p>
<p>Works similarly to Try::Tiny &quot;catch&quot; subroutine, but have a little different syntax:</p>

<pre>    try sub {
        # some code
    },
    catch_when 'Exception1' =&gt; sub {
        # catch only Exception1 exception
    },
    catch_when ['Exception1', 'Exception2'] =&gt; sub {
        # catch Exception2 or Exception3 exceptions
    };
</pre>
<p>If raised exception is a blessed reference (or object), &quot;Exception1&quot; means that exception class has to be or inherits from &quot;Exception1&quot; class. In other case, it search for given string in exception message (using &quot;index&quot; function or regular expressions - depending on type of given operator). For example:</p>

<pre>    try sub {
        throw('some exception message');
    },
    catch_when 'exception' =&gt; sub {
        say 'exception caught!';
    };
</pre>
<p>Other case:</p>

<pre>    try sub {
        throw('some exception3 message');
    },
    catch_when qr/exception\d/ =&gt; sub {
        say 'exception caught!';
    };
</pre>
<p>Or:</p>

<pre>    try sub {
        # ValueError extends RuntimeError
        throw(ValueError-&gt;new ('Some error message'));
    },
    catch_when 'RuntimeError' =&gt; sub {
        say 'RuntimeError exception caught!';
    };
</pre> <h3>catch_default($;@)</h3>
<p>Works exactly like Try::Tiny &quot;catch&quot; function (OK, there is difference: need to specify evident sub block instead of anonymous block):</p>

<pre>    try sub {
        # some code
    },
    catch_default sub {
        say 'caught every exception';
    };
</pre> <h3>then($;@)</h3>
<p>&quot;then&quot; block is executed after &quot;try&quot; clause, if none of &quot;catch_when&quot; or &quot;catch_default&quot; blocks was executed (it means, if no exception occured). It's executed before &quot;finally&quot; blocks.</p>

<pre>    try sub {
        # some code
    },
    catch_when 'MyException' =&gt; sub {
        say 'caught MyException exception';
    },
    then sub {
        say 'No exception was raised';
    },
    finally sub {
        say 'executed always';
    };
</pre> <h3>finally($;@)</h3>
<p>Works exactly like Try::Tiny &quot;finally&quot; function (OK, again, explicit sub instead of implicit):</p>

<pre>    try sub {
        # some code
    },
    finally sub {
        say 'executed always';
    };
</pre> <h3>throw</h3>
<p>Currently it's an alias to &quot;die&quot; function, but &quot;throw&quot; is more obvious then &quot;die&quot; when working with exceptions :)</p>
<p>In future it also can do more then just call &quot;die&quot;.</p>
<p>It's not exported by default (see: &quot;EXPORT&quot;)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;https://github.com/mysz/try-tiny-smartcatch&gt;</dt> 
<dd>Try::Tiny::SmartCatch home.</dd> 
<dt>Try::Tiny</dt> 
<dd>Minimal try/catch with proper localization of $@, base of Try::Tiny::SmartCatch</dd> 
<dt>TryCatch</dt> 
<dd>First class try catch semantics for Perl, without source filters.</dd>
</dl> <h2>AUTHOR</h2>
<p>Marcin Sztolcman, &quot;&lt;marcin at urzenia.net&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://github.com/mysz/try-tiny-smartcatch/issues&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Try::Tiny::SmartCatch
</pre>
<p>You can also look for information at:</p>
<ul> <li>Try::Tiny::SmartCatch home &amp; source code <p>&lt;http://github.com/mysz/try-tiny-smartcatch&gt;</p> </li> <li>Issue tracker (report bugs here) <p>&lt;http://github.com/mysz/try-tiny-smartcatch/issues&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Try-Tiny-SmartCatch/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<dl> 
<dt>Yuval Kogman</dt> 
<dd>for his Try::Tiny module</dd> 
<dt>mst - Matt S Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</dt> 
<dd>for good package name and few great features</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<pre>    Copyright (c) 2012-2013 Marcin Sztolcman. All rights reserved.
    Base code is borrowed from Yuval Kogman L&lt;Try::Tiny&gt; module,
    released under MIT License.
    This program is free software; you can redistribute
    it and/or modify it under the terms of the MIT license.
</pre>
