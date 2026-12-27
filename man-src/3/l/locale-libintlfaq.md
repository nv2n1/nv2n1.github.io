---
title: "Locale::libintlFAQ(3)"
name: "locale-libintlfaq"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-libintlfaq/"
description: "Locale::TextDomain::FAQ – Frequently asked questions for libintl-perl"
---

<p>Locale::TextDomain::FAQ – Frequently asked questions for libintl-perl</p> <h2>DESCRIPTION</h2>
<p>This FAQ</p> <h2>QUESTIONS AND ANSWERS</h2> <h3>Why is libintl-perl so big? Why don't you use <b>Encode</b>(3pm) for character set conversion instead of rolling your own version?</h3>
<p><b>Encode</b>(3pm) requires at least Perl 5.7.x, whereas libintl-perl needs to be operational on Perl 5.004. Internally, libintl-perl uses <b>Encode</b>(3pm) if it is available.</p> <h3>Why do the gettext functions always unset the utf-8 flag on the strings it returns?</h3>
<p>Because the gettext functions do not know whether the string is encoded in utf-8 or not. Instead of taking guesses, it rather unsets the flag.</p> <h3>Can I set the utf-8 flag on strings returned by the gettext family of functions?</h3>
<p>Yes, but it is not recommended. If you absolutely want to do it, use the function bind_textdomain_filter in Locale::Messages for it.</p>
<p>The strings returned by gettext and friends are by default encoded in the preferred charset for the user's locale, but there is no portable way to find out, whether this is utf-8 or not. That means, you either have to enforce utf-8 as the output character set (by means of <b>bind_textdomain_codeset()</b> and/or the environment variable OUTPUT_CHARSET) and override the user preference, or you run the risk of marking strings as utf-8 which really aren't utf-8.</p>
<p>The whole concept behind that utf-8 flag introduced in Perl 5.6 is seriously broken, and the above described dilemma is a proof for that. The best thing you can do with that flag is get rid of it, and turn it off. Your code will benefit from it and become less error prone, more portable and faster.</p> <h3>Why do non-ASCII characters in my Gtk2 application look messed up?</h3>
<p>The Perl binding of Gtk2 has a design flaw. It expects all UI messages to be in UTF-8 and it also expects messages to be flagged as utf-8. The only solution for you is to enforce all your po files to be encoded in utf-8 (convert them manually, if you need to), and also enforce that charset in your application, regardless of the user's locale settings. Assumed that your textdomain is &quot;org.bar.foo&quot;, you have to code the following into your main module or script:</p>

<pre>  BEGIN {
      bind_textdomain_filter 'org.bar.foo', \&amp;turn_utf_8_on;
      bind_textdomain_codeset 'org.bar.foo', 'utf-8';
  }
</pre>
<p>See the File GTestRunner.pm of <b>Test::Unit::GTestRunner</b>(3pm) for details.</p> <h3>How do I interface Glade2 UI definitions with libintl-perl?</h3>
<p><b>Gtk2::GladeXML</b>(3pm) seems to ignore calls to <b>bind_textdomain()</b>. See the File GTestRunner.pm of <b>Test::Unit::GTestRunner</b>(3pm) for a possible solution.</p> <h3>Why does Locale::TextDomain use a double underscore? I am used to a single underscore from C or other languages.</h3>
<p>Function names that consist of exactly one non-alphanumerical character make the function automatically global in Perl. Besides, in Perl 6 the concatenation operator will be the underscore instead of the dot.</p> <h3>How do I switch languages or force a certain language independently from user settings read from the environment?</h3>
<p>The simple answer is:</p>

<pre>    use POSIX qw (setlocale LC_ALL);
    
    my $language = 'fr';
    my $country = 'FR';
    my $charset = 'iso-8859-1';
    setlocale LC_ALL, &quot;${language}_$country.$charset&quot;;
