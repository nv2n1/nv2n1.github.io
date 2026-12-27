---
title: "core(3)"
name: "core"
section: "3"
letter: "c"
url: "/docs/linux/man/3-core/"
description: "CORE – Namespace for Perl's core routines"
---

<p>CORE – Namespace for Perl's core routines</p> <h2>SYNOPSIS</h2>
<pre><code>    BEGIN {
        *CORE::GLOBAL::hex = sub { 1; };
    }
    print hex("0x50"),"\n";                     # prints 1
    print CORE::hex("0x50"),"\n";               # prints 80
    CORE::say "yes";                            # prints yes
    BEGIN { *shove = \&amp;CORE::push; }
    shove @array, 1,2,3;                        # pushes on to @array</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;CORE&quot; namespace gives access to the original built-in functions of Perl. The &quot;CORE&quot; package is built into Perl, and therefore you do not need to use or require a hypothetical &quot;CORE&quot; module prior to accessing routines in this namespace.</p>
<p>A list of the built-in functions in Perl can be found in perlfunc.</p>
<p>For all Perl keywords, a &quot;CORE::&quot; prefix will force the built-in function to be used, even if it has been overridden or would normally require the feature pragma. Despite appearances, this has nothing to do with the CORE package, but is part of Perl's syntax.</p>
<p>For many Perl functions, the CORE package contains real subroutines. This feature is new in Perl 5.16. You can take references to these and make aliases. However, some can only be called as barewords; i.e., you cannot use ampersand syntax (&amp;foo) or call them through references. See the &quot;shove&quot; example above. These subroutines exist for all keywords except the following:</p>
<p>&quot;__DATA__&quot;, &quot;__END__&quot;, &quot;and&quot;, &quot;cmp&quot;, &quot;default&quot;, &quot;do&quot;, &quot;dump&quot;, &quot;else&quot;, &quot;elsif&quot;, &quot;eq&quot;, &quot;eval&quot;, &quot;for&quot;, &quot;foreach&quot;, &quot;format&quot;, &quot;ge&quot;, &quot;given&quot;, &quot;goto&quot;, &quot;grep&quot;, &quot;gt&quot;, &quot;if&quot;, &quot;last&quot;, &quot;le&quot;, &quot;local&quot;, &quot;lt&quot;, &quot;m&quot;, &quot;map&quot;, &quot;my&quot;, &quot;ne&quot;, &quot;next&quot;, &quot;no&quot;, &quot;or&quot;, &quot;our&quot;, &quot;package&quot;, &quot;print&quot;, &quot;printf&quot;, &quot;q&quot;, &quot;qq&quot;, &quot;qr&quot;, &quot;qw&quot;, &quot;qx&quot;, &quot;redo&quot;, &quot;require&quot;, &quot;return&quot;, &quot;s&quot;, &quot;say&quot;, &quot;sort&quot;, &quot;state&quot;, &quot;sub&quot;, &quot;tr&quot;, &quot;unless&quot;, &quot;until&quot;, &quot;use&quot;, &quot;when&quot;, &quot;while&quot;, &quot;x&quot;, &quot;xor&quot;, &quot;y&quot;</p>
<p>Calling with ampersand syntax and through references does not work for the following functions, as they have special syntax that cannot always be translated into a simple list (e.g., &quot;eof&quot; vs eof()):</p>
<p>&quot;chomp&quot;, &quot;chop&quot;, &quot;defined&quot;, &quot;delete&quot;, &quot;eof&quot;, &quot;exec&quot;, &quot;exists&quot;, &quot;lstat&quot;, &quot;split&quot;, &quot;stat&quot;, &quot;system&quot;, &quot;truncate&quot;, &quot;unlink&quot;</p> <h2>OVERRIDING CORE FUNCTIONS</h2>
<p>To override a Perl built-in routine with your own version, you need to import it at compile-time. This can be conveniently achieved with the &quot;subs&quot; pragma. This will affect only the package in which you've imported the said subroutine:</p>

<pre>    use subs 'chdir';
    sub chdir { ... }
    chdir $somewhere;
</pre>
<p>To override a built-in globally (that is, in all namespaces), you need to import your function into the &quot;CORE::GLOBAL&quot; pseudo-namespace at compile time:</p>

<pre>    BEGIN {
        *CORE::GLOBAL::hex = sub {
            # ... your code here
        };
    }
</pre>
<p>The new routine will be called whenever a built-in function is called without a qualifying package:</p>

<pre>    print hex(&quot;0x50&quot;),&quot;\n&quot;;                     # prints 1
</pre>
<p>In both cases, if you want access to the original, unaltered routine, use the &quot;CORE::&quot; prefix:</p>

<pre>    print CORE::hex(&quot;0x50&quot;),&quot;\n&quot;;               # prints 80
</pre> <h2>AUTHOR</h2>
<p>This documentation provided by Tels &lt;nospam-abuse@bloodgate.com&gt; 2007.</p> <h2>SEE ALSO</h2>
<p>perlsub, perlfunc.</p>
