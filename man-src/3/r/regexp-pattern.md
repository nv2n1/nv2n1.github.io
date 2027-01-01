---
title: "Regexp::Pattern(3)"
name: "regexp-pattern"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-pattern/"
description: "Regexp::Pattern – Convention/framework for modules that contain collection of regexes"
---

<p>Regexp::Pattern – Convention/framework for modules that contain collection of regexes</p> <h2>SPECIFICATION VERSION</h2>
<p>0.2</p> <h2>VERSION</h2>
<p>This document describes version 0.2.14 of Regexp::Pattern (from Perl distribution Regexp-Pattern), released on 2020-04-01.</p> <h2>SYNOPSIS</h2>
<p>Subroutine interface:</p><pre><code> use Regexp::Pattern; # exports re()
 my $re = re('YouTube::video_id');
 say "ID does not look like a YouTube video ID" unless $id =~ /\A$re\z/;
 # a dynamic pattern (generated on-demand) with generator arguments
 my $re2 = re('Example::re3', {variant=&gt;"B"});</code></pre><p>Hash interface (a la Regexp::Common but simpler with regular/non-magical hash that is only 1-level deep):</p><pre><code> use Regexp::Pattern 'YouTube::video_id';
 say "ID does not look like a YouTube video ID"
     unless $id =~ /\A$RE{video_id}\z/;
 # more complex example
 use Regexp::Pattern (
     're',                                # we still want the re() function
     'Foo::bar' =&gt; (-as =&gt; 'qux'),        # the pattern will be in your $RE{qux}
     'YouTube::*',                        # wildcard import
     'Example::re3' =&gt; (variant =&gt; 'B'),  # supply generator arguments
     'JSON::*' =&gt; (-prefix =&gt; 'json_'),   # add prefix
     'License::*' =&gt; (
       # filtering options
       -has_tag    =&gt; 'family:cc',        # only select patterns that have this tag
       -lacks_tag  =&gt; 'type:unversioned', # only select patterns that do not have this tag
       -has_tag_matching   =&gt; qr/^type:/, # only select patterns that have at least a tag matching this regex
       -lacks_tag_matching =&gt; qr/^type:/, # only select patterns that do not have any tags matching this regex
       # other options
       -prefix  =&gt; 'pat_',       # add prefix
       -suffix  =&gt; '_license',   # add suffix
     ),
 );</code></pre><h2>DESCRIPTION</h2>
