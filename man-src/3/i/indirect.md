---
title: "indirect(3)"
name: "indirect"
section: "3"
letter: "i"
url: "/docs/linux/man/3-indirect/"
description: "indirect – Lexically warn about using the indirect method call syntax."
---

<p>indirect – Lexically warn about using the indirect method call syntax.</p> <h2>VERSION</h2>
<p>Version 0.39</p> <h2>SYNOPSIS</h2>
<p>In a script :</p><pre><code>    no indirect;               # lexically enables the pragma
    my $x = new Apple 1, 2, 3; # warns
    {
     use indirect;     # lexically disables the pragma
     my $y = new Pear; # legit, does not warn
     {
      # lexically specify an hook called for each indirect construct
      no indirect hook =&gt; sub {
       die "You really wanted $_[0]\-&gt;$_[1] at $_[2]:$_[3]"
      };
      my $z = new Pineapple 'fresh'; # croaks 'You really wanted...'
     }
    }
    try { ... }; # warns if try() hasn't been declared in this package
    no indirect 'fatal';     # or ':fatal', 'FATAL', ':Fatal' ...
    if (defied $foo) { ... } # croaks, note the typo</code></pre><p>Global uses :</p><pre><code>    # Globally enable the pragma from the command-line
    perl -M-indirect=global -e 'my $x = new Banana;' # warns
    # Globally enforce the pragma each time perl is executed
    export PERL5OPT="-M-indirect=global,fatal"
    perl -e 'my $y = new Coconut;' # croaks</code></pre><h2>DESCRIPTION</h2>
<p>When enabled, this pragma warns about indirect method calls that are present in your code.</p>
<p>The indirect syntax is now considered harmful, since its parsing has many quirks and its use is error prone : when the subroutine &quot;foo&quot; has not been declared in the current package, &quot;foo $x&quot; actually compiles to &quot;$x-&gt;foo&quot;, and &quot;foo { key =&gt; 1 }&quot; to &quot;'key'-&gt;foo(1)&quot;. Please refer to the &quot;REFERENCES&quot; section for a more complete list of reasons for avoiding this construct.</p>
<p>This pragma currently does not warn for core functions (&quot;print&quot;, &quot;say&quot;, &quot;exec&quot; or &quot;system&quot;). This may change in the future, or may be added as optional features that would be enabled by passing options to &quot;unimport&quot;.</p>
<p>This module is <b>not</b> a source filter.</p> <h2>METHODS</h2> <h3>&quot;unimport&quot;</h3>
<pre>    no indirect;
    no indirect 'fatal';
    no indirect hook =&gt; sub { my ($obj, $name, $file, $line) = @_; ... };
    no indirect 'global';
    no indirect 'global, 'fatal';
    no indirect 'global', hook =&gt; sub { ... };
</pre>
<p>Magically called when &quot;no indirect @opts&quot; is encountered. Turns the module on. The policy to apply depends on what is first found in @opts :</p>
<ul> <li>If it is a string that matches &quot;/^:?fatal$/i&quot;, the compilation will croak when the first indirect method call is found. <p>This option is mutually exclusive with the 'hook' option.</p> </li> <li>If the key/value pair &quot;hook =&gt; $hook&quot; comes first, $hook will be called for each error with a string representation of the object as $_[0], the method name as $_[1], the current file as $_[2] and the line number as $_[3]. If and only if the object is actually a block, $_[0] is assured to start by '{'. <p>This option is mutually exclusive with the 'fatal' option.</p> </li> <li>If none of &quot;fatal&quot; and &quot;hook&quot; are specified, a warning will be emitted for each indirect method call.</li> <li>If @opts contains a string that matches &quot;/^:?global$/i&quot;, the pragma will be globally enabled for <b>all</b> code compiled after the current &quot;no indirect&quot; statement, except for code that is in the lexical scope of &quot;use indirect&quot;. This option may come indifferently before or after the &quot;fatal&quot; or &quot;hook&quot; options, in the case they are also passed to &quot;unimport&quot;. <p>The global policy applied is the one resulting of the &quot;fatal&quot; or &quot;hook&quot; options, thus defaults to a warning when none of those are specified :</p>  <pre>    no indirect 'global';                # warn for any indirect call
    no indirect qw&lt;global fatal&gt;;        # die on any indirect call
    no indirect 'global', hook =&gt; \&amp;hook # custom global action
    </pre> <p>Note that if another policy is installed by a &quot;no indirect&quot; statement further in the code, it will overrule the global policy :</p>  <pre>    no indirect 'global';  # warn globally
    {
     no indirect 'fatal';  # throw exceptions for this lexical scope
     ...
     require Some::Module; # the global policy will apply for the
                           # compilation phase of this module
    }
    </pre> </li>
