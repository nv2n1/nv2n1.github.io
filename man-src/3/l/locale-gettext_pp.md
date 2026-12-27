---
title: "Locale::gettext_pp(3)"
name: "locale-gettext_pp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-gettext_pp/"
description: "Locale::gettext_pp – Pure Perl Implementation of Uniforum Message Translation"
---

<p>Locale::gettext_pp – Pure Perl Implementation of Uniforum Message Translation</p> <h2>SYNOPSIS</h2>
<pre><code> use Locale::gettext_pp qw(:locale_h :libintl_h);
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
<p>The module <b>Locale::gettext_pp</b> is the low-level interface to message translation according to the Uniforum approach that is for example used in GNU gettext and Sun's Solaris.</p>
<p>Normally you should not use this module directly, but the high level interface <b>Locale::TextDomain</b>(3) that provides a much simpler interface. This description is therefore deliberately kept brief. Please refer to the GNU gettext documentation available at &lt;http://www.gnu.org/manual/gettext/&gt; for in-depth and background information on the topic.</p> <h2>FUNCTIONS</h2>
<p>The module exports by default nothing. Every function has to be imported explicitly or via an export tag (&quot;EXPORT TAGS&quot;).</p>
<dl> 
<dt><b>gettext MSGID</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dgettext TEXTDOMAIN, MSGID</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dcgettext TEXTDOMAIN, MSGID, CATEGORY</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>ngettext MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dngettext TEXTDOMAIN, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dcngettext TEXTDOMAIN, MSGID, MSGID_PLURAL, COUNT, CATEGORY</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>pgettext MSGCTXT, MSGID</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dpgettext TEXTDOMAIN, MSGCTXT, MSGID</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dcpgettext TEXTDOMAIN, MSGCTXT, MSGID, CATEGORY</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>npgettext MSGCTXT, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dnpgettext TEXTDOMAIN, MSGCTXT, MSGID, MSGID_PLURAL, COUNT</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>dcnpgettext TEXTDOMAIN, MSGCTXT, MSGID, MSGID_PLURAL, COUNT, CATEGORY</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>textdomain TEXTDOMAIN</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>bindtextdomain TEXTDOMAIN, DIRECTORY</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>bind_textdomain_codeset TEXTDOMAIN, ENCODING</b></dt> 
 
<dt><b>nl_putenv ENVSPEC</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd> 
<dt><b>setlocale</b></dt> 
<dd>See &quot;FUNCTIONS&quot; in Locale::Messages.</dd>
</dl> <h2>CONSTANTS</h2>
<p>You can (maybe) get the same constants from <b>POSIX</b>(3); see there for a detailed description</p>
<dl> 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_MESSAGES</b></dt> 
 
<dt><b>LC_ALL</b></dt> 
<dd>See &quot;CONSTANTS&quot; in Locale::Messages for more information.</dd>
</dl> <h2>EXPORT TAGS</h2>
<p>This module does not export anything unless explicitly requested. You can import groups of functions via two tags:</p>
<dl> 
<dt><b>use Locale::gettext_pp qw(':locale_h')</b></dt> 
<dd>Imports the functions that are normally defined in the C include file <i>locale.h</i>:</dd>
</dl> <dl> 
<dt><b>gettext()</b></dt> 
 
<dt><b>dgettext()</b></dt> 
 
<dt><b>dcgettext()</b></dt> 
 
<dt><b>ngettext()</b></dt> 
 
<dt><b>dngettext()</b></dt> 
 
<dt><b>dcngettext()</b></dt> 
 
<dt><b>pgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>dpgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>dcpgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>npgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>dnpgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>dcnpgettext()</b></dt> 
<dd>Introduced with libintl-perl 1.17.</dd> 
<dt><b>textdomain()</b></dt> 
 
<dt><b>bindtextdomain()</b></dt> 
 
<dt><b>bind_textdomain_codeset()</b></dt> 

</dl> 
<dl> 
<dt><b>use Locale::gettext_pp (':libintl_h')</b></dt> 
<dd>Imports the locale category constants:</dd>
</dl> <dl> 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_MESSAGES</b></dt> 
 
<dt><b>LC_ALL</b></dt> 

</dl>  <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::TextDomain</b>(3pm), <b>Locale::Messages</b>(3pm), <b>Encode</b>(3pm), <b>perllocale</b>(3pm), <b>POSIX</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3)</p>
