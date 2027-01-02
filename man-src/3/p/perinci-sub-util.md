---
title: "Perinci::Sub::Util(3)"
name: "perinci-sub-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perinci-sub-util/"
description: "Perinci::Sub::Util – Helper when writing functions"
---

<p>Perinci::Sub::Util – Helper when writing functions</p> <h2>VERSION</h2>
<p>This document describes version 0.472 of Perinci::Sub::Util (from Perl distribution Perinci-Sub-Util), released on 2023-10-28.</p> <h2>SYNOPSIS</h2>
<p>Example for err() and caller():</p><pre><code> use Perinci::Sub::Util qw(err caller);
 sub foo {
     my %args = @_;
     my $res;
     my $caller = caller();
     $res = bar(...);
     return err($err, 500, "Can't foo") if $res-&gt;[0] != 200;
     [200, "OK"];
 }</code></pre><p>Example for die_err() and warn_err():</p><pre><code> use Perinci::Sub::Util qw(warn_err die_err);
 warn_err(403, "Forbidden");
 die_err(403, "Forbidden");</code></pre><p>Example for gen_modified_sub():</p><pre><code> use Perinci::Sub::Util qw(gen_modified_sub);
 $SPEC{list_users} = {
     v =&gt; 1.1,
     args =&gt; {
         search =&gt; {},
         is_suspended =&gt; {},
     },
 };
 sub list_users { ... }
 gen_modified_sub(
     output_name =&gt; 'list_suspended_users',
     base_name   =&gt; 'list_users',
     remove_args =&gt; ['is_suspended'],
     output_code =&gt; sub {
         list_users(@_, is_suspended=&gt;1);
     },
 );</code></pre><p>Example for gen_curried_sub():</p><pre><code> use Perinci::Sub::Util qw(gen_curried_sub);
 $SPEC{list_users} = {
     v =&gt; 1.1,
     args =&gt; {
         search =&gt; {},
         is_suspended =&gt; {},
     },
 };
 sub list_users { ... }
 # simpler/shorter than gen_modified_sub, but can be used for currying only
 gen_curried_sub('list_users', {is_suspended=&gt;1}, 'list_suspended_users');</code></pre><h2>FUNCTIONS</h2> <h3>gen_curried_sub</h3>
<p>Usage:</p>

<pre> gen_curried_sub($base_name, $set_args, $output_name) -&gt; any
</pre>
<p>Generate curried subroutine (and its metadata).</p>
<p>This is a more convenient helper than &quot;gen_modified_sub&quot; if you want to create a new subroutine that has some of its arguments preset (so they no longer need to be present in the new metadata).</p>
<p>For more general needs of modifying a subroutine (e.g. add some arguments, modify some arguments, etc) use &quot;gen_modified_sub&quot;.</p>
<p>This function is not exported by default, but exportable.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>$base_name</b><b></b>* =&gt; <i>str</i> <p>Subroutine name (either qualified or not).</p> <p>If not qualified with package name, will be searched in the caller's package. Rinci metadata will be searched in %SPEC package variable.</p> </li> <li><b>$output_name</b><b></b> =&gt; <i>str</i> <p>Where to install the modified sub.</p> <p>Subroutine will be put in the specified name. If the name is not qualified with package name, will use caller's package. If the name is not specified, will use the base name which must not be in the caller's package.</p> </li> <li><b>$set_args</b><b></b>* =&gt; <i>hash</i> <p>Arguments to set.</p> </li>
</ul>
<p>Return value: (any)</p> <h3>gen_modified_sub</h3>
<p>Usage:</p>

