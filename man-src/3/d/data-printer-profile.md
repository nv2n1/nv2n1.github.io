---
title: "Data::Printer::Profile(3)"
name: "data-printer-profile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-profile/"
description: "Data::Printer::Profile – customize your Data::Printer with code"
---

<p>Data::Printer::Profile – customize your Data::Printer with code</p> <h2>SYNOPSIS</h2>
<pre><code>    package Data::Printer::Profile::MyProfile;
    sub profile {
        return {
            show_tainted =&gt; 1,
            show_unicode =&gt; 0,
            array_max    =&gt; 30,
            # ...and so on...
        }
    }
    1;</code></pre><p>Then put in your '.dataprinter' file:</p><pre><code>    profile = MyProfile</code></pre><p>or load it at compile time:</p><pre><code>    use DDP profile =&gt; 'MyProfile';</code></pre><p>or anytime during execution:</p><pre><code>    p $some_data, profile =&gt; 'MyProfile';</code></pre><h2>DESCRIPTION</h2>
<p>Usually a &quot;.dataprinter&quot; file is enough to customize Data::Printer. But sometimes you want to use actual code to create special filters and rules, like a dynamic color scheme depending on terminal background or even the hour of the day, or a custom message that includes the hostname. Who knows!</p>
<p>Or maybe you just want to be able to upload your settings to CPAN and load them easily anywhere, as shown in the SYNOPSIS.</p>
<p>For all those cases, use a profile class!</p> <h3>Creating a profile class</h3>
<p>Simply create a module named &quot;Data::Printer::Profile::MyProfile&quot; (replacing, of course, &quot;MyProfile&quot; for the name of your profile).</p>
<p>That class doesn't have to inherit from &quot;Data::Printer::Profile&quot;, nor add Data::Printer as a dependency. All you have to do is implement a subroutine called profile() that returns a hash reference with all the options you want to use.</p> <h3>Load order</h3>
<p>Profiles are read first and expanded into their options. So if you have a profile called MyProfile with, for example:</p>

<pre>    show_tainted = 0
    show_lvalue  = 0
</pre>
<p>And your &quot;.dataprinter&quot; file contains something like:</p>

<pre>    profile     = MyProfile
    show_lvalue = 1
</pre>
<p>The specific 'show_lvalues = 1' will override the other setting in the profile and the final outcome will be as if your setup said:</p>

<pre>    show_tainted = 0
    show_lvalue  = 1
</pre>
<p>However, that is of course only true when the profile is loaded together with the other settings. If you set a profile later, for instance as an argument to p() or np(), then the profile will override any previous settings - though it will still be overridden by other inline arguments.</p> <h2>SEE ALSO</h2>
<p>Data::Printer Data::Printer::Filter</p>
