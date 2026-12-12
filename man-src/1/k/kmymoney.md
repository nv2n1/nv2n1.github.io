---

title: "kmymoney(1)"
name: "kmymoney"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmymoney/"
description: "kmymoney – the personal finances manager for KDE"
---

<p> kmymoney &#8211; the personal finances manager for KDE </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>kmymoney</code> [<code>Generic Options</code>] [<code>Qt Options</code>] [<code>KDE Options</code>] [<code>Options</code>] [<code>File</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>KMyMoney is the Personal Finance Manager for the KDE environment. It provides the functions required to balance your checkbooks, manage your personal loans and categories your incomes and expenses using a checkbook style graphical user interface.</dd>
<h2>OPTIONS</h2>
<p> <i>File</i></p>
<dl>
<dd> file to open</dd></dl>
<p> <code>-n</code></p>
<dl>
<dd> Start without opening a file</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Show help about options</dd></dl>
<p> <code>--help-qt</code></p>
<dl>
<dd> Show Qt specific options</dd></dl>
<p> <code>--help-kde</code></p>
<dl>
<dd> Show KDE specific options</dd></dl>
<p> <code>--help-all</code></p>
<dl>
<dd> Show all options</dd></dl>
<p> <code>--author</code></p>
<dl>
<dd> Show author information</dd></dl>
<p> <code>-v, --version</code></p>
<dl>
<dd> Show version information</dd></dl>
<p> <code>--license</code></p>
<dl>
<dd> Show license information</dd></dl>
<h2>ENVIRONMENT</h2>
<p> $<code>KDE_LANG</code></p>
<dl>
<dd> Language locale setting to use. This option makes it possible to set another language environment for a program than what is the default. The correct language pack for this language has to be installed for this option to work. The default language when there is none set is en_US. When deciding upon a language, the following resources are looked up, in order: <code>KDE_LANG</code>, configuration file, <code>LC_CTYPE</code>, <code>LC_MESSAGES</code>, <code>LC_ALL</code>, <code>LANG</code>.</dd></dl>
<p> $<code>KDE_UTF8_FILENAMES</code></p>
<dl>
<dd> Assume that all filenames are in UTF-8 format regardless of the current language setting. Otherwise the filename format is defined by the language.</dd></dl>
<p> $<code>KDE_MULTIHEAD</code></p>
<dl>
<dd> If this variable has the value true multihead multiple display mode is enabled. The KDE display will be shared over more than one screen.</dd></dl>
<p> $<code>DISPLAY</code></p>
<dl>
<dd> Specifies the X display to run KDE on.</dd></dl>
<p> $<code>SESSION_MANAGER</code></p>
<dl>
<dd> The session manager to use. This option is set automatically by KDE and is a network path to the session manager socket.</dd></dl>
<p> $<code>HOME</code></p>
<dl>
<dd> Path to the home directory for the current user.</dd></dl>
<p> $<code>KDEHOME</code></p>
<dl>
<dd> The KDE per-user setting directory.</dd></dl>
<h2>SEE ALSO</h2>
<p> The full documentation for KMyMoney is maintained as a docbook manual. If the KHelpCenter program is properly installed at your site, the command <code>khelpcenter</code><i>help:/kmymoney</i> should give you access to the complete manual. Alternatively the manual can be browsed in Konqueror giving it the URLm[blue]<code>help:/kmymoney</code>m[]</p>
<h2>AUTHORS</h2>
<p> <code>Michael T. Edwardes</code> &lt;mte [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Original concept, much initial source code. Project administration</dd></dl>
<p> <code>Thomas Baumgart</code> &lt;ipwizard [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Release manager and de-facto Maintainer. Core engine. Project administration</dd></dl>
<p> <code>Tony Bloomfield</code> &lt;tonybloom [at] users.sourceforge.net&gt;</p>
<dl>
<dd> GnuCash Importer. Database support.</dd></dl>
<p> <code>Robert Wadley</code> &lt;robntina [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Artist. Icons, splash screen, home view. Screenshots.</dd></dl>
<p> <code>Alvaro Soliverez</code> &lt;asoliverez [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Forecast. Reports.</dd></dl>
<p> <code>Fernando Vilas</code> &lt;fvilas [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Database support.</dd></dl>
<p> <code>Cristian Oneț</code> &lt;onet.cristian [at] gmail.com&gt;</p>
<dl>
<dd> Patches and plugins.</dd></dl>
<p> <code>Jack H. Ostroff</code> &lt;ostroffjh [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Documentation.</dd></dl>
<p> <code>Felix Rodriguez</code> &lt;frodriguez [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Project administration, previous versions.</dd></dl>
<p> <code>Kevin Tambascio</code> &lt;ktambascio [at] users.sourceforge.net&gt;</p>
<dl>
<dd> Initial investment support.</dd></dl>
