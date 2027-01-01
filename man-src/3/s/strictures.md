---
title: "strictures(3)"
name: "strictures"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strictures/"
description: "strictures – Turn on strict and make most warnings fatal"
---

<p>strictures – Turn on strict and make most warnings fatal</p> <h2>SYNOPSIS</h2>
<pre><code>  use strictures 2;</code></pre><p>is equivalent to</p><pre><code>  use strict;
  use warnings FATAL =&gt; 'all';
  use warnings NONFATAL =&gt; qw(
    exec
    recursion
    internal
    malloc
    newline
    experimental
    deprecated
    portable
  );
  no warnings 'once';</code></pre><p>except when called from a file which matches:</p><pre><code>  (caller)[1] =~ /^(?:t|xt|lib|blib)[\\\/]/</code></pre><p>and when either ".git", ".svn", ".hg", or ".bzr" is present in the current directory (with the intention of only forcing extra tests on the author side) -- or when ".git", ".svn", ".hg", or ".bzr" is present two directories up along with "dist.ini" (which would indicate we are in a "dzil test" operation, via Dist::Zilla) -- or when the "PERL_STRICTURES_EXTRA" environment variable is set, in which case it also does the equivalent of</p><pre><code>  no indirect 'fatal';
  no multidimensional;
  no bareword::filehandles;</code></pre><p>Note that "PERL_STRICTURES_EXTRA" may at some point add even more tests, with only a minor version increase, but any changes to the effect of "use strictures" in normal mode will involve a major version bump.</p><p>If any of the extra testing modules are not present, strictures will complain loudly, once, via warn(), and then shut up. But you really should consider installing them, they're all great anti-footgun tools.</p><h2>DESCRIPTION</h2>
<p>I've been writing the equivalent of this module at the top of my code for about a year now. I figured it was time to make it shorter.</p>
<p>Things like the importer in &quot;use Moose&quot; don't help me because they turn warnings on but don't make them fatal -- which from my point of view is useless because I want an exception to tell me my code isn't warnings-clean.</p>
<p>Any time I see a warning from my code, that indicates a mistake.</p>
<p>Any time my code encounters a mistake, I want a crash -- not spew to STDERR and then unknown (and probably undesired) subsequent behaviour.</p>
<p>I also want to ensure that obvious coding mistakes, like indirect object syntax (and not so obvious mistakes that cause things to accidentally compile as such) get caught, but not at the cost of an XS dependency and not at the cost of blowing things up on another machine.</p>
<p>Therefore, strictures turns on additional checking, but only when it thinks it's running in a test file in a VCS checkout -- although if this causes undesired behaviour this can be overridden by setting the &quot;PERL_STRICTURES_EXTRA&quot; environment variable.</p>
<p>If additional useful author side checks come to mind, I'll add them to the &quot;PERL_STRICTURES_EXTRA&quot; code path only -- this will result in a minor version increase (e.g. 1.000000 to 1.001000 (1.1.0) or similar). Any fixes only to the mechanism of this code will result in a sub-version increase (e.g. 1.000000 to 1.000001 (1.0.1)).</p> <h2>CATEGORY SELECTIONS</h2>
<p>strictures does not enable fatal warnings for all categories.</p>
<dl> 
<dt>exec</dt> 
<dd>Includes a warning that can cause your program to continue running unintentionally after an internal fork. Not safe to fatalize.</dd> 
<dt>recursion</dt> 
<dd>Infinite recursion will end up overflowing the stack eventually anyway.</dd> 
<dt>internal</dt> 
<dd>Triggers deep within perl, in places that are not safe to trap.</dd> 
<dt>malloc</dt> 
<dd>Triggers deep within perl, in places that are not safe to trap.</dd> 
<dt>newline</dt> 
<dd>Includes a warning for using stat on a valid but suspect filename, ending in a newline.</dd> 
<dt>experimental</dt> 
<dd>Experimental features are used intentionally.</dd> 
<dt>deprecated</dt> 
<dd>Deprecations will inherently be added to in the future in unexpected ways, so making them fatal won't be reliable.</dd> 
<dt>portable</dt> 
<dd>Doesn't indicate an actual problem with the program, only that it may not behave properly if run on a different machine.</dd> 
<dt>once</dt> 
<dd>Can't be fatalized. Also triggers very inconsistently, so we just disable it.</dd>
</dl> <h2>VERSIONS</h2>
<p>Depending on the version of strictures requested, different warnings will be enabled. If no specific version is requested, the current version's behavior will be used. Versions can be requested using perl's standard mechanism:</p>

<pre>  use strictures 2;
</pre>
<p>Or, by passing in a &quot;version&quot; option:</p>

