---
title: "Locale::Messages(3)"
name: "locale-messages"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-messages/"
description: "Locale::Messages – Gettext Like Message Retrieval"
---

<p>Locale::Messages – Gettext Like Message Retrieval</p> <h2>SYNOPSIS</h2>
<pre><code> use Locale::Messages qw(:locale_h :libintl_h);
 gettext $msgid;
 dgettext $textdomain, $msgid;
 dcgettext $textdomain, $msgid, LC_MESSAGES;
 ngettext $msgid, $msgid_plural, $count;
 dngettext $textdomain, $msgid, $msgid_plural, $count;
 dcngettext $textdomain, $msgid, $msgid_plural, $count, LC_MESSAGES;
 pgettext $msgctxt, $msgid;
 dpgettext $textdomain, $msgctxt, $msgid;
 dcpgettext $textdomain, $msgctxt, $msgid, LC_MESSAGES;
 npgettext $msgctxt, $msgid, $msgid_plural, $count;
 dnpgettext $textdomain, $msgctxt, $msgid, $msgid_plural, $count;
 dcnpgettext $textdomain, $msgctxt, $msgid, $msgid_plural, $count, LC_MESSAGES;
 textdomain $textdomain;
 bindtextdomain $textdomain, $directory;
 bind_textdomain_codeset $textdomain, $encoding;
 bind_textdomain_filter $textdomain, \&amp;filter, $data;
 turn_utf_8_on ($variable);
 turn_utf_8_off ($variable);
 nl_putenv ('OUTPUT_CHARSET=koi8-r');
 my $category = LC_CTYPE;
 my $category = LC_NUMERIC;
 my $category = LC_TIME;
 my $category = LC_COLLATE;
 my $category = LC_MONETARY;
 my $category = LC_MESSAGES;
 my $category = LC_ALL;</code></pre><h2>DESCRIPTION</h2>