<p>Regexp::Pattern is a convention for organizing reusable regexp patterns in modules, as well as framework to provide convenience in using those patterns in your program.</p> <h3>Structure of an example Regexp::Pattern::* module</h3>
<pre> package Regexp::Pattern::Example;
 
 our %RE = (
     # the minimum spec
     re1 =&gt; { pat =&gt; qr/\d{3}-\d{3}/ },
 
     # more complete spec
     re2 =&gt; {
         summary =&gt; 'This is regexp for blah', # plaintext
         description =&gt; &lt;&lt;'_',
 
 A longer description in *Markdown* format.
 
 _
         pat =&gt; qr/\d{3}-\d{3}(?:-\d{5})?/,
         tags =&gt; ['A','B'],
         examples =&gt; [
             # examples can be tested using 'test-regexp-pattern' script
             # (distributed in Test-Regexp-Pattern distribution). examples can
             # also be rendered in your POD using
             # Pod::Weaver::Plugin::Regexp::Pattern.
             {
                 str =&gt; '123-456',
                 matches =&gt; 1,
             },
             {
                 summary =&gt; 'Another example that matches',
                 str =&gt; '123-456-78901',
                 matches =&gt; 1,
             },
             {
                 summary =&gt; 'An example that does not match',
                 str =&gt; '123456',
                 matches =&gt; 0,
             },
             {
                 summary =&gt; 'An example that does not get tested',
                 str =&gt; '123456',
             },
             {
                 summary =&gt; 'Another example that does not get tested nor rendered to POD',
                 str =&gt; '234567',
                 matches =&gt; 0,
                 test =&gt; 0,
                 doc =&gt; 0,
             },
         ],
     },
 
     # dynamic (regexp generator)
     re3 =&gt; {
         summary =&gt; 'This is a regexp for blah blah',
         description =&gt; &lt;&lt;'_',
 
 ...
 
 _
         gen =&gt; sub {
             my %args = @_;
             my $variant = $args{variant} || 'A';
             if ($variant eq 'A') {
                 return qr/\d{3}-\d{3}/;
             } else { # B
                 return qr/\d{3}-\d{2}-\d{5}/;
             }
         },
         gen_args =&gt; {
             variant =&gt; {
                 summary =&gt; 'Choose variant',
                 schema =&gt; ['str*', in=&gt;['A','B']],
                 default =&gt; 'A',
                 req =&gt; 1,
             },
         },
         tags =&gt; ['B','C'],
         examples =&gt; [
             {
                 summary =&gt; 'An example that matches',
                 gen_args =&gt; {variant=&gt;'A'},
                 str =&gt; '123-456',
                 matches =&gt; 1,
             },
             {
                 summary =&gt; &quot;An example that doesn't match&quot;,
                 gen_args =&gt; {variant=&gt;'B'},
                 str =&gt; '123-456',
                 matches =&gt; 0,
             },
         ],
     },
 
     re4 =&gt; {
         summary =&gt; 'This is a regexp that does capturing',
         # it is recommended that your pattern does not capture, unless
         # necessary. capturing pattern should tag with 'capturing' to let
         # users/tools know.
         tags =&gt; ['capturing'],
         pat =&gt; qr/(\d{3})-(\d{3})/,
         examples =&gt; [
             {str=&gt;'123-456', matches=&gt;[123, 456]},
             {str=&gt;'foo-bar', matches=&gt;[]},
         ],
     },
 
     re5 =&gt; {
         summary =&gt; 'This is another regexp that is anchored and does (named) capturing',
         # it is recommended that your pattern is not anchored for more
         # reusability, unless necessary. anchored pattern should tag with
         # 'anchored' to let users/tools know.
         tags =&gt; ['capturing', 'anchored'],
         pat =&gt; qr/^(?&lt;cap1&gt;\d{3})-(?&lt;cap2&gt;\d{3})/,
         examples =&gt; [
             {str=&gt;'123-456', matches=&gt;{cap1=&gt;123, cap2=&gt;456}},
             {str=&gt;'something 123-456', matches=&gt;{}},
         ],
     },
 );
</pre>
<p>A Regexp::Pattern::* module must declare a package global hash variable named %RE. Hash keys are pattern names, hash values are pattern definitions in the form of defhashes (see DefHash).</p>
<p>Pattern name should be a simple identifier that matches this regexp: &quot;/\A[A-Za-z_][A-Za-z_0-9]*\z/&quot;. The definition for the qualified pattern name &quot;Foo::Bar::baz&quot; can then be located in %Regexp::Pattern::Foo::Bar::RE under the hash key &quot;baz&quot;.</p>
<p>Pattern definition hash should at the minimum be:</p>

<pre> { pat =&gt; qr/.../ }
</pre>
<p>You can add more stuffs from the defhash specification, e.g. summary, description, tags, and so on, for example (taken from Regexp::Pattern::CPAN):</p>

<pre> {
     summary     =&gt; 'PAUSE author ID, or PAUSE ID for short',
     pat         =&gt; qr/[A-Z][A-Z0-9]{1,8}/,
     description =&gt; &lt;&lt;~HERE,
     I'm not sure whether PAUSE allows digit for the first letter. For safety
     I'm assuming no.
     HERE
     examples =&gt; [
         {str=&gt;'PERLANCAR', matches=&gt;1},
         {str=&gt;'BAD ID', anchor=&gt;1, matches=&gt;0},
     ],
 }
