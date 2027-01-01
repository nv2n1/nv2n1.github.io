---
title: "Perl::Critic::Policy::ErrorHandling::RequireCheckingReturnValueOfEval(3)"
name: "perl-critic-policy-errorhandling-requirecheckingreturnvalueofeval"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-errorhandling-requirecheckingreturnvalueofeval/"
description: "Perl::Critic::Policy::ErrorHandling::RequireCheckingReturnValueOfEval – You can't depend upon the value of \"$@\"/\"$EVAL_ERROR\" to tell whether an \"eval\" failed."
---

<p>Perl::Critic::Policy::ErrorHandling::RequireCheckingReturnValueOfEval – You can't depend upon the value of &quot;$@&quot;/&quot;$EVAL_ERROR&quot; to tell whether an &quot;eval&quot; failed.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>A common idiom in perl for dealing with possible errors is to use &quot;eval&quot; followed by a check of $@/$EVAL_ERROR:</p>

<pre>    eval {
        ...
    };
    if ($EVAL_ERROR) {
        ...
    }
</pre>
<p>There's a problem with this: the value of $EVAL_ERROR can change between the end of the &quot;eval&quot; and the &quot;if&quot; statement. The issue is object destructors:</p>

<pre>    package Foo;
    ...
    sub DESTROY {
        ...
        eval { ... };
        ...
    }
    package main;
    eval {
        my $foo = Foo-&gt;new();
        ...
    };
    if ($EVAL_ERROR) {
        ...
    }
</pre>
<p>Assuming there are no other references to $foo created, when the &quot;eval&quot; block in &quot;main&quot; is exited, Foo::DESTROY() will be invoked, regardless of whether the &quot;eval&quot; finished normally or not. If the &quot;eval&quot; in &quot;main&quot; fails, but the &quot;eval&quot; in Foo::DESTROY() succeeds, then $EVAL_ERROR will be empty by the time that the &quot;if&quot; is executed. Additional issues arise if you depend upon the exact contents of $EVAL_ERROR and both &quot;eval&quot;s fail, because the messages from both will be concatenated.</p>
<p>Even if there isn't an &quot;eval&quot; directly in the DESTROY() method code, it may invoke code that does use &quot;eval&quot; or otherwise affects $EVAL_ERROR.</p>
<p>The solution is to ensure that, upon normal exit, an &quot;eval&quot; returns a true value and to test that value:</p>

<pre>    # Constructors are no problem.
    my $object = eval { Class-&gt;new() };
    # To cover the possibility that an operation may correctly return a
    # false value, end the block with &quot;1&quot;:
    if ( eval { something(); 1 } ) {
        ...
    }
    eval {
        ...
        1;
    }
        or do {
            # Error handling here
        };
</pre>
<p>Unfortunately, you can't use the &quot;defined&quot; function to test the result; &quot;eval&quot; returns an empty string on failure.</p>
<p>Various modules have been written to take some of the pain out of properly localizing and checking $@/$EVAL_ERROR. For example:</p>

<pre>    use Try::Tiny;
    try {
        ...
    } catch {
        # Error handling here;
        # The exception is in $_/$ARG, not $@/$EVAL_ERROR.
    };  # Note semicolon.
</pre>
<p>&quot;But we don't use <b>DESTROY()</b> anywhere in our code!&quot; you say. That may be the case, but do any of the third-party modules you use have them? What about any you may use in the future or updated versions of the ones you already use?</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>For a nice, easy, non-magical way of properly handling exceptions, see Try::Tiny.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2023 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