<p>The module <b>Locale::Messages</b> is a wrapper around the interface to message translation according to the Uniforum approach that is for example used in GNU gettext and Sun's Solaris. It is intended to allow <b>Locale::Messages</b>(3) to switch between different implementations of the lower level libraries but this is not yet implemented.</p>
<p>Normally you should not use this module directly, but the high level interface <b>Locale::TextDomain</b>(3) that provides a much simpler interface. This description is therefore deliberately kept brief. Please refer to the GNU gettext documentation available at &lt;http://www.gnu.org/manual/gettext/&gt; for in-depth and background information on the topic.</p>
<p>The lower level module <b>Locale::gettext_pp</b>(3) provides the Perl implementation of <b>gettext()</b> and related functions.</p> <h2>FUNCTIONS</h2>
<p>The module exports by default nothing. Every function has to be imported explicitly or via an export tag (&quot;EXPORT TAGS&quot;).</p>
<dl> 
<dt><b>gettext MSGID</b></dt> 
<dd>Returns the translation for <b>MSGID</b>. Example:  <pre>    print gettext &quot;Hello World!\n&quot;;
    </pre> <p>If no translation can be found, the unmodified <b>MSGID</b> is returned, i. e. the function can <i>never</i> fail, and will <i>never</i> mess up your original message.</p> <p>Note for Perl 5.6 and later: The returned string will <i>always</i> have the UTF-8 flag off by default. See the documentation for function <b>bind_textdomain_filter()</b> for a way to change this behavior.</p> <p>One common mistake is this:</p>  <pre>    print gettext &quot;Hello $name!&quot;;
    </pre> <p>Perl will interpolate the variable $name <i>before</i> the function will see the string. Unless the corresponding message catalog contains a message &quot;Hello Tom!&quot;, &quot;Hello Dick!&quot; or &quot;Hello Harry!&quot;, no translation will be found.</p> <p>Using <b>printf()</b> and friends has its own problems:</p>  <pre>    print sprintf (gettext (&quot;This is the %s %s.&quot;), $color, $thing);
    </pre> <p>(The example is stupid because neither color nor thing will get translated here ...).</p> <p>In English the adjective (the color) will precede the noun, many other languages (for example French or Italian) differ here. The translator of the message may therefore have a hard time to find a translation that will still work and not sound stupid in the target language. Many C implementations of <b>printf()</b> allow one to change the order of the arguments, and a French translator could then say:</p>  <pre>    &quot;C'est le %2$s %1$s.&quot;
    </pre> <p>Perl <b>printf()</b> implements this feature as of version 5.8 or better. Consequently you can only use it, if you are sure that your software will run with Perl 5.8 or a later version.</p> <p>Another disadvantage of using <b>printf()</b> is its cryptic syntax (maybe not for you but translators of your software may have their own opinion).</p> <p>See the description of the function &quot;__x()&quot; in <b>Locale::TextDomain</b>(3) for a much better way to get around this problem.</p> <p>Non-ASCII message ids ...</p> <p>You should note that the function (and all other similar functions in this module) does a bytewise comparison of the <b>MSGID</b> for the lookup in the translation catalog, no matter whether obscure utf-8 flags are set on it, whether the string looks like utf-8, whether the <b>utf8</b>(3pm) pragma is used, or whatever other weird method past or future <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) versions invent for guessing character sets of strings.</p> <p>Using other than us-ascii characters in Perl source code is a call for trouble, a compatibility nightmare. Furthermore, GNU gettext only lately introduced support for non-ascii character sets in sources, and support for this feature may not be available everywhere. If you absolutely want to use <b>MSGID</b>s in non-ascii character sets, it is wise to choose utf-8. This will minimize the risk that <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) itself will mess with the strings, and it will also be a guaranty that you can later translate your project into arbitrary target languages.</p> <p>Other character sets can theoretically work. Yet, using another character set in the Perl source code than the one used in your message catalogs will <b>never</b> work, since the lookup is done bytewise, and all strings with non-ascii characters will not be found.</p> <p>Even if you have solved all these problems, there is still one show stopper left: The gettext runtime API lacks a possibility to specify the character set of the source code (including the original strings). Consequently - in absence of a hint for the input encoding - strings without a translation are not subject to output character set conversion. In other words: If the (non-determinable) output character set differs from the character set used in the source code, output can be a mixture of two character sets. There is no point in trying to address this problem in the pure Perl version of the gettext functions. because breaking compatibility between the Perl and the C version is a price too high to pay.</p> <p>This all boils down to: Only use ASCII characters in your translatable strings!</p> </dd> 
<dt><b>dgettext TEXTDOMAIN, MSGID</b></dt> 
<dd>Like <b>gettext()</b>, but retrieves the message for the specified <b>TEXTDOMAIN</b> instead of the default domain. In case you wonder what a textdomain is, you should really read on with <b>Locale::TextDomain</b>(3).</dd> 
<dt><b>dcgettext TEXTDOMAIN, MSGID, CATEGORY</b></dt> 
<dd>Like <b>dgettext()</b> but retrieves the message from the specified <b>CATEGORY</b> instead of the default category &quot;LC_MESSAGES&quot;.</dd> 
<dt><b>ngettext MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>Retrieves the correct translation for <b>COUNT</b> items. In legacy software you will often find something like:  <pre>    print &quot;$count file(s) deleted.\n&quot;;
    </pre> <p>or</p>  <pre>    printf &quot;$count file%s deleted.\n&quot;, $count == 1 ? '' : 's';
    </pre> <p>The first example looks awkward, the second will only work in English and languages with similar plural rules. Before <b>ngettext()</b> was introduced, the best practice for internationalized programs was:</p>  <pre>    if ($count == 1) {
        print gettext &quot;One file deleted.\n&quot;;
    } else {
        printf gettext &quot;%d files deleted.\n&quot;;
    }
    </pre> <p>This is a nuisance for the programmer and often still not sufficient for an adequate translation. Many languages have completely different ideas on numerals. Some (French, Italian, ...) treat 0 and 1 alike, others make no distinction at all (Japanese, Korean, Chinese, ...), others have two or more plural forms (Russian, Latvian, Czech, Polish, ...). The solution is:</p>  <pre>    printf (ngettext (&quot;One file deleted.\n&quot;,
                     &quot;%d files deleted.\n&quot;,
                     $count), # argument to ngettext!
            $count);          # argument to printf!
    </pre> <p>In English, or if no translation can be found, the first argument (<b>MSGID</b>) is picked if $count is one, the second one otherwise. For other languages, the correct plural form (of 1, 2, 3, 4, ...) is automatically picked, too. You don't have to know anything about the plural rules in the target language, <b>ngettext()</b> will take care of that.</p> <p>This is most of the time sufficient but you will have to prove your creativity in cases like</p>  <pre>    printf &quot;%d file(s) deleted, and %d file(s) created.\n&quot;;
    </pre> </dd> 
