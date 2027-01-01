---
title: "Razor2::Errorhandler(3)"
name: "razor2-errorhandler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-razor2-errorhandler/"
description: "Razor::Errorhandler – Error handling mechanism for Razor."
---

<p>Razor::Errorhandler – Error handling mechanism for Razor.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Razor::Errorhandler;
    @ISA = qw(Razor::Errorhandler);
    sub alive { 
        ..
        ..
        return 
        $self-&gt;error ("Awake, awake! Ring the alarum bell. \
                       Murther and treason!", $dagger) 
            if $self-&gt;murdered($king);
    }
    package main; 
    use Foo;
    my $foo = new Foo;
    $foo-&gt;alive($king) or print $foo-&gt;errstr(); 
    # prints "Awake, awake! ... "</code></pre><h2>DESCRIPTION</h2>
<p>Razor::Errorhandler encapsulates the error handling mechanism used by the modules in Razor bundle. Razor::Errorhandler doesn't have a constructor and is meant to be inherited. The derived modules use its two methods, <b>error()</b> and <b>errstr()</b>, to communicate error messages to the caller.</p>
<p>When a method of the derived module fails, it calls $self-&gt;<b>error()</b> and returns to the caller. The error message passed to <b>error()</b> is made available to the caller through the <b>errstr()</b> accessor. <b>error()</b> also accepts a list of sensitive data that it wipes out (undef'es) before returning.</p>
<p>The caller should <b>never</b> call <b>errstr()</b> to check for errors. <b>errstr()</b> should be called only when a method indicates (usually through an undef return value) that an error has occured. This is because <b>errstr()</b> is never overwritten and will always contain a value after the occurance of first error.</p> <h2>METHODS</h2>
<dl> 
<dt><b>error($mesage, ($wipeme, </b><b>$wipemetoo</b><b>))</b></dt> 
<dd>The first argument to <b>error()</b> is $message which is placed in $self-&gt;{errstr} and the remaining arguments are interpretted as variables containing sensitive data that are wiped out from the memory. <b>error()</b> always returns undef.</dd> 
<dt><b>errstr()</b></dt> 
<dd><b>errstr()</b> is an accessor method for $self-&gt;{errstr}.</dd>
</dl> <h2>AUTHOR</h2>
<p>Vipul Ved Prakash, &lt;mail@vipul.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>Razor::Client</b>(3)</p>