</pre>
<p>Sadly enough, this will fail in many cases. The problem is that locale identifiers are not standardized and are completely system-dependent. Not only their overall format, but also other details like case-sensitivity. Some systems are very forgiving about the system - for example normalizing charset descriptions - others very strict. In order to be reasonably platform independent, you should try a list of possible locale identifiers for your desired settings. This is about what I would try for achieving the above:</p>

<pre>   my @tries = qw (
        fr_FR.iso-8859-1 fr_FR.iso8859-1 fr_FR.iso88591
        fr_FR.ISO-8859-1 fr_FR.ISO8859-1 fr_FR.ISO88591
        fr.iso-8859-1 fr.iso8859-1 fr.iso88591
        fr.ISO-8859-1 fr.ISO8859-1 fr.ISO88591
        fr_FR
        French_France.iso-8859-1 French_France.iso8859-1 French_France.iso88591
        French_France.ISO-8859-1 French_France.ISO8859-1 French_France.ISO88591
        French.iso-8859-1 French.iso8859-1 French.iso88591
        French.ISO-8859-1 French.ISO8859-1 French.ISO88591
   );
   foreach my $try (@tries) {
        last if setlocale LC_ALL, $try;
   }
</pre>
<p>Set <b>Locale::Util</b>(3pm) for functions that help you with this.</p>
<p>Alternatively, you can force a certain language by setting the environment variables LANGUAGE, LANG and OUTPUT_CHARSET, but this is only guaranteed to work, if you use the pure Perl implementation of gettext (see the documentation for <b>select_package()</b> in <b>Locale::Messages</b>(3pm)). You would do the above like this:</p>

<pre>    use Locale::Messages qw (nl_putenv);
    # LANGUAGE is a colon separated list of languages.
    nl_putenv(&quot;LANGUAGE=fr_FR&quot;);
    # If LANGUAGE is set, LANG should be set to the primary language.
    # This is not needed for gettext, but for other parts of the system
    # it is.
    nl_putenv(&quot;LANG=fr_FR&quot;);
    # Force an output charset like this:
    nl_putenv(&quot;OUTPUT_CHARSET=iso-8859-1&quot;);
    setlocale (LC_MESSAGES, 'C');
</pre>
<p>These environment variables are GNU extensions, and they are also honored by libintl-perl. Still, you should always try to set the locale with setlocale for the catch-all category LC_ALL. If you miss to do so, your program's output maybe cluttered, mixing languages and charsets, if the system runs in a locale that is not compatible with your own language settings.</p>
<p>Remember that these environment variables are not guaranteed to work, if you use an XS version of gettext. In order to force usage of the pure Perl implementation, do the following:</p>

<pre>    Locale::Messages-&gt;select_package ('gettext_pp');
</pre>
<p>If you think, this is brain-damaged, you are right, but I cannot help you. Actually there should be a more flexible API than setlocale, but at the time of this writing there isn't. Until then, the recommentation goes like this:</p>

<pre>        1) Try setting LC_ALL with Locale::Util.
        2) If that does not succeed, either give up or ...
        3) Reset LC_MESSAGES to C/POSIX.
        4) Switch to pure Perl for gettext.
        5) Set the environment variables LANGUAGE, LANG,
           and OUTPUT_CHARSET to your desired values.
