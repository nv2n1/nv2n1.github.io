---
title: "Locale::gettext_dumb(3)"
name: "locale-gettext_dumb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-gettext_dumb/"
description: "Locale::gettext_dumb – Locale unaware Implementation of Uniforum Message Translation"
---

<p>Locale::gettext_dumb – Locale unaware Implementation of Uniforum Message Translation</p> <h2>SYNOPSIS</h2>
<pre><code> use Locale::gettext_dumb qw(:locale_h :libintl_h);
 # Normally, you will not want to include this module directly but this way:
 use Locale::Messages;
 
 my $selected = Locale::Messages-&gt;select_package ('gettext_dumb');
 gettext $msgid;
 dgettext $domainname, $msgid;
 dcgettext $domainname, $msgid, LC_MESSAGES;
 ngettext $msgid, $msgid_plural, $count;
 dngettext $domainname, $msgid, $msgid_plural, $count;
 dcngettext $domainname, $msgid, $msgid_plural, $count, LC_MESSAGES;
 pgettext $msgctxt, $msgid;
 dpgettext $domainname, $msgctxt, $msgid;
 dcpgettext $domainname, $msgctxt, $msgid, LC_MESSAGES;
 npgettext $msgctxt, $msgid, $msgid_plural, $count;
 dnpgettext $domainname, $msgctxt, $msgid, $msgid_plural, $count;
 dcnpgettext $domainname, $msgctxt, $msgid, $msgid_plural, $count, LC_MESSAGES;
 textdomain $domainname;
 bindtextdomain $domainname, $directory;
 bind_textdomain_codeset $domainname, $encoding;
 my $category = LC_CTYPE;
 my $category = LC_NUMERIC;
 my $category = LC_TIME;
 my $category = LC_COLLATE;
 my $category = LC_MONETARY;
 my $category = LC_MESSAGES;
 my $category = LC_ALL;</code></pre><h2>DESCRIPTION</h2>
<p><b>IMPORTANT!</b> This module is experimental. It may not work as described!</p>
<p>The module <b>Locale::gettext_dumb</b> does exactly the same as <b>Locale::gettext_xs</b>(3pm) or <b>Locale::gettext_pp</b>(3pm).</p>
<p>While both other modules use <b>POSIX::setlocale()</b> to determine the currently selected locale, this backend only checks the environment variables LANGUAGE, LANG, LC_ALL, LC_MESSAGES (in that order), when it tries to locate a message catalog (a .mo file).</p>
<p>This class was introduced in libintl-perl 1.22.</p> <h2>USAGE</h2>
<p>This module should not be used for desktop software or scripts run locally. Why? If you use a message catalog for example in Danish in UTF-8 (da_DA.UTF8) but the system locale is set to Russian with KOI8-R (ru_RU.KOI8-R) you may produce invalid output, either invalid multi-byte sequences or invalid text, depending on how you look at it.</p>
<p>That will happen, when you mix output from <b>Locale::gettext_pp</b> with locale-dependent output from the operating system like the contents of the variable &quot;$!&quot;, date and time formatting functions (<b>localtime()</b>, <b>gmtime()</b>, <b>POSIX::strftime()</b> etc.), number formatting with <b>printf()</b> and friends, and so on.</p>
<p>A typical usage scenario looks like this:</p>
<p>You have a server application (for example a web application) that is supposed to display a fixed set of messages in many languages. If you want to do this with <b>Locale::gettext_xs</b>(3pm) or <b>Locale::gettext_pp</b>(3pm), you have to install the locale data for all of those languages. Otherwise, translating the messages will not work.</p>
<p>With <b>Locale::gettext_dumb</b>(3pm) you can relax these requirements, and display messages for all languages that you have mo files for.</p>
<p>On the other hand, you will soon reach limits with this approach. Almost any application requires more than bare translation of messages for localisation. You want to formatted dates and times, you want to display numbers in the correct formatting for the selected languages, and you may want to display system error messages (&quot;$!&quot;).</p>
<p>In practice, <b>Locale::gettext_dumb</b>(3pm) is still useful in these scenarios. Your users will have to live with the fact that the presented output is in different languages resp. for different locales, when &quot;their&quot; locale is not installed on your system.</p>
<p>More dangerous is mixing output in different character sets but that can be easily avoided. Simply make sure that <b>Locale::gettext_dump</b> uses UTF-8 (for example by setting the environment variable OUTPUT_CHARSET or by calling <b>bind_textdomain_codeset()</b>) and make sure that the system locale also uses UTF-8, for example &quot;en_US.UTF8&quot;. If that fails, switch to a locale that uses a subset of UTF-8. In practice that will be US-ASCII, the character set used by the default locale &quot;C&quot; resp. &quot;POSIX&quot;.</p>
<p>Your application will then to a certain extent mix output for different localisations resp. languages. But this is completely under your control.</p> <h2>EXAMPLE</h2>
<p>See above! Normally you should not use this module! However, let us assume you have read the warnings. In a web application you would do something like this:</p>

<pre>    use Locale::TextDomain qw (com.example.yourapp);
    use Locale::Messages qw (nl_putenv LC_ALL bindtextdomain
                             bind_textdomain_codeset);
    use Locale::Util qw (web_set_locale);
    use POSIX qw (setlocale);
    
    # First try to switch to the locale requested by the user.  If you
    # know it you can try to pass it to setlocale like this:
    #
    #   my $hardcoded_locale = 'fr_FR.UTF-8';
    #   my $success = POSIX::setlocale (LC_ALL, $hardcoded_locale);
    #
    # However, we try to let libintl-perl do a better job for us:
    my $success = web_set_locale $ENV{HTTP_ACCEPT_LANGUAGE},
                                 $ENV{HTTP_ACCEPT_CHARSET};
    # Note: If your application forces the use of UTF-8 for its output
    # you should pass 'UTF-8' as the second argument to web_set_locale
    # instead of $ENV{HTTP_ACCEPT_CHARSET}.
    
    if (!$success) {
        # Did not work.  Switch to the dumb interface of
        # Locale::Messages.
        Locale::Messages-&gt;select_package ('gettext_dumb');
        
        # And try to switch to a default locale:
        if (!setlocale (LC_ALL, 'en_US.UTF-8')) {
            # Still no luck.  Enforce at least US-ASCII:
            setlocale (LC_ALL, 'C');
        }
        bind_textdomain_codeset 'com.example.yourapp', 'utf-8';
    }
</pre>
<p>If your application forces the usage of UTF-8 you should ignore the environment variable</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::TextDomain</b>(3pm), <b>Locale::Messages</b>(3pm), <b>Encode</b>(3pm), <b>perllocale</b>(3pm), <b>POSIX</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3)</p>
