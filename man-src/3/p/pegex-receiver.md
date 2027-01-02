---
title: "Pegex::Receiver(3)"
name: "pegex-receiver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-receiver/"
description: "Pegex::Receiver – Base Class for All Pegex Receivers"
---

<p>Pegex::Receiver – Base Class for All Pegex Receivers</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyReceiver;
    use base 'Pegex::Receiver';
    # Handle data for a specific rule
    sub got_somerulename {
        my ($self, $got) = @_;
        # ... process ...
        return $result;
    }
    # Handle data for any other rule
    sub gotrule {
        my ($self, $got) = @_;
        return $result;
    }
    # Pre-process
    sub initial { ... }
    # Post-process
    sub final {
        ...;
        return $final_result;
    }</code></pre><h2>DESCRIPTION</h2>
<p>In Pegex, a <b>receiver</b> is the class object that a <b>parser</b> passes captured data to when a <b>rule</b> in a <b>grammar</b> matches a part of an <b>input</b> stream. A receiver provides <b>action methods</b> to turn parsed data into what the parser is intended to do.</p>
<p>This is the base class of all Pegex receiver classes.</p>
<p>It doesn't do much of anything, which is the correct thing to do. If you use this class as your receiver if won't do any extra work. See Pegex::Tree for a receiver base class that will help organize your matches by default.</p> <h3>How A Receiver Works</h3>
<p>A Pegex grammar is made up of <b>named-rules</b>, <b>regexes</b>, and <b>groups</b>. When a <b>regex</b> matches, the parser makes array of its capture strings. When a <b>group</b> matches, the parser makes an array of all the submatch arrays. In this way a <b>parse tree</b> forms.</p>
<p>When a <b>named-rule</b> matches, an action method is called in the receiver class. The method is passed the current <b>parse tree</b> and returns what parser will consider the new parse tree.</p>
<p>This makes for a very elegant and understandable API.</p> <h2>API</h2>
<p>This section documents the methods that you can include in receiver subclass.</p>
<dl> 
<dt>&quot;got_$rulename($got)&quot;</dt> 
<dd>An action method for a specific, named rule.  <pre>    sub got_rule42 {
        my ($self, $got) = @_;
        ...
        return $result;
    }
    </pre> <p>The $got value that is passed in is the current value of the parse tree. What gets returned is whatever you want to new value to be.</p> </dd> 
<dt>&quot;gotrule($got)&quot;</dt> 
<dd>The action method for a named rule that does not have a specific action method.</dd> 
<dt>&quot;initial()&quot;</dt> 
<dd>Called at the beginning of a parse operation, before the parsing begins.</dd> 
<dt>&quot;final($got)&quot;</dt> 
<dd>Called at the end of a parse operation. Whatever this action returns, will be the result of the parse.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;parser&quot;</dt> 
<dd>An attribute containing the parser object that is currently running. This can be very useful to introspect what is happening, and possibly modify the grammar on the fly. (Experts only!)</dd> 
<dt>&quot;flatten($array)&quot;</dt> 
<dd>A utility method that can turn an array of arrays into a single array. For example:  <pre>    $self-&gt;flatten([1, [2, [3, 4], 5], 6]);
    # produces [1, 2, 3, 4, 5, 6]
    </pre> <p>Hashes are left unchanged. The array is modified in place, but is also the return value.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