<dt><b>dngettext TEXTDOMAIN, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>Like <b>ngettext()</b> but retrieves the translation from the specified textdomain instead of the default domain.</dd> 
<dt><b>dcngettext TEXTDOMAIN, MSGID, MSGID_PLURAL, COUNT, CATEGORY</b></dt> 
<dd>Like <b>dngettext()</b> but retrieves the translation from the specified category, instead of the default category &quot;LC_MESSAGES&quot;.</dd> 
<dt><b>pgettext MSGCTXT, MSGID</b></dt> 
<dd>Returns the translation of MSGID, given the context of MSGCTXT. <p>Both items are used as a unique key into the message catalog.</p> <p>This allows the translator to have two entries for words that may translate to different foreign words based on their context. For example, the word &quot;View&quot; may be a noun or a verb, which may be used in a menu as File-&gt;View or View-&gt;Source.</p>  <pre>    pgettext &quot;Verb: To View&quot;, &quot;View\n&quot;;
    pgettext &quot;Noun: A View&quot;, &quot;View\n&quot;;
    </pre> <p>The above will both lookup different entries in the message catalog.</p> <p>A typical usage are GUI programs. Imagine a program with a main menu and the notorious &quot;Open&quot; entry in the &quot;File&quot; menu. Now imagine, there is another menu entry Preferences-&gt;Advanced-&gt;Policy where you have a choice between the alternatives &quot;Open&quot; and &quot;Closed&quot;. In English, &quot;Open&quot; is the adequate text at both places. In other languages, it is very likely that you need two different translations. Therefore, you would now write:</p>  <pre>    pgettext &quot;File|&quot;, &quot;Open&quot;;
    pgettext &quot;Preferences|Advanced|Policy&quot;, &quot;Open&quot;;
    </pre> <p>In English, or if no translation can be found, the second argument (MSGID) is returned.</p> <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>dpgettext TEXTDOMAIN, MSGCTXT, MSGID</b></dt> 
<dd>Like <b>pgettext()</b>, but retrieves the message for the specified <b>TEXTDOMAIN</b> instead of the default domain. <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>dcpgettext TEXTDOMAIN, MSGCTXT, MSGID, CATEGORY</b></dt> 
<dd>Like <b>dpgettext()</b> but retrieves the message from the specified <b>CATEGORY</b> instead of the default category &quot;LC_MESSAGES&quot;. <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>npgettext MSGCTXT, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>Like <b>ngettext()</b> with the addition of context as in <b>pgettext()</b>. <p>In English, or if no translation can be found, the second argument (MSGID) is picked if $count is one, the third one otherwise.</p> <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>dnpgettext TEXTDOMAIN, MSGCTXT, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>Like <b>npgettext()</b> but retrieves the translation from the specified textdomain instead of the default domain. <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>dcnpgettext TEXTDOMAIN, MSGCTXT, MSGID, MSGID_PLURAL, COUNT, CATEGORY</b></dt> 
<dd>Like <b>dnpgettext()</b> but retrieves the translation from the specified category, instead of the default category &quot;LC_MESSAGES&quot;. <p>The function was introduced with libintl-perl version 1.17.</p> </dd> 
<dt><b>textdomain TEXTDOMAIN</b></dt> 
<dd>Sets the default textdomain (initially 'messages').</dd> 
<dt><b>bindtextdomain TEXTDOMAIN, DIRECTORY</b></dt> 
<dd>Binds <b>TEXTDOMAIN</b> to <b>DIRECTORY</b>. Huh? An example:  <pre>    bindtextdomain &quot;my-package&quot;, &quot;./mylocale&quot;;
    </pre> <p>Say, the selected locale (actually the selected locale for category &quot;LC_MESSAGES&quot;) of the program is 'fr_CH', then the message catalog will be expected in <i>./mylocale/fr_CH/LC_MESSAGES/my-package.mo</i>.</p> </dd> 
