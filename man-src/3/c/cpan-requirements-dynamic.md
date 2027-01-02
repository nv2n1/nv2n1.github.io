---
title: "CPAN::Requirements::Dynamic(3)"
name: "cpan-requirements-dynamic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-requirements-dynamic/"
description: "CPAN::Requirements::Dynamic – Dynamic prerequisites in meta files"
---

<p>CPAN::Requirements::Dynamic – Dynamic prerequisites in meta files</p> <h2>VERSION</h2>
<p>version 0.002</p> <h2>SYNOPSIS</h2>
<pre><code> my $result = $dynamic-&gt;evaluate({
   expressions =&gt; [
     {
       condition =&gt; [ 'has_perl' =&gt; 'v5.20.0' ],
       prereqs =&gt; { Bar =&gt; "1.3" },
     },
     {
       condition =&gt; [ is_os =&gt; 'linux' ],
       prereqs =&gt; { Baz =&gt; "1.4" },
     },
     {
       condition =&gt; [ config_defined =&gt; 'usethreads' ],
       prereqs =&gt; { Quz =&gt; "1.5" },
     },
     {
       condition =&gt; [ and =&gt;
         [ config_defined =&gt; 'usethreads' ],
         [ is_os =&gt; 'openbsd' ],
       ],
       prereqs =&gt; { Euz =&gt; "1.7" },
     },
     {
       condition =&gt; [ not =&gt; is_os_type =&gt; 'Unix'],
       error =&gt; 'OS unsupported',
     },
   ],
 });</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a format for describing dynamic prerequisites of a distribution.</p> <h2>METHODS</h2> <h3>new(%options)</h3>
<p>This constructor takes two (optional but recommended) named arguments</p>
<ul> <li>config <p>This is an ExtUtils::Config (compatible) object for reading configuration.</p> </li> <li>pureperl_only <p>This should be the value of the &quot;pureperl-only&quot; flag.</p> </li>
</ul> <h3>evaluate(%options)</h3>
<p>This takes a hash with two named arguments: &quot;version&quot; and &quot;expressions&quot;. The former is the version of the format, it currently defaults to 1. The latter is a list of hashes that can contain the following keys:</p>
<ul> <li>condition <p>The condition of the dynamic requirement. This is an array with a name as first values and zero or more arguments following it. The semantics are described below under &quot;Conditions&quot;</p> </li> <li>prereqs <p>The prereqs is a hash with modules for keys and the required version as values (e.g. &quot;{ Foo =&gt; '1.234' }&quot;).</p> </li> <li>phase <p>The phase of the requirements. This defaults to 'runtime'. Other valid values include 'build' and 'test'.</p> </li> <li>relation <p>The relation of the requirements. This defaults to 'requires', but other valid values include 'recommends', 'suggests' and 'conflicts'.</p> </li> <li>error <p>It will die with this error if set. The two messages &quot;No support for OS&quot; and &quot;OS unsupported&quot; have special meaning to CPAN Testers and are generally encouraged for situations that indicate not a failed build but an impossibility to build.</p> </li>
</ul>
<p>&quot;condition&quot; and one of &quot;prereqs&quot; or &quot;error&quot; are mandatory.</p> <h3>evaluate_file($filename)</h3>
<p>This takes a filename, that can be either a YAML file or a JSON file, and evaluates it.</p> <h3>Conditions</h3>
<p><i>can_run($command)</i></p>
<p>Returns true if a $command can be run.</p>
<p><i>config_defined($variable)</i></p>
<p>This returns true if a specific configuration variable is defined.</p>
<p><i>has_env($variable)</i></p>
<p>This returns true if the environmental variable with the name in $variable is true.</p>
<p><i>has_perl($version)</i></p>
<p>Returns true if the perl version satisfies $version. $version is interpreted exactly as in the CPAN::Meta spec (e.g. 1.2 equals '&gt;= 1.2').</p>
<p><i>is_extended</i></p>
<p>Returns true if extended testing is asked for.</p>
<p><i>is_os(@systems)</i></p>
<p>Returns true if the OS name equals any of @systems.</p>
<p><i>is_os_type($type)</i></p>
<p>Returns true if the OS type equals $type. Typical values of $type are 'Unix' or 'Windows'.</p>
<p><i>is_smoker</i></p>
<p>Returns true when running on a smoker.</p>
<p><i>has_env</i></p>
<p>This returns true if the given environmental variable is true.</p>
<p><i>want_xs</i></p>
<p>This returns true if a compiler appears to be available, and the &quot;pureperl_only&quot; option has not been set.</p>
<p><i>not</i></p>
<p>This takes an expression and negates its value.</p>
<p><i>or</i></p>
<p>This takes list of arrayrefs, each containing a condition expression. If at least one of the conditions is true this will also return true.</p>
<p><i>and</i></p>
<p>This takes a list of arrayrefs, each containing a condition expression. If all of the conditions are true this will also return true.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
