---
title: "Mail::SPF::Base(3)"
name: "mail-spf-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-base/"
description: "Mail::SPF::Base – Base class for Mail::SPF classes"
---

<p>Mail::SPF::Base – Base class for Mail::SPF classes</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>    use base 'Mail::SPF::Base';
    sub new {
        my ($class, @options) = @_;
        my $self = $class-&gt;SUPER::new(@options);
        ...
        return $self;
    }</code></pre><h2>DESCRIPTION</h2>
<p><b>Mail::SPF::Base</b> is a common base class for all <b>Mail::SPF</b> classes.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Base</i></dt> 
<dd>Creates a new object of the class on which the constructor was invoked. The provided options are stored as key/value pairs in the new object. <p>The &quot;new&quot; constructor may also be called on an object, in which case the object is cloned. Any options provided override those from the old object.</p> <p>There are no common options defined in <b>Mail::SPF::Base</b>.</p> </dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>class</b>: returns <i>string</i></dt> 
<dd>Returns the class name of the class or object on which it is invoked.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>make_accessor($name, </b><b>$readonly</b><b>)</b>: returns <i>code-ref</i></dt> 
<dd>Creates an accessor method in the class on which it is invoked. The accessor has the given name and accesses the object field of the same name. If $readonly is <b>true</b>, the accessor is made read-only.</dd>
</dl> <h3>Instance methods</h3>
<p>There are no common instance methods defined in <b>Mail::SPF::Base</b>.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
