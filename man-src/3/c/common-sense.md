---
title: "common::sense(3)"
name: "common-sense"
section: "3"
letter: "c"
url: "/docs/linux/man/3-common-sense/"
description: "common::sense – save a tree AND a kitten, use common::sense!"
---

<p>common::sense – save a tree AND a kitten, use common::sense!</p> <h2>SYNOPSIS</h2>
<pre><code>   use common::sense;
   # Supposed to be mostly the same, with much lower memory usage, as:
  
   # use utf8;
   # use strict qw(vars subs);
   # use feature qw(say state switch);
   # use feature qw(unicode_strings unicode_eval current_sub fc evalbytes);
   # no feature qw(array_base);
   # no warnings;
   # use warnings qw(FATAL closed threads internal debugging pack
   #                 prototype inplace io pipe unpack malloc glob
   #                 digit printf layer reserved taint closure semicolon);
   # no warnings qw(exec newline unopened);</code></pre><h2>DESCRIPTION</h2>
<pre>   “Nothing is more fairly distributed than common sense: no one thinks
   he needs more of it than he already has.”
   – René Descartes
</pre>
<p>This module implements some sane defaults for Perl programs, as defined by two typical (or not so typical - use your common sense) specimens of Perl coders. In fact, after working out details on which warnings and strict modes to enable and make fatal, we found that we (and our code written so far, and others) fully agree on every option, even though we never used warnings before, so it seems this module indeed reflects a &quot;common&quot; sense among some long-time Perl coders.</p>
<p>The basic philosophy behind the choices made in common::sense can be summarised as: &quot;enforcing strict policies to catch as many bugs as possible, while at the same time, not limiting the expressive power available to the programmer&quot;.</p>
<p>Two typical examples of how this philosophy is applied in practise is the handling of uninitialised and malloc warnings:</p>
<dl> 
<dt><i>uninitialised</i></dt> 
<dd>&quot;undef&quot; is a well-defined feature of perl, and enabling warnings for using it rarely catches any bugs, but considerably limits you in what you can do, so uninitialised warnings are disabled.</dd> 
<dt><i>malloc</i></dt> 
<dd>Freeing something twice on the C level is a serious bug, usually causing memory corruption. It often leads to side effects much later in the program and there are no advantages to not reporting this, so malloc warnings are fatal by default.</dd>
</dl>
<p>Unfortunately, there is no fine-grained warning control in perl, so often whole groups of useful warnings had to be excluded because of a single useless warning (for example, perl puts an arbitrary limit on the length of text you can match with some regexes before emitting a warning, making the whole &quot;regexp&quot; category useless).</p>
<p>What follows is a more thorough discussion of what this module does, and why it does it, and what the advantages (and disadvantages) of this approach are.</p> <h2>RATIONALE</h2>
<dl> 
<dt>use utf8</dt> 
<dd>While it's not common sense to write your programs in UTF-8, it's quickly becoming the most common encoding, is the designated future default encoding for perl sources, and the most convenient encoding available (you can do really nice quoting tricks...). Experience has shown that our programs were either all pure ascii or utf-8, both of which will stay the same. <p>There are few drawbacks to enabling UTF-8 source code by default (mainly some speed hits due to bugs in older versions of perl), so this module enables UTF-8 source code encoding by default.</p> </dd> 
<dt>use strict qw(subs vars)</dt> 
<dd>Using &quot;use strict&quot; is definitely common sense, but use strict 'refs' definitely overshoots its usefulness. After almost two decades of Perl hacking, we decided that it does more harm than being useful. Specifically, constructs like these:  <pre>   @{ $var-&gt;[0] }
    </pre> <p>Must be written like this (or similarly), when &quot;use strict 'refs'&quot; is in scope, and $var can legally be &quot;undef&quot;:</p>  <pre>   @{ $var-&gt;[0] || [] }
    </pre> <p>This is annoying, and doesn't shield against obvious mistakes such as using &quot;&quot;, so one would even have to write (at least for the time being):</p>  <pre>   @{ defined $var-&gt;[0] ? $var-&gt;[0] : [] }
    </pre> <p>... which nobody with a bit of common sense would consider writing: clear code is clearly something else.</p> <p>Curiously enough, sometimes perl is not so strict, as this works even with &quot;use strict&quot; in scope:</p>  <pre>   for (@{ $var-&gt;[0] }) { ...
    </pre> <p>If that isn't hypocrisy! And all that from a mere program!</p> </dd> 
<dt>use feature qw(say state given ...)</dt> 
<dd>We found it annoying that we always have to enable extra features. If something breaks because it didn't anticipate future changes, so be it. 5.10 broke almost all our XS modules and nobody cared either (or at least I know of nobody who really complained about gratuitous changes - as opposed to bugs). <p>Few modules that are not actively maintained work with newer versions of Perl, regardless of use feature or not, so a new major perl release means changes to many modules - new keywords are just the tip of the iceberg.</p> <p>If your code isn't alive, it's dead, Jim - be an active maintainer.</p> <p>But nobody forces you to use those extra features in modules meant for older versions of perl - common::sense of course works there as well. There is also an important other mode where having additional features by default is useful: commandline hacks and internal use scripts: See &quot;much reduced typing&quot;, below.</p> <p>There is one notable exception: &quot;unicode_eval&quot; is not enabled by default. In our opinion, &quot;use feature&quot; had one main effect - newer perl versions don't value backwards compatibility and the ability to write modules for multiple perl versions much, after all, you can use feature.</p> <p>&quot;unicode_eval&quot; doesn't add a new feature, it breaks an existing function.</p> </dd> 
<dt>no warnings, but a lot of new errors</dt> 
<dd>Ah, the dreaded warnings. Even worse, the horribly dreaded &quot;-w&quot; switch: Even though we don't care if other people use warnings (and certainly there are useful ones), a lot of warnings simply go against the spirit of Perl. <p>Most prominently, the warnings related to &quot;undef&quot;. There is nothing wrong with &quot;undef&quot;: it has well-defined semantics, it is useful, and spitting out warnings you never asked for is just evil.</p> <p>The result was that every one of our modules did &quot;no warnings&quot; in the past, to avoid somebody accidentally using and forcing his bad standards on our code. Of course, this switched off all warnings, even the useful ones. Not a good situation. Really, the &quot;-w&quot; switch should only enable warnings for the main program only.</p> <p>Funnily enough, perllexwarn explicitly mentions &quot;-w&quot; (and not in a favourable way, calling it outright &quot;wrong&quot;), but standard utilities, such as prove, or MakeMaker when running &quot;make test&quot;, still enable them blindly.</p> <p>For version 2 of common::sense, we finally sat down a few hours and went through <i>every single warning message</i>, identifying - according to common sense - all the useful ones.</p> <p>This resulted in the rather impressive list in the SYNOPSIS. When we weren't sure, we didn't include the warning, so the list might grow in the future (we might have made a mistake, too, so the list might shrink as well).</p> <p>Note the presence of &quot;FATAL&quot; in the list: we do not think that the conditions caught by these warnings are worthy of a warning, we <i>insist</i> that they are worthy of <i>stopping</i> your program, <i>instantly</i>. They are <i>bugs</i>!</p> <p>Therefore we consider &quot;common::sense&quot; to be much stricter than &quot;use warnings&quot;, which is good if you are into strict things (we are not, actually, but these things tend to be subjective).</p> <p>After deciding on the list, we ran the module against all of our code that uses &quot;common::sense&quot; (that is almost all of our code), and found only one occurrence where one of them caused a problem: one of elmex's (unreleased) modules contained:</p>  <pre>   $fmt =~ s/([^\s\[]*)\[( [^\]]* )\]/\x0$1\x1$2\x0/xgo;
    </pre> <p>We quickly agreed that indeed the code should be changed, even though it happened to do the right thing when the warning was switched off.</p> </dd> 
<dt>much reduced typing</dt> 
<dd>Especially with version 2.0 of common::sense, the amount of boilerplate code you need to add to get <i>this</i> policy is daunting. Nobody would write this out in throwaway scripts, commandline hacks or in quick internal-use scripts. <p>By using common::sense you get a defined set of policies (ours, but maybe yours, too, if you accept them), and they are easy to apply to your scripts: typing &quot;use common::sense;&quot; is even shorter than &quot;use warnings; use strict; use feature ...&quot;.</p> <p>And you can immediately use the features of your installed perl, which is more difficult in code you release, but not usually an issue for internal-use code (downgrades of your production perl should be rare, right?).</p> </dd> 
<dt>mucho reduced memory usage</dt> 
<dd>Just using all those pragmas mentioned in the SYNOPSIS together wastes &lt;blink&gt;<b><i>776</i></b><i> kilobytes</i>&lt;/blink&gt; of precious memory in my perl, for <i>every single perl process using our code</i>, which on our machines, is a lot. In comparison, this module only uses <i></i><b><i>four</i></b><i></i> kilobytes (I even had to write it out so it looks like more) of memory on the same platform. <p>The money/time/effort/electricity invested in these gigabytes (probably petabytes globally!) of wasted memory could easily save 42 trees, and a kitten!</p> <p>Unfortunately, until everybody applies more common sense, there will still often be modules that pull in the monster pragmas. But one can hope...</p> </dd>
</dl> <h2>THERE IS NO 'no common::sense'!!!! !!!! !!</h2>
<p>This module doesn't offer an unimport. First of all, it wastes even more memory, second, and more importantly, who with even a bit of common sense would want no common sense?</p> <h2>STABILITY AND FUTURE VERSIONS</h2>
<p>Future versions might change just about everything in this module. We might test our modules and upload new ones working with newer versions of this module, and leave you standing in the rain because we didn't tell you. In fact, we did so when switching from 1.0 to 2.0, which enabled gobs of warnings, and made them FATAL on top.</p>
<p>Maybe we will load some nifty modules that try to emulate &quot;say&quot; or so with perls older than 5.10 (this module, of course, should work with older perl versions - supporting 5.8 for example is just common sense at this time. Maybe not in the future, but of course you can trust our common sense to be consistent with, uhm, our opinion).</p> <h2>WHAT OTHER PEOPLE HAD TO SAY ABOUT THIS MODULE</h2>
<p>apeiron</p>

<pre>   &quot;... wow&quot;
   &quot;I hope common::sense is a joke.&quot;
</pre>
<p>crab</p>

<pre>   &quot;i wonder how it would be if joerg schilling wrote perl modules.&quot;
</pre>
<p>Adam Kennedy</p>

<pre>   &quot;Very interesting, efficient, and potentially something I'd use all the time.&quot;
   [...]
   &quot;So no common::sense for me, alas.&quot;
</pre>
<p>H.Merijn Brand</p>

<pre>   &quot;Just one more reason to drop JSON::XS from my distribution list&quot;
</pre>
<p>Pista Palo</p>

<pre>   &quot;Something in short supply these days...&quot;
</pre>
<p>Steffen Schwigon</p>

<pre>   &quot;This module is quite for sure *not* just a repetition of all the other
   'use strict, use warnings'-approaches, and it's also not the opposite.
   [...] And for its chosen middle-way it's also not the worst name ever.
   And everything is documented.&quot;
</pre>
<p>BKB</p>

<pre>   &quot;[Deleted - thanks to Steffen Schwigon for pointing out this review was
   in error.]&quot;
</pre>
<p>Somni</p>

<pre>   &quot;the arrogance of the guy&quot;
   &quot;I swear he tacked somenoe else's name onto the module
   just so he could use the royal 'we' in the documentation&quot;
</pre>
<p>Anonymous Monk</p>

<pre>   &quot;You just gotta love this thing, its got META.json!!!&quot;
</pre>
<p>dngor</p>

<pre>   &quot;Heh.  '&quot;&lt;elmex at ta-sa.org&gt;&quot;'  The quotes are semantic
   distancing from that e-mail address.&quot;
</pre>
<p>Jerad Pierce</p>

<pre>   &quot;Awful name (not a proper pragma), and the SYNOPSIS doesn't tell you
   anything either. Nor is it clear what features have to do with &quot;common
   sense&quot; or discipline.&quot;
</pre>
<p>acme</p>

<pre>   &quot;THERE IS NO 'no common::sense'!!!! !!!! !!&quot;
</pre>
<p>apeiron (meta-comment about us commenting^Wquoting his comment)</p>

<pre>   &quot;How about quoting this: get a clue, you fucktarded amoeba.&quot;
</pre>
<p>quanth</p>

<pre>   &quot;common sense is beautiful, json::xs is fast, Anyevent, EV are fast and
   furious. I love mlehmannware ;)&quot;
