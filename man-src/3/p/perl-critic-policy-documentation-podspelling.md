---
title: "Perl::Critic::Policy::Documentation::PodSpelling(3)"
name: "perl-critic-policy-documentation-podspelling"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-podspelling/"
description: "Perl::Critic::Policy::Documentation::PodSpelling – Check your spelling."
---

<p>Perl::Critic::Policy::Documentation::PodSpelling – Check your spelling.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Did you write the documentation? Check.</p>
<p>Did you document all of the public methods? Check.</p>
<p>Is your documentation readable? Hmm...</p>
<p>Ideally, we'd like Perl::Critic to tell you when your documentation is inadequate. That's hard to code, though. So, inspired by Test::Spelling, this module checks the spelling of your POD. It does this by pulling the prose out of the code and passing it to an external spell checker. It skips over words you flagged to ignore. If the spell checker returns any misspelled words, this policy emits a violation.</p>
<p>If anything else goes wrong -- we can't locate the spell checking program or (gasp!) your module has no POD -- then this policy passes.</p>
<p>To add exceptions on a module-by-module basis, add &quot;stopwords&quot; as described in Pod::Spell. For example:</p>

<pre>    =for stopwords gibbles
    =head1 Gibble::Manip -- manipulate your gibbles
    =cut
</pre> <h2>CONFIGURATION</h2>
<p>This policy can be configured to tell which spell checker to use or to set a global list of spelling exceptions. To do this, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [Documentation::PodSpelling]
    spell_command = aspell list
    stop_words = gibbles foobar
    stop_words_file = some/path/with/stop/words.txt
</pre>
<p>The default spell command is &quot;aspell list&quot; and it is interpreted as a shell command. We parse the individual arguments via Text::ParseWords so feel free to use quotes around your arguments. If the executable path is an absolute file name, it is used as-is. If it is a relative file name, we employ File::Which to convert it to an absolute path via the &quot;PATH&quot; environment variable. As described in Pod::Spell and Test::Spelling, the spell checker must accept text on STDIN and print misspelled words one per line on STDOUT.</p>
<p>You can specify global stop words via the &quot;stop_words&quot; and &quot;stop_words_file&quot; options. The former is simply split up on whitespace. The latter is looked at line by line, with anything after an octothorp (&quot;#&quot;) removed and then leading and trailing whitespace removed. Silly example valid file contents:</p>

<pre>    # It's a comment!
    foo
    arglbargl    # Some other comment.
    bar
</pre>
<p>The values from &quot;stop_words&quot; and &quot;stop_words_file&quot; are merged together into a single list of exemptions.</p> <h2>NOTES</h2>
<p>A spell checking program is not included with Perl::Critic.</p>
<p>The results of failures for this policy can be confusing when <i>aspell</i> complains about words containing punctuation such as hyphens and apostrophes. In this situation <i>aspell</i> will often only emit part of the word that it thinks is misspelled. For example, if you ask <i>aspell</i> to check &quot;foobie-bletch&quot;, the output only complains about &quot;foobie&quot;. Unfortunately, you'll have to look through your POD to figure out what the real word that <i>aspell</i> is complaining about is. One thing to try is looking at the output of &quot;perl -MPod::Spell -e 'print Pod::Spell-&gt;new()-&gt;parse_from_file(&quot;lib/Your/Module.pm&quot;)'&quot; to see what is actually being checked for spelling.</p> <h2>PREREQUISITES</h2>
<p>This policy will disable itself if File::Which is not available.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