<dt><b>bind_textdomain_codeset TEXTDOMAIN, ENCODING</b></dt> 
<dd>Sets the output encoding for <b>TEXTDOMAIN</b> to <b>ENCODING</b>.</dd> 
<dt><b>bind_textdomain_filter TEXTDOMAN, CODEREF, DATA</b></dt> 
 
<dt><b>bind_textdomain_filter TEXTDOMAN, CODEREF</b></dt> 
<dd>By default, Locale::Messages will turn the utf-8 flag of all returned messages off. If you want to change this behavior, you can pass a reference to a subroutine that does different things - for example turn the utf-8 flag on, or leave it untouched. The callback function will be called with <b>DATA</b> as the first, and the possibly translated string as the second argument. It should return the possibly modified string. <p>If you want an object method to be called, pass the object itself in the data parameter and write a wrapper function. Example:</p>  <pre>    sub wrapper { 
        my ($string, $obj) = @_;
 
        $obj-&gt;filterMethod ($string);
    }
    my $obj = MyPackage-&gt;new;
    bind_textdomain_filter ('mydomain', \&amp;wrapper, $obj);
    </pre> <p>The function cannot fail and always returns a true value.</p> <p><b>Attention:</b> If you use the function for setting the utf-8 flag, it is <b>your</b> responsibility to ensure that the output is really utf-8. You should only use it, if you have set the environment variable <b>OUTPUT_CHARSET</b> to &quot;utf-8&quot;. Additionally you should call <b>bind_textdomain_codeset()</b> with &quot;utf-8&quot; as the second argument.</p> <p>Steven Haryanto has written a module <b>Locale::TextDomain::UTF8</b>(3pm) that addresses the same problem.</p> <p>This function has been introduced in libintl-perl 1.16 and it is <b>not</b> part of the standard gettext API.</p> </dd> 
<dt><b>turn_utf_8_on VARIABLE</b></dt> 
<dd>Returns VARIABLE but with the UTF-8 flag (only known in Perl &gt;=5.6) guaranteed to be turned on. This function does not really fit into the module, but it is often handy nevertheless. <p>The flag does <b>not</b> mean that the string is in fact valid utf-8!</p> <p>The function was introduced with libintl-perl version 1.16.</p> </dd> 
<dt><b>turn_utf_8_off VARIABLE</b></dt> 
<dd>Returns VARIABLE but with the UTF-8 flag (only known in Perl &gt;=5.6) guaranteed to be turned off. This function does not really fit into the module, but it is often handy nevertheless. <p>The function was introduced with libintl-perl version 1.07.</p> </dd> 
<dt><b>select_package PACKAGE</b></dt> 
<dd>By default, <b>Locale::Messages</b> will try to load the XS version of the gettext implementation, i. e. <b>Locale::gettext_xs</b>(3) and will fall back to the pure Perl implementation <b>Locale::gettext_pp</b>(3). You can override this behavior by passing the string &quot;gettext_pp&quot; or &quot;gettext_xs&quot; to the function <b>select_package()</b>. Passing &quot;gettext_pp&quot; here, will prefer the pure Perl implementation. <p>You will normally want to use that in a BEGIN block of your main script.</p> <p>The function was introduced with libintl-perl version 1.03 and is not part of the standard gettext API.</p> <p>Beginning with version 1.22 you can pass other package names than &quot;gettext_pp&quot; or &quot;gettext_xs&quot; and use a completely different backend. It is the caller's responsibility to make sure that the selected package offers the same interface as the two standard packages.</p> <p>One package that offers that functionality is <b>Locale::gettext_dumb</b>(3pm).</p> </dd> 
<dt><b>nl_putenv ENVSPEC</b></dt> 
<dd>Resembles the ANSI C <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3) function. The sole purpose of this function is to work around some ideosyncrasies in the environment processing of Windows systems. If you want to portably set or unset environment variables, use this function instead of directly manipulating %ENV. <p>The argument <b>ENVSPEC</b> may have three different forms.</p> </dd>
</dl> <dl> 
<dt><b>LANGUAGE=fr_CH</b></dt> 
<dd>This would set the environment variable &quot;LANGUAGE&quot; to &quot;fr_CH&quot;.</dd> 
<dt><b>LANGUAGE=</b></dt> 
<dd>Normally, this will set the environment variable &quot;LANGUAGE&quot; to an empty string. Under Windows, however, the environment variable will be deleted instead (and is no longer present in %ENV). Since within libintl-perl empty environment variables are useless, consider this usage as deprecated.</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>This will delete the environment variable <b>LANGUAGE</b>. If you are familiar with the brain-damaged implementation of <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3) (resp. <b>_putenv()</b>) in the so-called standard C library of MS-Windows, you may suspect that this is an invalid argument. This is not the case! Passing a variable name not followed by an equal sign will always delete the variable, no matter which operating system you use.</dd>
</dl> <p>The function returns true for success, and false for failure. Possible reasons for failure are an invalid syntax or - only under Windows - failure to allocate space for the new environment entry ($! will be set accordingly in this case).</p>
<p>Why all this hassle? The 32-bit versions of MS-DOS (currently Windows 95/98/ME/NT/2000/XP/CE/.NET) maintain two distinct blocks of environment variables per process. Which block is considered the &quot;correct&quot; environment is a compile-time option of the Perl interpreter. Unfortunately, if you have build the XS version <b>Locale::gettext_xs</b>(3) under Windows, the underlying library may use a different environment block, and changes you make to %ENV may not be visible to the library.</p>
<p>The function <b>nl_putenv()</b> is mostly a funny way of saying</p>

