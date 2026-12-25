---

title: "dcgettext(3)"
name: "dcgettext"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dcgettext/"
description: "gettext, dgettext, dcgettext – translate message"
---

<p>gettext, dgettext, dcgettext – translate message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libintl.h&gt;
char * gettext (const char * msgid);
char * dgettext (const char * domainname, const char * msgid);
char * dcgettext (const char * domainname, const char * msgid,
                  int category);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gettext</b>, <b>dgettext</b> and <b>dcgettext</b> functions attempt to translate a text string into the user's native language, by looking up the translation in a message catalog.</p>
<p>The <i>msgid</i> argument identifies the message to be translated. By convention, it is the English version of the message, with non-ASCII characters replaced by ASCII approximations. This choice allows the translators to work with message catalogs, called PO files, that contain both the English and the translated versions of each message, and can be installed using the <b>msgfmt</b> utility.</p>
<p>A message domain is a set of translatable <i>msgid</i> messages. Usually, every software package has its own message domain. The domain name is used to determine the message catalog where the translation is looked up; it must be a non-empty string. For the <b>gettext</b> function, it is specified through a preceding <b>textdomain</b> call. For the <b>dgettext</b> and <b>dcgettext</b> functions, it is passed as the <i>domainname</i> argument; if this argument is NULL, the domain name specified through a preceding <b>textdomain</b> call is used instead.</p>
<p>Translation lookup operates in the context of the current locale. For the <b>gettext</b> and <b>dgettext</b> functions, the <b>LC_MESSAGES</b> locale facet is used. It is determined by a preceding call to the <b>setlocale</b> function. <b>setlocale (LC_ALL, &quot;&quot;)</b> initializes the <b>LC_MESSAGES</b> locale based on the first nonempty value of the three environment variables <b>LC_ALL</b>, <b>LC_MESSAGES</b>, <b>LANG</b>; see <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3). For the <b>dcgettext</b> function, the locale facet is determined by the <i>category</i> argument, which should be one of the <b>LC_xxx</b> constants defined in the &lt;locale.h&gt; header, excluding <b>LC_ALL</b>. In both cases, the functions also use the <b>LC_CTYPE</b> locale facet in order to convert the translated message from the translator's codeset to the current locale's codeset, unless overridden by a prior call to the <b>bind_textdomain_codeset</b> function.</p>
<p>The message catalog used by the functions is at the pathname <i>dirname</i>/<i>locale</i>/<i>category</i>/<i>domainname</i>.mo. Here <i>dirname</i> is the directory specified through <b>bindtextdomain</b>. Its default is system and configuration dependent; typically it is <i>prefix</i>/share/locale, where <i>prefix</i> is the installation prefix of the package. <i>locale</i> is the name of the current locale facet; the GNU implementation also tries generalizations, such as the language name without the territory name. <i>category</i> is <b>LC_MESSAGES</b> for the <b>gettext</b> and <b>dgettext</b> functions, or the argument passed to the <b>dcgettext</b> function.</p>
<p>If the <b>LANGUAGE</b> environment variable is set to a nonempty value, and the locale is not the &quot;C&quot; locale, the value of <b>LANGUAGE</b> is assumed to contain a colon separated list of locale names. The functions will attempt to look up a translation of <i>msgid</i> in each of the locales in turn. This is a GNU extension.</p>
<p>In the &quot;C&quot; locale, or if none of the used catalogs contain a translation for <i>msgid</i>, the <b>gettext</b>, <b>dgettext</b> and <b>dcgettext</b> functions return <i>msgid</i>.</p> <h2>RETURN VALUE</h2>
<p>If a translation was found in one of the specified catalogs, it is converted to the locale's codeset and returned. The resulting string is statically allocated and must not be modified or freed. Otherwise <i>msgid</i> is returned.</p> <h2>ERRORS</h2>
<p><b>errno</b> is not modified.</p> <h2>BUGS</h2>
<p>The return type ought to be <b>const char *</b>, but is <b>char *</b> to avoid warnings in C code predating ANSI C.</p>
<p>When an empty string is used for <i>msgid</i>, the functions may return a nonempty string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ngettext/">ngettext</a></b>(3), <b><a href="/docs/linux/man/3-dngettext/">dngettext</a></b>(3), <b><a href="/docs/linux/man/3-dcngettext/">dcngettext</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-textdomain/">textdomain</a></b>(3), <b><a href="/docs/linux/man/3-bindtextdomain/">bindtextdomain</a></b>(3), <b><a href="/docs/linux/man/3-bind_textdomain_codeset/">bind_textdomain_codeset</a></b>(3), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1)</p>
