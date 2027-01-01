---
title: "PAR::Packer::Troubleshooting(3)"
name: "par-packer-troubleshooting"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-packer-troubleshooting/"
description: "PAR::Packer::Troubleshooting – Common Problems Packing Scripts with pp"
---

<p>PAR::Packer::Troubleshooting – Common Problems Packing Scripts with pp</p> <h2>SYNOPSIS</h2>
<pre><code>Explain some common problems and remedies when packing scripts with pp.</code></pre><h2>DESCRIPTION</h2> <h3>Missing modules</h3>
<p>When you run the packed executable, it aborts with a message similar to</p>

<pre>    Can't locate Foo/Bar.pm in @INC (you may need to install the Foo::Bar module) 
      (@INC contains: ...) at script/pp5yBDq.pl line 1.
    BEGIN failed--compilation aborted at script/pp5yBDq.pl line 1.
</pre>
<p>Your script &quot;require&quot;s module &quot;Foo::Bar&quot; (perhaps indirectly from another module), but <i>pp</i> did not pack it into the executable. <i>pp</i> uses Module::ScanDeps to recursively scan your script for &quot;require&quot;ed modules. Sometimes this scan is incomplete due to the many ways Perl allows you to express your desire to load a module.</p>
<p>Try to pack with options <b>--compile</b> or <b>--execute</b> to resolve the problem. If this fails, explicitly add the indicated module with option <b>-M</b>, i.e.</p>

<pre>    % pp -M Foo::Bar ...
</pre>
<p>You may have to repeat adding modules, the wildcard variants of <b>-M</b> may come in handy here.</p> <h3>Missing native DLLs</h3>
<p>The packed executable runs fine on the machine where it was generated, but aborts with a message similar to the following when run on another machine (that may not have Perl installed)</p>

<pre>    Can't load 'C:\Users\myuser\AppData\Local\Temp\3\par-74686f6b65\temp-1772\inc\lib/auto/Net/SSLeay/SSLeay.dll' for module Net::SSLeay:
      load_file:The specified module could not be found at &lt;embedded&gt;/DynaLoader.pm line 206. at &lt;embedded&gt;/PAR/Heavy.pm line 95.
</pre>
<p>Here the DLL part (<i>.../auto/Net/SSLeay/SSLeay.dll</i>) of an XS module (Net::SSLeay) <b>has</b> been packed, but it's linked against a native DLL that has <b>not</b> been packed. The native DLL is obviously present on the machine used to pack, but not on the other machine. Note that <i>pp</i> (or rather Module::ScanDeps) does <b>not</b> detect such a non-Perl dependency and hence won't pack the native DLL, you would have to add it by hand (using option <b>--link</b>).</p>
<p><b>TL;DR</b> Use <i>pp_autolink</i> from &quot;App::PP::Autolink&quot; to automate packing in native DLLs and be done with it or read on for the gory details.</p>
<p>Inspecting <i>.../auto/Net/SSLeay/SSLeay.dll</i> (using tools like <i>objdump</i>) shows that it's linked against native DLLs <i>libssl*.dll</i> and <i>libcrypto*.dll</i>. These DLLs come from <i>OpenSSL</i>. Note the wildcards in the above filenames, they stand for version numbers. Once you have the exact filenames, you can add theses DLLs to the <i>pp</i> command line with &quot;--link ...&quot;. But we're not done: <i>libcrypto*.dll</i> is typically linked against <i>libz*.dll</i>, so you have to &quot;--link ...&quot; that one, too. Note that this example uses the Windows specific suffix &quot;.dll&quot;, but the problem also exists on Linux or macOS.</p> <h3>&quot;Attempt to reload ... aborted. Compilation failed in require ...&quot;</h3>
<p>There are several scenarios where &quot;Attempt to reload ...&quot; can be emitted: it's just an indication that a previous &quot;require&quot; of <i>something</i> failed, but this error was suppressed, and then <i>something</i> was &quot;require&quot;d again. The original error would have told us the actual reason, but it's gone.</p>
<p>Here's an example, <i>foo.pl</i>.</p>

<pre>    use strict;
    use warnings;
    use feature qw( say state );
    eval {
        say &quot;first Foo&quot;;
        require Foo;
    };
    #say &quot;require failed: $@&quot; if $@;   # &lt;---
    say &quot;Text::ParseWords ...&quot;;
    require Text::ParseWords;
    say &quot;second Foo&quot;;
    require Foo;
</pre>
<p>Now run</p>

<pre>    % echo &quot;use Bar; 1;&quot; &gt; Foo.pm
    % echo &quot;use Quux; 1;&quot; &gt; Bar.pm
    % perl -I. foo.pl
    first Foo
    Text::ParseWords ...
    second Foo
    Attempt to reload Foo.pm aborted.
    Compilation failed in require at foo.pl line 28.