<pre>    LANGUAGE=some_value
</pre>
<p>but it does its best, to pass this information to the gettext library. Under other operating systems than Windows, it only operates on %ENV, under Windows it will call the C library function <b>_putenv()</b> (after doing some cleanup to its arguments), before manipulating %ENV.</p>
<p>Please note, that your %ENV is updated by <b>nl_putenv()</b> automatically.</p>
<p>The function has been introduced in libintl-perl version 1.10.</p> <dl> 
<dt>setlocale</dt> 
<dd>Modifies and queries program's locale, see the documentation for <b>setlocale()</b> in <b>POSIX</b>(3pm) instead. <p>On some systems, when using GNU gettext, a call from C to <b>setlocale()</b> is - with the help of the C preprocessor - really a call to <b>libintl_setlocale()</b>, which is in turn a wrapper around the system <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3). Failure to call <b>libintl_setlocale()</b> may lead to certain malfunctions. On such systems, <b>Locale::Messages::setlocale()</b> will call the wrapper <b>libintl_setlocale()</b>. If you want to avoid problems, you should therefore always call the <b>setlocale()</b> implementation in <b>Locale::Messages</b>(3pm).</p> <p>See &lt;https://rt.cpan.org/Public/Bug/Display.html?id=83980&gt; or &lt;https://savannah.gnu.org/bugs/?38162&gt;, and &lt;https://savannah.gnu.org/bugs/?func=detailitem&amp;item_id=44645&gt; for a discussion of the problem.</p> <p>The function has been introduced in libintl-perl version 1.24.</p> </dd>
</dl> <h2>CONSTANTS</h2>
<p>You can (maybe) get the same constants from <b>POSIX</b>(3); see there for a detailed description</p>
<dl> 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_MESSAGES</b></dt> 
<dd>This locale category was the reason that these constants from <b>POSIX</b>(3) were included here. Even if it was present in your systems C include file <i>locale.h</i>, it was not provided by <b>POSIX</b>(3). Perl 5.8 and later seems to export the constant if available, although it is not documented in <b>POSIX</b>(3). <p><b>Locale::Messages</b>(3) makes an attempt to guess the value of this category for all systems, and assumes the arbitrary value 1729 otherwise.</p> </dd> 
<dt><b>LC_ALL</b></dt> 
<dd>If you specify the category <b>LC_ALL</b> as the first argument to <b>POSIX::setlocale()</b>, <i>all</i> locale categories will be affected at once.</dd>
</dl> <h2>EXPORT TAGS</h2>
<p>The module does not export anything unless explicitly requested. You can import groups of functions via two tags:</p>
<dl> 
<dt><b>use Locale::Messages (':locale_h')</b></dt> 
<dd>Imports the functions that are normally defined in the C include file <i>locale.h</i>:</dd>
</dl> <dl> 
<dt><b>gettext()</b></dt> 
 
