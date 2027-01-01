---
title: "Locale::gettext(3)"
name: "locale-gettext"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-gettext/"
description: "Locale::gettext – message handling functions"
---

<p>Locale::gettext – message handling functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::gettext;
    use POSIX;     # Needed for setlocale()
    setlocale(LC_MESSAGES, "");
    # OO interface
    my $d = Locale::gettext-&gt;domain("my_program");
    print $d-&gt;get("Welcome to my program"), "\n";
            # (printed in the local language)
    # Direct access to C functions
    textdomain("my_program");
    print gettext("Welcome to my program"), "\n";
            # (printed in the local language)</code></pre><h2>DESCRIPTION</h2>
<p>The gettext module permits access from perl to the <b>gettext()</b> family of functions for retrieving message strings from databases constructed to internationalize software.</p>
<dl> 
<dt>$d = Locale::gettext-&gt;domain(DOMAIN)</dt> 
 
<dt>$d = Locale::gettext-&gt;domain_raw(DOMAIN)</dt> 
<dd>Creates a new object for retrieving strings in the domain <b>DOMAIN</b> and returns it. &quot;domain&quot; requests that strings be returned as Perl strings (possibly with wide characters) if possible while &quot;domain_raw&quot; requests that octet strings directly from functions like dgettext().</dd> 
<dt>$d-&gt;get(MSGID)</dt> 
<dd>Calls dgettext() to return the translated string for the given <b>MSGID</b>.</dd> 
<dt>$d-&gt;cget(MSGID, CATEGORY)</dt> 
<dd>Calls dcgettext() to return the translated string for the given <b>MSGID</b> in the given <b>CATEGORY</b>.</dd> 
<dt>$d-&gt;nget(MSGID, MSGID_PLURAL, N)</dt> 
<dd>Calls dngettext() to return the translated string for the given <b>MSGID</b> or <b>MSGID_PLURAL</b> depending on <b>N</b>.</dd> 
<dt>$d-&gt;ncget(MSGID, MSGID_PLURAL, N, CATEGORY)</dt> 
<dd>Calls dngettext() to return the translated string for the given <b>MSGID</b> or <b>MSGID_PLURAL</b> depending on <b>N</b> in the given <b>CATEGORY</b>.</dd> 
<dt>$d-&gt;dir([NEWDIR])</dt> 
<dd>If <b>NEWDIR</b> is given, calls &quot;bindtextdomain&quot; to set the name of the directory where messages for the domain represented by $d are found. Returns the (possibly changed) current directory name.</dd> 
<dt>$d-&gt;codeset([NEWCODE])</dt> 
<dd>For instances created with &quot;Locale::gettext-&gt;domain_raw&quot;, manuiplates the character set of the returned strings. If <b>NEWCODE</b> is given, calls &quot;bind_textdomain_codeset&quot; to set the character encoding in which messages for the domain represented by $d are returned. Returns the (possibly changed) current encoding name.</dd>
</dl>
<p><b>gettext()</b>, <b>dgettext()</b>, and <b>dcgettext()</b> attempt to retrieve a string matching their &quot;msgid&quot; parameter within the context of the current locale. <b>dcgettext()</b> takes the message's category and the text domain as parameters while <b>dgettext()</b> defaults to the LC_MESSAGES category and <b>gettext()</b> defaults to LC_MESSAGES and uses the current text domain. If the string is not found in the database, then &quot;msgid&quot; is returned.</p>
<p><b>ngettext()</b>, <b>dngettext()</b>, and <b>dcngettext()</b> function similarily but implement differentiation of messages between singular and plural. See the documentation for the corresponding C functions for details.</p>
<p><b>textdomain()</b> sets the current text domain and returns the previously active domain.</p>
<p><i>bindtextdomain(domain, dirname)</i> instructs the retrieval functions to look for the databases belonging to domain &quot;domain&quot; in the directory &quot;dirname&quot;</p>
<p><i>bind_textdomain_codeset(domain, codeset)</i> instructs the retrieval functions to translate the returned messages to the character encoding given by <b>codeset</b> if the encoding of the message catalog is known.</p> <h2>NOTES</h2>
<p>Not all platforms provide all of the functions. Functions that are not available in the underlying C library will not be available in Perl either.</p>
<p>Perl programs should use the object interface. In addition to being able to return native Perl wide character strings, &quot;bind_textdomain_codeset&quot; will be emulated if the C library does not provide it.</p> <h2>VERSION</h2>
<p>1.07.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3i), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Kim Vandry &lt;vandry@TZoNE.ORG&gt;</p>