</pre>
<p>Uncomment the line with the arrow to see the actual reason: &quot;Can't locate Quux.pm in @INC ... at Bar.pm line 1.&quot;, i.e. <i>Quux.pm</i> is missing. Note that the original error message doesn't mention &quot;Quux.pm&quot;.</p>
<p>Now try this:</p>

<pre>    % echo &quot;{&quot; &gt; Quux.pm        # yes, that's a syntax error
    % perl -I. foo.pl 
    first Foo
    Text::ParseWords ...
    second Foo
    Attempt to reload Foo.pm aborted.
    Compilation failed in require at foo.pl line 28.
</pre>
<p>Same output as above. Again, uncomment the line with the arrow to see the actual reason: &quot;Missing right curly or square bracket at Quux.pm line 1 ... syntax error at Quux.pm line 1, at EOF&quot;. So <i>Quux.pm</i> exists, but could not be loaded due to a syntax error. There are other reason why loading a module might fail, e.g. &quot;Missing native DLLs&quot;.</p>
<p>Here's a recipe to narrow down the problem. Add the following <b>before the first Perl statement</b> of <i>foo.pl</i>:</p>

<pre>    BEGIN {
        my $required;
        unshift @INC, sub {
            (undef, $required) = @_;
            my (undef, $filename, $line) = caller();
            print STDERR &quot;require $required from ${filename}:${line}\n&quot;;
            return;
        };
        push @INC, sub { print STDERR &quot;MISSING $required\n&quot;; return; };
    }
</pre>
<p>This logs any attempt to &quot;require&quot; <i>something</i> including the call site. It can't record whether the &quot;require&quot; succeeded nor the error in case it failed. But if the failure is simply a missing module, it will print &quot;MISSING <i>something</i>&quot;.</p>
<p>Now try the two variants above again. Here's the &quot;missing module&quot; case (showing only &quot;stderr&quot;):</p>

<pre>    require strict.pm from foo.pl:14
    require warnings.pm from foo.pl:15
    require feature.pm from foo.pl:16
    require Foo.pm from foo.pl:22
    require Bar.pm from Foo.pm:1
    require Quux.pm from Bar.pm:1
    MISSING Quux.pm
    require Text/ParseWords.pm from foo.pl:27
    require Exporter.pm from /usr/lib/x86_64-linux-gnu/perl-base/Text/ParseWords.pm:8
    Attempt to reload Foo.pm aborted.
    Compilation failed in require at foo.pl line 28.
</pre>
<p>and the &quot;failing to load&quot; case:</p>

<pre>    require strict.pm from foo.pl:14
    require warnings.pm from foo.pl:15
    require feature.pm from foo.pl:16
    require Foo.pm from foo.pl:22
    require Bar.pm from Foo.pm:1
    require Quux.pm from Bar.pm:1
    require Text/ParseWords.pm from foo.pl:27
    require Exporter.pm from /usr/lib/x86_64-linux-gnu/perl-base/Text/ParseWords.pm:8
    Attempt to reload Foo.pm aborted.
    Compilation failed in require at foo.pl line 28.
</pre>
<p>So the strategy to find the cause for &quot;Attempt to reload <i>something</i>&quot; is:</p>
<ul> <li>Find the first occurence of &quot;require&gt; <i>something</i>&quot; in the ouput.</li> <li>Walk down the &quot;call chain&quot; of nested &quot;require&quot;s while staying &quot;below&quot; <i>something</i>. The culprit is typically the last module mentioned on a &quot;require ... from ...&quot; line.</li> <li>If the next line is &quot;MISSING <i>something</i>&quot; then it's a case of &quot;Missing modules&quot; with <i>something</i> the culprit. Otherwise it's a failure to load <i>something</i>, probably &quot;Missing native DLLs&quot;.</li>
</ul>
<p>In the above example the &quot;call chain&quot; is</p>

<pre>  foo.pl -&gt; Foo.pm -&gt; Bar.pm -&gt; Quux.pm
</pre>
<p>(<i>Text/ParseWords.pm</i> is &quot;require&quot;d from <i>foo.pl</i>, hence &quot;above&quot; <i>Foo.pm</i>). This would implicate <i>Quux.pm</i>. Note that the &quot;call chain&quot; doesn't have to look regular like above, that's only the case if all &quot;require&quot;s stem from &quot;use&quot; statements that are executed at <b>compile</b> time. The picture may be skewed if <b>runtime</b> &quot;require&quot; statement are used.</p> <h2>SEE ALSO</h2>
<p>pp, App::PP::Autolink, PAR, PAR::Packer</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025 by Roderich Schupp &lt;roderich.schupp@gmail.com&gt;.</p>
<p>This document is free documentation; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