<dt><b>dgettext()</b></dt> 
 
<dt><b>dcgettext()</b></dt> 
 
<dt><b>ngettext()</b></dt> 
 
<dt><b>dngettext()</b></dt> 
 
<dt><b>dcngettext()</b></dt> 
 
<dt><b>pgettext()</b></dt> 
 
<dt><b>dpgettext()</b></dt> 
 
<dt><b>dcpgettext()</b></dt> 
 
<dt><b>npgettext()</b></dt> 
 
<dt><b>dnpgettext()</b></dt> 
 
<dt><b>dcnpgettext()</b></dt> 
 
<dt><b>textdomain()</b></dt> 
 
<dt><b>bindtextdomain()</b></dt> 
 
<dt><b>bind_textdomain_codeset()</b></dt> 

</dl> 
<dl> 
<dt><b>use Locale::Messages (':libintl_h')</b></dt> 
<dd>Imports the locale category constants:</dd>
</dl> <dl> 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_MESSAGES</b></dt> 
 
<dt><b>LC_ALL</b></dt> 

</dl>  <h2>OTHER EXPORTS</h2>
<dl> 
<dt><b>select_package PACKAGE</b></dt> 

</dl> <h2>USAGE</h2>
<p>A complete example:</p>

<pre>    1: use Locale::Messages qw(:locale_h :libintl_h);
    2: use POSIX qw (setlocale);
    3: setlocale (LC_MESSAGES, '');
    4: textdomain ('my-package');
    5: bindtextdomain ('my-package' =&gt; '/usr/local/share/locale');
    6:
    7: print gettext (&quot;Hello world!\n&quot;);
</pre>
<p>Step by step: Line 1 imports the necessary functions and constants. In line 3 we set the locale for category LC_MESSAGES to the default user settings. For C programs you will often read that LC_ALL is the best category here but this will also change the locale for LC_NUMERIC and many programs will not work reliably after changing that category in Perl; choose your own poison!</p>
<p>In line 4 we say that all messages (translations) without an explicit domain specification should be retrieved from the message catalog for the domain 'my-package'. Line 5 has the effect that the message catalog will be searched under the directory <i>/usr/local/share/locale</i>.</p>
<p>If the user has selected the locale 'fr_CH', and if the file <i>/usr/local/share/locale/fr_CH/LC_MESSAGES/my-package.mo</i> exists, and if it contains a GNU message object file with a translation for the string &quot;Hello world!\n&quot;, then line 7 will print the French translation (for Switzerland CH) to STDOUT.</p>
<p>The documentation for GNU gettext explains how to extract translatable strings from your Perl files and how to create message catalogs.</p>
<p>Another less portable example: If your system uses the GNU libc you should be able to find various files with the name <i>libc.mo</i>, the message catalog for the library itself. If you have found these files under <i>/usr/share/locale</i>, then you can try the following:</p>

<pre>    use Locale::Messages qw(:locale_h :libintl_h);
    use POSIX qw (setlocale);
    setlocale LC_MESSAGES, &quot;&quot;;
    textdomain &quot;libc&quot;;
    # The following is actually not needed, since this is
    # one of the default search directories.
    bindtextdomain libc =&gt; '/usr/share/locale';
    bind_textdomain_codeset libc =&gt; 'iso-8859-1';
    print gettext (&quot;No such file or directory&quot;);
</pre>
<p>See <b>Locale::TextDomain</b>(3) for much simpler ways.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::TextDomain</b>(3pm), <b>Locale::gettext_pp</b>(3pm), <b>Encode</b>(3pm), <b>perllocale</b>(3pm), <b>POSIX</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3)</p>