</pre>
<p><b>Examples</b>. Your regexp specification can include an &quot;examples&quot; property (see above for example). The value of the &quot;examples&quot; property is an array, each of which should be a defhash. For each example, at the minimum you should specify &quot;str&quot; (string to be matched by the regexp), &quot;gen_args&quot; (hash, arguments to use when generating dynamic regexp pattern), and &quot;matches&quot; (a boolean value that specifies whether the regexp should match the string or not, or an array/hash that specifies the captures). You can of course specify other defhash properties (e.g. &quot;summary&quot;, &quot;description&quot;, etc). Other example properties might be introduced in the future.</p>
<p>If you use Dist::Zilla to build your distribution, you can use the plugin [Regexp::Pattern] to test the examples during building, and the Pod::Weaver plugin [-Regexp::Pattern] to render the examples in your POD.</p> <h3>Using a Regexp::Pattern::* module</h3>
<p><i>Standalone</i></p>
<p>A Regexp::Pattern::* module can be used in a standalone way (i.e. no need to use via the Regexp::Pattern framework), as it simply contains data that can be grabbed using a normal means, e.g.:</p>

<pre> use Regexp::Pattern::Example;
 say &quot;Input does not match blah&quot;
     unless $input =~ /\A$Regexp::Pattern::Example::RE{re1}{pat}\z/;
</pre>
<p><i>Via Regexp::Pattern, sub interface</i></p>
<p>Regexp::Pattern (this module) also provides re() function to help retrieve the regexp pattern. See &quot;re&quot; for more details.</p>
<p><i>Via Regexp::Pattern, hash interface</i></p>
<p>Additionally, Regexp::Pattern (since v0.2.0) lets you import regexp patterns into your %RE package hash variable, a la Regexp::Common (but simpler because the hash is just a regular hash, only 1-level deep, and not magical).</p>
<p>To import, you specify qualified pattern names as the import arguments:</p>

<pre> use Regexp::Pattern 'Q::pat1', 'Q::pat2', ...;
</pre>
<p>Each qualified pattern name can optionally be followed by a list of name-value pairs. A pair name can be an option name (which is dash followed by a word, e.g. &quot;-as&quot;, &quot;-prefix&quot;) or a generator argument name for dynamic pattern.</p>
<p><b>Wildcard import.</b> Instead of a qualified pattern name, you can use 'Module::SubModule::*' wildcard syntax to import all patterns from a pattern module.</p>
<p><b>Importing into a different name.</b> You can add the import option &quot;-as&quot; to import into a different name, for example:</p>

<pre> use Regexp::Pattern 'YouTube::video_id' =&gt; (-as =&gt; 'yt_id');
</pre>
<p><b>Prefix and suffix.</b> You can also add a prefix and/or suffix to the imported name:</p>

<pre> use Regexp::Pattern 'Example::*' =&gt; (-prefix =&gt; 'example_');
 use Regexp::Pattern 'Example::*' =&gt; (-suffix =&gt; '_sample');
</pre>
<p><b>Filtering.</b> When wildcard-importing, you can select the patterns you want using a combination of these options: &quot;-has_tag&quot; (only select patterns that have a specified tag), &quot;-lacks_tag&quot; (only select patterns that do not have a specified tag), &quot;-has_tag_matching&quot; (only select patterns that have at least one tag matching specified regex pattern), &quot;-lacks_tag_matching&quot; (only select patterns that do not have any tags matching specified regex pattern).</p> <h3>Recommendations for writing the regex patterns</h3>
<ul> <li>Regexp pattern should in general be written as a &quot;qr//&quot; literal instead of string <p>That is:</p>  <pre> pat =&gt; qr/foo[abc]+/,
    </pre> <p>is preferred over:</p>  <pre> pat =&gt; 'foo[abc]+',
    </pre> <p>Using a string literal is less desirable because of lack of compile-time checking. An exception to this rule is when you want to delay regex compilation for some reason, e.g. you want your user to compile the patterns themselves using different regex engine (see &quot;re::engine::*&quot; modules on CPAN).</p> </li> <li>Regexp pattern should not be anchored (unless really necessary) <p>That is:</p>  <pre> pat =&gt; qr/foo/,
    </pre> <p>is preferred over:</p>  <pre> pat =&gt; qr/^foo/, # or qr/foo$/, or qr/\Afoo\z/
    </pre> <p>Adding anchors limits the reusability of the pattern. When composing pattern, user can add anchors herself if needed.</p> <p>When you define an anchored pattern, adding tag &quot;anchored&quot; is recommended:</p>  <pre> tags =&gt; ['anchored'],
    </pre> </li> <li>Regexp pattern should not contain capture groups (unless really necessary) <p>Adding capture groups limits the reusability of the pattern because it can affect the groups of the composed pattern. When composing pattern, user can add captures herself if needed.</p> <p>When you define a capturing pattern, adding tag &quot;capturing&quot; is recommended:</p>  <pre> tags =&gt; ['capturing'],
    </pre> </li>