</pre>
<p>apeiron</p>

<pre>   &quot;... it's mlehmann's view of what common sense is. His view of common
   sense is certainly uncommon, insofar as anyone with a clue disagrees
   with him.&quot;
</pre>
<p>apeiron (another meta-comment)</p>

<pre>   &quot;apeiron wonders if his little informant is here to steal more quotes&quot;
</pre>
<p>ew73</p>

<pre>   &quot;... I never got past the SYNOPSIS before calling it shit.&quot;
   [...]
   How come no one ever quotes me. :(&quot;
</pre>
<p>chip (not willing to explain his cryptic questions about links in Changes files)</p>

<pre>   &quot;I'm willing to ask the question I've asked. I'm not willing to go
   through the whole dance you apparently have choreographed. Either
   answer the completely obvious question, or tell me to fuck off again.&quot;
</pre> <h2>FREQUENTLY ASKED QUESTIONS</h2>
<p>Or frequently-come-up confusions.</p>
<dl> 
<dt>Is this module meant to be serious?</dt> 
<dd>Yes, we would have put it under the &quot;Acme::&quot; namespace otherwise.</dd> 
<dt>But the manpage is written in a funny/stupid/... way?</dt> 
<dd>This was meant to make it clear that our common sense is a subjective thing and other people can use their own notions, taking the steam out of anybody who might be offended (as some people are always offended no matter what you do). <p>This was a failure.</p> <p>But we hope the manpage still is somewhat entertaining even though it explains boring rationale.</p> </dd> 
<dt>Why do you impose your conventions on my code?</dt> 
<dd>For some reason people keep thinking that &quot;common::sense&quot; imposes process-wide limits, even though the SYNOPSIS makes it clear that it works like other similar modules - i.e. only within the scope that &quot;use&quot;s them. <p>So, no, we don't - nobody is forced to use this module, and using a module that relies on common::sense does not impose anything on you.</p> </dd> 
<dt>Why do you think only your notion of common::sense is valid?</dt> 
<dd>Well, we don't, and have clearly written this in the documentation to every single release. We were just faster than anybody else w.r.t. to grabbing the namespace.</dd> 
<dt>But everybody knows that you have to use strict and use warnings, why do you disable them?</dt> 
<dd>Well, we don't do this either - we selectively disagree with the usefulness of some warnings over others. This module is aimed at experienced Perl programmers, not people migrating from other languages who might be surprised about stuff such as &quot;undef&quot;. On the other hand, this does not exclude the usefulness of this module for total newbies, due to its strictness in enforcing policy, while at the same time not limiting the expressive power of perl. <p>This module is considerably <i>more</i> strict than the canonical &quot;use strict; use warnings&quot;, as it makes all its warnings fatal in nature, so you can not get away with as many things as with the canonical approach.</p> <p>This was not implemented in version 1.0 because of the daunting number of warning categories and the difficulty in getting exactly the set of warnings you wish (i.e. look at the SYNOPSIS in how complicated it is to get a specific set of warnings - it is not reasonable to put this into every module, the maintenance effort would be enormous).</p> </dd> 
<dt>But many modules &quot;use strict&quot; or &quot;use warnings&quot;, so the memory savings do not apply?</dt> 
<dd>I suddenly feel sad... <p>But yes, that's true. Fortunately &quot;common::sense&quot; still uses only a miniscule amount of RAM.</p> </dd> 
<dt>But it adds another dependency to your modules!</dt> 
<dd>It's a fact, yeah. But it's trivial to install, most popular modules have many more dependencies. And we consider dependencies a good thing - it leads to better APIs, more thought about interworking of modules and so on.</dd> 
<dt>Why do you use JSON and not YAML for your META.yml?</dt> 
<dd>This is not true - YAML supports a large subset of JSON, and this subset is what META.yml is written in, so it would be correct to say &quot;the META.yml is written in a common subset of YAML and JSON&quot;. <p>The META.yml follows the YAML, JSON and META.yml specifications, and is correctly parsed by CPAN, so if you have trouble with it, the problem is likely on your side.</p> </dd> 
<dt>But! But!</dt> 
<dd>Yeah, we know.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
 Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;.
</pre>
