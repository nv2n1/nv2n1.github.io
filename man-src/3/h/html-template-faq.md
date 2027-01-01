---
title: "HTML::Template::FAQ(3)"
name: "html-template-faq"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-faq/"
description: "HTML::Template::FAQ – Frequently Asked Questions about HTML::Template"
---

<p>HTML::Template::FAQ – Frequently Asked Questions about HTML::Template</p> <h2>SYNOPSIS</h2>
<p>In the interest of greater understanding I've started a FAQ section of the perldocs. Please look in here before you send me email.</p><h2>FREQUENTLY ASKED QUESTIONS</h2> <h3>Is there a place to go to discuss HTML::Template and/or get help?</h3>
<p>There's a mailing-list for discussing HTML::Template at html-template-users@lists.sourceforge.net. Join at:</p>

<pre>   http://lists.sourceforge.net/lists/listinfo/html-template-users
</pre>
<p>If you just want to get email when new releases are available you can join the announcements mailing-list here:</p>

<pre>    http://lists.sourceforge.net/lists/listinfo/html-template-announce
</pre> <h3>Is there a searchable archive for the mailing-list?</h3>
<p>Yes, you can find an archive of the SourceForge list here:</p>

<pre>    http://dir.gmane.org/gmane.comp.lang.perl.modules.html-template
</pre> <h3>I want support for &lt;TMPL_XXX&gt;! How about it?</h3>
<p>Maybe. I definitely encourage people to discuss their ideas for HTML::Template on the mailing list. Please be ready to explain to me how the new tag fits in with HTML::Template's mission to provide a fast, lightweight system for using HTML templates.</p>
<p>NOTE: Offering to program said addition and provide it in the form of a patch to the most recent version of HTML::Template will definitely have a softening effect on potential opponents!</p> <h3>I found a bug, can you fix it?</h3>
<p>That depends. Did you send me the VERSION of HTML::Template, a test script and a test template? If so, then almost certainly.</p>
<p>If you're feeling really adventurous, HTML::Template is publicly available on GitHub (https://github.com/mpeters/html-template). Please feel free to fork it and send me a pull request with any changes you have.</p> <h3>&lt;TMPL_VAR&gt;s from the main template aren't working inside a &lt;TMPL_LOOP&gt;! Why?</h3>
<p>This is the intended behavior. &quot;&lt;TMPL_LOOP&gt;&quot; introduces a separate scope for &quot;&lt;TMPL_VAR&gt;s&quot; much like a subroutine call in Perl introduces a separate scope for &quot;my&quot; variables.</p>
<p>If you want your &quot;&lt;TMPL_VAR&gt;&quot;s to be global you can set the &quot;global_vars&quot; option when you call new(). See above for documentation of the &quot;global_vars&quot; new() option.</p> <h3>How can I pre-load my templates using cache-mode and mod_perl?</h3>
<p>Add something like this to your startup.pl:</p>

<pre>    use HTML::Template;
    use File::Find;
    print STDERR &quot;Pre-loading HTML Templates...\n&quot;;
    find(
        sub {
            return unless /\.tmpl$/;
            HTML::Template-&gt;new(
                filename =&gt; &quot;$File::Find::dir/$_&quot;,
                cache    =&gt; 1,
            );
        },
        '/path/to/templates',
        '/another/path/to/templates/'
    );
</pre>
<p>Note that you'll need to modify the &quot;return unless&quot; line to specify the extension you use for your template files - I use <i>.tmpl</i>, as you can see. You'll also need to specify the path to your template files.</p>
<p>One potential problem: the <i>/path/to/templates/</i> must be <b>EXACTLY</b> the same path you use when you call &quot;HTML::Template-&gt;new()&quot;. Otherwise the cache won't know they're the same file and will load a new copy - instead getting a speed increase, you'll double your memory usage. To find out if this is happening set &quot;cache_debug =&quot; 1&gt; in your application code and look for &quot;CACHE MISS&quot; messages in the logs.</p> <h3>What characters are allowed in TMPL_* names?</h3>
<p>Numbers, letters, '.', '/', '+', '-' and '_'.</p> <h3>How can I execute a program from inside my template?</h3>
<p>Short answer: you can't. Longer answer: you shouldn't since this violates the fundamental concept behind HTML::Template - that design and code should be separate.</p>
<p>But, inevitably some people still want to do it. If that describes you then you should take a look at HTML::Template::Expr. Using HTML::Template::Expr it should be easy to write a run_program() function. Then you can do awful stuff like:</p>

<pre>    &lt;tmpl_var expr=&quot;run_program('foo.pl')&quot;&gt;
</pre>
<p>Just, please, don't tell me about it. I'm feeling guilty enough just for writing HTML::Template::Expr in the first place.</p> <h3>What's the best way to create a &lt;select&gt; form element using HTML::Template?</h3>
<p>There is much disagreement on this issue. My personal preference is to use CGI.pm's excellent popup_menu() and scrolling_list() functions to fill in a single &quot;&lt;tmpl_var select_foo&gt;&quot; variable.</p>
<p>To some people this smacks of mixing HTML and code in a way that they hoped HTML::Template would help them avoid. To them I'd say that HTML is a violation of the principle of separating design from programming. There's no clear separation between the programmatic elements of the &quot;&lt;form&gt;&quot; tags and the layout of the &quot;&lt;form&gt;&quot; tags. You'll have to draw the line somewhere - clearly the designer can't be entirely in charge of form creation.</p>
<p>It's a balancing act and you have to weigh the pros and cons on each side. It is certainly possible to produce a &quot;&lt;select&gt;&quot; element entirely inside the template. What you end up with is a rat's nest of loops and conditionals. Alternately you can give up a certain amount of flexibility in return for vastly simplifying your templates. I generally choose the latter.</p>
<p>Another option is to investigate HTML::FillInForm which some have reported success using to solve this problem.</p>