</ul> <h2>FUNCTIONS</h2> <h3>re</h3>
<p>Exported by default. Get a regexp pattern by name from a &quot;Regexp::Pattern::*&quot; module.</p>
<p>Usage:</p>

<pre> re($name[, \%args ]) =&gt; $re
</pre>
<p>$name is <i>MODULE_NAME::PATTERN_NAME</i> where <i>MODULE_NAME</i> is name of a &quot;Regexp::Pattern::*&quot; module without the &quot;Regexp::Pattern::&quot; prefix and <i>PATTERN_NAME</i> is a key to the %RE package global hash in the module. A dynamic pattern can accept arguments for its generator, and you can pass it as hashref in the second argument of re().</p>
<p><b>Anchoring.</b> You can also put &quot;-anchor =&gt; 1&quot; in %args. This will conveniently wraps the regex inside &quot;qr/\A(?:...)\z/&quot;. To only add left anchoring, specify &quot;-anchor =&gt; 'left'&quot; (&quot;qr/\A(?:...)/&quot;. To only add right anchoring, specify &quot;-anchor =&gt; 'right'&quot; (&quot;qr/(?:...)\z/&quot;.</p>
<p>Die when pattern by name $name cannot be found (either the module cannot be loaded or the pattern with that name is not found in the module).</p> <h2>FAQ</h2> <h3>My pattern is not anchored, but what if I want to test the anchored version?</h3>
<p>You can add &quot;anchor=&gt;1&quot; or &quot;gen_args=&gt;{-anchor=&gt;1}&quot; in the example, for example:</p>

<pre> {
     summary     =&gt; 'PAUSE author ID, or PAUSE ID for short',
     pat         =&gt; qr/[A-Z][A-Z0-9]{1,8}/,
     description =&gt; &lt;&lt;~HERE,
     I'm not sure whether PAUSE allows digit for the first letter. For safety
     I'm assuming no.
     HERE
     examples =&gt; [
         {str=&gt;'PERLANCAR', matches=&gt;1},
         {str=&gt;'BAD ID', anchor=&gt;1, matches=&gt;0, summary=&gt;&quot;Contains whitespace&quot;},
         {str=&gt;'NAMETOOLONG', gen_args=&gt;{-anchor=&gt;1}, matches=&gt;0, summary=&gt;&quot;Too long&quot;},
     ],
 }
</pre> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Regexp-Pattern&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Regexp-Pattern&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Regexp-Pattern&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SEE ALSO</h2>
<p>Regexp::Common. Regexp::Pattern is an alternative to Regexp::Common. Regexp::Pattern offers simplicity and lower startup overhead. Instead of a magic hash, you retrieve available regexes from normal data structure or via the provided re() function. Regexp::Pattern also provides a hash interface, albeit the hash is not magic.</p>
<p>Regexp::Common::RegexpPattern, a bridge module to use patterns in &quot;Regexp::Pattern::*&quot; modules via Regexp::Common.</p>
<p>Regexp::Pattern::RegexpCommon, a bridge module to use patterns in &quot;Regexp::Common::*&quot; modules via Regexp::Pattern.</p>
<p>App::RegexpPatternUtils</p>
<p>If you use Dist::Zilla: Dist::Zilla::Plugin::Regexp::Pattern, Pod::Weaver::Plugin::Regexp::Pattern, Dist::Zilla::Plugin::AddModule::RegexpCommon::FromRegexpPattern, Dist::Zilla::Plugin::AddModule::RegexpPattern::FromRegexpCommon.</p>
<p>Test::Regexp::Pattern and test-regexp-pattern.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020, 2019, 2018, 2016 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