<pre> gen_modified_sub(%args) -&gt; [$status_code, $reason, $payload, \%result_meta]
</pre>
<p>Generate modified metadata (and subroutine) based on another.</p>
<p>Often you'll want to create another sub (and its metadata) based on another, but with some modifications, e.g. add/remove/rename some arguments, change summary, add/remove some properties, and so on.</p>
<p>Instead of cloning the Rinci metadata and modify it manually yourself, this routine provides some shortcuts.</p>
<p>You can specify base sub/metadata using &quot;base_name&quot; (string, subroutine name, either qualified or not) or &quot;base_code&quot; (coderef) + &quot;base_meta&quot; (hash).</p>
<p>This function is not exported by default, but exportable.</p>
<p>Arguments ('*' denotes required arguments):</p>
<ul> <li><b>add_args</b> =&gt; <i>hash</i> <p>Arguments to add.</p> </li> <li><b>base_code</b> =&gt; <i>code</i> <p>Base subroutine code.</p> <p>If you specify this, you'll also need to specify &quot;base_meta&quot;.</p> <p>Alternatively, you can specify &quot;base_name&quot; instead, to let this routine search the base subroutine from existing Perl package.</p> </li> <li><b>base_meta</b> =&gt; <i>hash</i> <p>Base Rinci metadata.</p> </li> <li><b>base_name</b> =&gt; <i>str</i> <p>Subroutine name (either qualified or not).</p> <p>If not qualified with package name, will be searched in the caller's package. Rinci metadata will be searched in %SPEC package variable.</p> <p>Alternatively, you can also specify &quot;base_code&quot; and &quot;base_meta&quot;.</p> <p>Either &quot;base_name&quot; or &quot;base_code&quot; + &quot;base_meta&quot; are required.</p> </li> <li><b>description</b> =&gt; <i>str</i> <p>Description for the mod subroutine.</p> </li> <li><b>die</b> =&gt; <i>bool</i> <p>Die upon failure.</p> </li> <li><b>install_sub</b> =&gt; <i>bool</i> (default: 1) <p>(No description)</p> </li> <li><b>modify_args</b> =&gt; <i>hash</i> <p>Arguments to modify.</p> <p>For each argument you can specify a coderef. The coderef will receive the argument ($arg_spec) and is expected to modify the argument specification.</p> </li> <li><b>modify_meta</b> =&gt; <i>code</i> <p>Specify code to modify metadata.</p> <p>Code will be called with arguments ($meta) where $meta is the cloned Rinci metadata.</p> </li> <li><b>output_code</b> =&gt; <i>code</i> <p>Code for the modified sub.</p> <p>Alternatively you can use &quot;wrap_code&quot;. If both are not specified, will use &quot;base_code&quot; (which will then be required) as the modified subroutine's code.</p> </li> <li><b>output_name</b> =&gt; <i>str</i> <p>Where to install the modified sub.</p> <p>Output subroutine will be put in the specified name. If the name is not qualified with package name, will use caller's package. If the name is not specified, the base name will be used and must not be from the caller's package.</p> <p>Note that this argument is optional.</p> <p>To prevent installing subroutine, set &quot;install_sub&quot; to false.</p> </li> <li><b>remove_args</b> =&gt; <i>array</i> <p>List of arguments to remove.</p> </li> <li><b>rename_args</b> =&gt; <i>hash</i> <p>Arguments to rename.</p> </li> <li><b>replace_args</b> =&gt; <i>hash</i> <p>Arguments to add.</p> </li> <li><b>summary</b> =&gt; <i>str</i> <p>Summary for the mod subroutine.</p> </li> <li><b>wrap_code</b> =&gt; <i>code</i> <p>Wrapper to generate the modified sub.</p> <p>The modified sub will become:</p>  <pre> sub { wrap_code-&gt;(base_code, @_) }
    </pre> <p>Alternatively you can use &quot;output_code&quot;. If both are not specified, will use &quot;base_code&quot; (which will then be required) as the modified subroutine's code.</p> </li>
</ul>
<p>Returns an enveloped result (an array).</p>
<p>First element ($status_code) is an integer containing HTTP-like status code (200 means OK, 4xx caller error, 5xx function error). Second element ($reason) is a string containing error message, or something like &quot;OK&quot; if status is 200. Third element ($payload) is the actual result, but usually not present when enveloped result is an error response ($status_code is not 2xx). Fourth element (%result_meta) is called result metadata and is optional, a hash that contains extra information, much like how HTTP response headers provide additional metadata.</p>
<p>Return value: (hash)</p> <h3>caller([ $n ])</h3>
<p>Just like Perl's builtin <b>caller()</b>, except that this one will ignore wrapper code in the call stack. You should use this if your code is potentially wrapped. See Perinci::Sub::Wrapper for more details.</p> <h3>err(...) =&gt; ARRAY</h3>
<p>Experimental.</p>
<p>Generate an enveloped error response (see Rinci::function). Can accept arguments in an unordered fashion, by utilizing the fact that status codes are always integers, messages are strings, result metadata are hashes, and previous error responses are arrays. Error responses also seldom contain actual result. Status code defaults to 500, status message will default to &quot;FUNC failed&quot;. This function will also fill the information in the &quot;logs&quot; result metadata.</p>
<p>Examples:</p>

<pre> err();    # =&gt; [500, &quot;FUNC failed&quot;, undef, {...}];
 err(404); # =&gt; [404, &quot;FUNC failed&quot;, undef, {...}];
 err(404, &quot;Not found&quot;); # =&gt; [404, &quot;Not found&quot;, ...]
 err(&quot;Not found&quot;, 404); # =&gt; [404, &quot;Not found&quot;, ...]; # order doesn't matter
 err([404, &quot;Prev error&quot;]); # =&gt; [500, &quot;FUNC failed&quot;, undef,
                           #     {logs=&gt;[...], prev=&gt;[404, &quot;Prev error&quot;]}]
</pre>
<p>Will put &quot;stack_trace&quot; in logs only if &quot;Carp::Always&quot; module is loaded.</p> <h3>warn_err(...)</h3>
<p>This is a shortcut for:</p>

<pre> $res = err(...);
 warn &quot;ERROR $res-&gt;[0]: $res-&gt;[1]&quot;;
</pre> <h3>die_err(...)</h3>
<p>This is a shortcut for:</p>

<pre> $res = err(...);
 die &quot;ERROR $res-&gt;[0]: $res-&gt;[1]&quot;;
</pre> <h2>FAQ</h2> <h3>What if I want to put result ($res-&gt;[2]) into my result with <b>err()</b>?</h3>
<p>You can do something like this:</p>

<pre> my $err = err(...) if ERROR_CONDITION;
 $err-&gt;[2] = SOME_RESULT;
 return $err;
</pre> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Perinci-Sub-Util&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Perinci-Sub-Util&gt;.</p> <h2>SEE ALSO</h2>
<p>Perinci</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2020, 2017, 2016, 2015, 2014 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Perinci-Sub-Util&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