</pre> <h3>What is the advantage of libintl-perl over Locale::Maketext?</h3>
<p>Of course, I can only give my personal opinion as an answer.</p>
<p>Locale::Maketext claims to fix design flaws in gettext. These alleged design flaws, however, boil down to one pathological case which always has a workaround. But both programmers and translators pay this fix with an unnecessarily complicated interface.</p>
<p>The paramount advantage of libintl-perl is that it uses an approved technology and concept. Except for Java(tm) programs, this is the state-of-the-art concept for localizing Un*x software. Programmers that have already localized software in C, C++, C#, Python, PHP, or a number of other languages will feel instantly at home, when localizing software written in Perl with libintl-perl. The same holds true for the translators, because the files they deal with have exactly the same format as those for other programming languages. They can use the same set of tools, and even the commands they have to execute are the same.</p>
<p>With libintl-perl refactoring of the software is painless, even if you modify, add or delete translatable strings. The gettext tools are powerful enough to reduce the effort of the translators to the bare minimum. Maintaining the message catalogs of Locale::Maketext in larger scale projects, is IMHO unfeasible.</p>
<p>Editing the message catalogs of Locale::Maketext - they are really Perl modules - asks too much from most translators, unless they are programmers. The portable object (po) files used by libintl-perl have a simple syntax, and there are a bunch of specialized GUI editors for these files, that facilitate the translation process and hide most complexity from the user.</p>
<p>Furthermore, libintl-perl makes it possible to mix programming languages without a paradigm shift in localization. Without any special efforts, you can write a localized software that has modules written in C, modules in Perl, and builds a Gtk user interface with Glade. All translatable strings end up in one single message catalog.</p>
<p>Last but not least, the interface used by libintl-perl is plain simple: Prepend translatable strings with a double underscore, and you are done in most cases.</p> <h3>Why do single-quoted strings not work?</h3>
<p>You probably write something like this:</p>

<pre>    print __'Hello';
</pre>
<p>And you get an error message like &quot;Can't find string terminator &quot;'&quot; anywhere before EOF at ...&quot;, or even &quot;Bareword found where operator expected at ... Might be a runaway multi-line '' string starting on&quot;. The above line is (really!) essentially the same as writing:</p>

<pre>    print __::Hello';
</pre>
<p>A lesser know feature of Perl is that you can use a single quote (&quot;'&quot;) as the separator in packages instead of the double colon (&quot;:&quot;). What the Perl parser sees in the first example is a valid package name (&quot;__&quot;) followed by the separator (&quot;'&quot;), then another valid package name (&quot;Hello&quot;) followed by a lone single quote. It is therefore not a problem in libintl-perl but simple wrong Perl syntax. You have to correct alternatives:</p>

<pre>    print __ 'Hello';   # Insert a space to disambiguate.
</pre>
<p>Or use double-quotes:</p>

<pre>    print __&quot;Hello&quot;;
</pre>
<p>Thanks to Slavi Agafonkin for pointing me to the solution of this mystery.</p> <h3>What options should be used with xgettext?</h3>
<p>More precise, the question should be which '--keyword' and '--flag' options for xgettext should be used. All other options are completely dependent on your use-case.</p>
<p>If you are using Locale::Messages or Locale::Gettext for localizing Perl code, the default keywords and default flags built into xgettext are correct.</p>
<p>If you are using Locale::TextDomain you have to use a long plethora of command-line options for xgettext. Beginning with libintl-perl 1.28 you can use the library itself to produce these options:</p>

<pre>    perl -MLocale::TextDomain -e 'print Locale::TextDomain-&gt;options'
</pre>
<p>If you want to disable the use of the built-in default keywords, precede the output of the above command with '--keyword=&quot;&quot;'. That will reset the keywords for xgettext.</p> <h3>Why Isn't There A Function N_<b>_x()</b>, N_<b>_nx()</b>, or N_<b>_px()</b>?</h3>
<p>The sole purpose of these functions would be to set proper flags in the output of <b><a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</b>. You probably thought of something like this:</p>

<pre>    xgettext --keyword=N__x --flag=N__x:1:perl-brace-format filename.pl
</pre>
<p>First of all, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1) will <i>always</i> set the flag correctly if the argument to N__() <i>looks</i> like a brace format string.</p>
<p>Second, you can set any flag you want on the PO entry with a source code comment:</p>

<pre>   # xgettext: no-perl-brace-format
   my $msg = N__(&quot;Placeholders are enclosed in {curly} braces.&quot;);
</pre>
<p>When <b><a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</b> extracts the string, it will appear like this in the <i>.pot</i> file:</p>

<pre>    #: filename.pl:2304
    #, no-perl-brace-format
    msgid &quot;Placeholders are enclosed in {curly} braces.&quot;
    msgstr &quot;&quot;
</pre>
<p>No reason to pollute the namespace with N__x functions.</p>