</ul> <h3>&quot;import&quot;</h3>
<pre>    use indirect;
</pre>
<p>Magically called at each &quot;use indirect&quot;. Turns the module off.</p>
<p>As explained in &quot;unimport&quot;'s description, an &quot;use indirect&quot; statement will lexically override a global policy previously installed by &quot;no indirect 'global', ...&quot; (if there's one).</p> <h2>FUNCTIONS</h2> <h3>&quot;msg&quot;</h3>
<pre>    my $msg = msg($object, $method, $file, $line);
</pre>
<p>Returns the default error message that &quot;indirect&quot; generates when an indirect method call is reported.</p> <h2>CONSTANTS</h2> <h3>&quot;I_THREADSAFE&quot;</h3>
<p>True iff the module could have been built with thread-safety features enabled.</p> <h3>&quot;I_FORKSAFE&quot;</h3>
<p>True iff this module could have been built with fork-safety features enabled. This will always be true except on Windows where it's false for perl 5.10.0 and below .</p> <h2>DIAGNOSTICS</h2> <h3>&quot;Indirect call of method &quot;%s&quot; on object &quot;%s&quot; at %s line %d.&quot;</h3>
<p>The default warning/exception message thrown when an indirect method call on an object is found.</p> <h3>&quot;Indirect call of method &quot;%s&quot; on a block at %s line %d.&quot;</h3>
<p>The default warning/exception message thrown when an indirect method call on a block is found.</p> <h2>ENVIRONMENT</h2> <h3>&quot;PERL_INDIRECT_PM_DISABLE&quot;</h3>
<p>If this environment variable is set to true when the pragma is used for the first time, the XS code won't be loaded and, although the 'indirect' lexical hint will be set to true in the scope of use, the pragma itself won't do anything. In this case, the pragma will always be considered to be thread-safe, and as such &quot;I_THREADSAFE&quot; will be true. This is useful for disabling &quot;indirect&quot; in production environments.</p>
<p>Note that clearing this variable after &quot;indirect&quot; was loaded has no effect. If you want to re-enable the pragma later, you also need to reload it by deleting the 'indirect.pm' entry from %INC.</p> <h2>CAVEATS</h2>
<p>The implementation was tweaked to work around several limitations of vanilla &quot;perl&quot; pragmas : it's thread safe, and does not suffer from a &quot;perl 5.8.x-5.10.0&quot; bug that causes all pragmas to propagate into &quot;require&quot;d scopes.</p>
<p>Before &quot;perl&quot; 5.12, &quot;meth $obj&quot; (no semicolon) at the end of a file is not seen as an indirect method call, although it is as soon as there is another token before the end (as in &quot;meth $obj;&quot; or &quot;meth $obj 1&quot;). If you use &quot;perl&quot; 5.12 or greater, those constructs are correctly reported.</p>
<p>With 5.8 perls, the pragma does not propagate into &quot;eval STRING&quot;. This is due to a shortcoming in the way perl handles the hints hash, which is addressed in perl 5.10.</p>
<p>The search for indirect method calls happens before constant folding. Hence &quot;my $x = new Class if 0&quot; will be caught.</p> <h2>REFERENCES</h2>
<p>Numerous articles have been written about the quirks of the indirect object construct :</p>
<ul> <li>&lt;http://markmail.org/message/o7d5sxnydya7bwvv&gt; : <b>Far More Than Everything You've Ever Wanted to Know about the Indirect Object syntax</b>, Tom Christiansen, 1998-01-28. <p>This historical post to the &quot;perl5-porters&quot; mailing list raised awareness about the perils of this syntax.</p> </li> <li>&lt;http://www.shadowcat.co.uk/blog/matt-s-trout/indirect-but-still-fatal&gt; : <b>Indirect but still fatal</b>, Matt S. Trout, 2009-07-29. <p>In this blog post, the author gives an example of an undesirable indirect method call on a block that causes a particularly bewildering error.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>perl 5.8.1.</p>
<p>A C compiler. This module may happen to build with a C++ compiler as well, but don't rely on it, as no guarantee is made in this regard.</p>
<p>Carp (standard since perl 5), XSLoader (since perl 5.6.0).</p> <h2>AUTHOR</h2>
<p>Vincent Pit &quot;&lt;vpit@cpan.org&gt;&quot;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-indirect at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=indirect&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc indirect
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Bram, for motivation and advices.</p>
<p>Andrew Main and Florian Ragwitz, for testing on real-life code and reporting issues.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2019 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