<pre>  use strictures version =&gt; 2;
</pre> <h3>VERSION 2</h3>
<p>Equivalent to:</p>

<pre>  use strict;
  use warnings FATAL =&gt; 'all';
  use warnings NONFATAL =&gt; qw(
    exec
    recursion
    internal
    malloc
    newline
    experimental
    deprecated
    portable
  );
  no warnings 'once';
  # and if in dev mode:
  no indirect 'fatal';
  no multidimensional;
  no bareword::filehandles;
</pre>
<p>Additionally, any warnings created by modules using warnings::register or warnings::register_categories() will not be fatalized.</p> <h3>VERSION 1</h3>
<p>Equivalent to:</p>

<pre>  use strict;
  use warnings FATAL =&gt; 'all';
  # and if in dev mode:
  no indirect 'fatal';
  no multidimensional;
  no bareword::filehandles;
</pre> <h2>METHODS</h2> <h3>import</h3>
<p>This method does the setup work described above in &quot;DESCRIPTION&quot;. Optionally accepts a &quot;version&quot; option to request a specific version's behavior.</p> <h3>VERSION</h3>
<p>This method traps the &quot;strictures-&gt;VERSION(1)&quot; call produced by a use line with a version number on it and does the version check.</p> <h2>EXTRA TESTING RATIONALE</h2>
<p>Every so often, somebody complains that they're deploying via &quot;git pull&quot; and that they don't want strictures to enable itself in this case -- and that setting &quot;PERL_STRICTURES_EXTRA&quot; to 0 isn't acceptable (additional ways to disable extra testing would be welcome but the discussion never seems to get that far).</p>
<p>In order to allow us to skip a couple of stages and get straight to a productive conversation, here's my current rationale for turning the extra testing on via a heuristic:</p>
<p>The extra testing is all stuff that only ever blows up at compile time; this is intentional. So the oft-raised concern that it's different code being tested is only sort of the case -- none of the modules involved affect the final optree to my knowledge, so the author gets some additional compile time crashes which he/she then fixes, and the rest of the testing is completely valid for all environments.</p>
<p>The point of the extra testing -- especially &quot;no indirect&quot; -- is to catch mistakes that newbie users won't even realise are mistakes without help. For example,</p>

<pre>  foo { ... };
</pre>
<p>where foo is an &amp; prototyped sub that you forgot to import -- this is pernicious to track down since all <i>seems</i> fine until it gets called and you get a crash. Worse still, you can fail to have imported it due to a circular require, at which point you have a load order dependent bug which I've seen before now <i>only</i> show up in production due to tiny differences between the production and the development environment. I wrote &lt;http://shadow.cat/blog/matt-s-trout/indirect-but-still-fatal/&gt; to explain this particular problem before strictures itself existed.</p>
<p>As such, in my experience so far strictures' extra testing has <i>avoided</i> production versus development differences, not caused them.</p>
<p>Additionally, strictures' policy is very much &quot;try and provide as much protection as possible for newbies -- who won't think about whether there's an option to turn on or not&quot; -- so having only the environment variable is not sufficient to achieve that (I get to explain that you need to add &quot;use strict&quot; at least once a week on freenode #perl -- newbies sometimes completely skip steps because they don't understand that that step is important).</p>
<p>I make no claims that the heuristic is perfect -- it's already been evolved significantly over time, especially for 1.004 where we changed things to ensure it only fires on files in your checkout (rather than strictures-using modules you happened to have installed, which was just silly). However, I hope the above clarifies why a heuristic approach is not only necessary but desirable from a point of view of providing new users with as much safety as possible, and will allow any future discussion on the subject to focus on &quot;how do we minimise annoyance to people deploying from checkouts intentionally&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>indirect</li> <li>multidimensional</li> <li>bareword::filehandles</li>
</ul> <h2>COMMUNITY AND SUPPORT</h2> <h3>IRC channel</h3>
<p>irc.perl.org #toolchain</p>
<p>(or bug 'mst' in query on there or freenode)</p> <h3>Git repository</h3>
<p>Gitweb is on http://git.shadowcat.co.uk/ and the clone URL is:</p>

<pre>  git clone git://git.shadowcat.co.uk/p5sagit/strictures.git
</pre>
<p>The web interface to the repository is at:</p>

<pre>  http://git.shadowcat.co.uk/gitweb/gitweb.cgi?p=p5sagit/strictures.git
</pre> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Karen Etheridge (cpan:ETHER) &lt;ether@cpan.org&gt;</p>
<p>Mithaldu - Christian Walde (cpan:MITHALDU) &lt;walde.christian@gmail.com&gt;</p>
<p>haarg - Graham Knop (cpan:HAARG) &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 the strictures &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
