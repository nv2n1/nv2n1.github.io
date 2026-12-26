---
title: "po-debconf(7)"
name: "po-debconf"
section: "7"
letter: "p"
url: "/docs/linux/man/7-po-debconf/"
description: "po-debconf – introduction"
---

<p>po-debconf – introduction</p> <h2>DESCRIPTION</h2>
<p>The goal of &quot;debconf&quot; was to make package configuration user-friendly. In order to achieve this, it is important to ensure that users will get the question in their own language. Translators need a framework to easily work on translations without having to track package development; &quot;po-debconf&quot; was designed to be able to work with standard &quot;gettext&quot; tools when translating debconf templates files.</p> <h2>ADDING I18N SUPPORT TO DEBCONF TEMPLATES FILES</h2>
<p>If you are adding debconf support to your package, you have written a templates file containing English text. To add proper i18n support into your package, you need to:</p>
<dl> 
<dt>- Create <i>debian/po/POTFILES.in</i></dt> 
<dd>This file contains the list of master templates. It typically contains a single line:  <pre>  [type: gettext/rfc822deb] templates
    </pre> <p>Paths are relative to the parent directory.</p> </dd> 
<dt>- Prepend an underscore before translatable fields in each template</dt> 
<dd>Normally &quot;Description&quot;, &quot;Choices&quot; and sometimes &quot;Default&quot; fields can be translated.</dd> 
<dt>- Run <b>debconf-updatepo</b></dt> 
<dd>This will create the <i>debian/po/templates.pot</i> file that translators will translate into their language.</dd> 
<dt>- Add a build dependency on &quot;po-debconf&quot; in <i>debian/control</i></dt> 

</dl> <h2>UPDATE TEMPLATES</h2>
<p>In order to help translators, PO files in your package should always be up-to-date, otherwise they may waste their time translating unused strings. For that, simply call the following command without arguments:</p>

<pre>  $ debconf-updatepo
</pre>
<p>You should run this command every time you change templates in English, but also when you receive new or updated translations, because translators may have worked on an obsolete PO file.</p>
<p>If you rename, add or remove some templates files, remember also to edit <i>debian/po/POTFILES.in</i> accordingly, otherwise English strings are missing from PO files and will be displayed to users even if PO files are fully translated.</p>
<p>The <b>debconf-updatepo</b> program is idempotent, it modifies PO files only if their content has been updated. Thus the best way to provide up-to-date PO files in your source package is to call this command from the &quot;clean&quot; target of the <i>debian/rules</i> file.</p>
<p>Please note that you need to run <b>debconf-updatepo</b> even if you use <b>dh_installdebconf</b>. The latter calls <b>po2debconf</b> which used to call <b>debconf-updatepo</b> if outdated files were detected, but this is no more the case because it was not a good solution for at least two reasons:</p>
<dl> 
<dt>1.</dt> 
<dd><b>po2debconf</b> relied on timestamps to detect outdated files, and may be abused when using &quot;pbuilder&quot; or if an outdated translation has been stored on disk after templates have been modified</dd> 
<dt>2.</dt> 
<dd><b>dh_installdebconf</b> is called long after &quot;.diff.gz&quot; file has been generated</dd>
</dl> <h2>MERGE TRANSLATIONS AND ORIGINAL</h2>
<p>You have to make sure that when your package is compiled, translations will get into the built package. You can do that manually, or automatically using the <b>dh_installdebconf</b> script (make sure to have a versioned build dependency against &quot;debhelper (&gt;= 4.1.16)&quot;).</p>
<p>To do that manually, you'll have to merge the templates and the translations at compile time (and to have a build depend against &quot;po-debconf&quot;) like this:</p>

<pre>  $ po2debconf debian/templates &gt; debian/tmp/DEBIAN/templates
</pre>
<p><b>BE CAREFUL</b>: the two files called <i>templates</i> are not the same at all. The first one contains only the English text, with marks to denote some fields to be translated while the second contains all languages. That is to say that you CANNOT keep only the merged templates, or you won't be able to deal with translations as people submit them to you.</p> <h2>NEW MASTER TEMPLATES</h2>
<p>The new templates file source format is almost identical to one of distributed templates files, but translatable fields are prepended with an underscore. Example:</p>

<pre>  Template: debconf/frontend
  Type: select
  _Choices: Dialog, Readline, Gnome, Editor, Noninteractive
  Default: Dialog
  _Description: Interface to use for configuring packages:
   Packages that use debconf for configuration share a common look and
   feel.  You can select the type of user interface they use.
   .
   The dialog frontend is a full-screen, character based interface,
   while the readline frontend uses a more traditional plain text
   interface, and the gnome frontend is a modern X interface.  The
   editor frontend lets you configure things using your favorite text
   editor. The noninteractive frontend never asks you any questions.
</pre> <h3>SPLITTING CHOICES LIST</h3>
<p>Since &quot;po-debconf&quot; 0.6.0, localized fields may contain two leading underscores. In this case, the field value is supposed to be a comma separated list of values, which are put in separate msgids. Thus if the previous example did contain</p>

<pre>  __Choices: Dialog, Readline, Gnome, Editor, Noninteractive
</pre>
<p>there would be 5 different msgids. Note that spaces after commas are not significant.</p>
<p>When a choices list never changes, &quot;_Choices&quot; may be considered fine. However, splitting such lists may help avoiding frequent mistakes in translations such as omitting a choice or using non-standard commas. For such reasons, the use of &quot;__Choices&quot; will ease translator's life and is strongly recommended.</p>
<p>Unfortunately if you decide to switch from &quot;_Choices&quot; to &quot;__Choices&quot;, all translations become fuzzy. Here is an explanation to make this change without translation loss (it requires &quot;po-debconf&quot; &gt;= 1.0). Suppose that we want to switch the previous example to &quot;__Choices&quot;. You copy the <i>templates</i> file into a temporary file.</p>

<pre>  $ cp debian/templates debian/foo
</pre>
<p>Edit <i>debian/foo</i> and keep only &quot;Template&quot;, &quot;Type&quot; and &quot;_Choices&quot; fields, which are in this example</p>

<pre>  Template: debconf/frontend
  Type: select
  _Choices: Dialog, Readline, Gnome, Kde, Editor, Noninteractive
</pre>
<p>Run <b>debconf-gettextize</b> with &quot;--merge&quot; and &quot;--choices&quot; flags to build PO files as if &quot;__Choices&quot; was written, and merge these PO files to existing ones:</p>

<pre>  $ debconf-gettextize --merge --choices debian/foo
</pre>
<p>Eventually you have to remove <i>foo</i> and manually edit <i>debian/templates</i> to replace &quot;_Choices&quot; by &quot;__Choices&quot; before <b>debconf-updatepo</b> is run.</p> <h3>PUTTING IN COMMENTS FOR TRANSLATORS</h3>
<p>&quot;Dpkg&quot; maintainers decided that by convention lines beginning with a number sign (&quot;#&quot;) are comments in <i>debian/control</i> files, and &quot;po-debconf&quot; follows this rule. Since &quot;po-debconf&quot; 0.8.0, such comments are written into PO files, and can then contain valuable information for translators. Incidentally all previous &quot;po-debconf&quot; versions ignore lines which do not contain a colon, thus if your comments does not contain any colons, there is no need to add a versioned build dependency against &quot;po-debconf&quot;. Here is an example:</p>

<pre>  Template: debconf/button-yes
  Type: text
  # Translators, this text will appear on a button, so KEEP IT SHORT
  _Description: Yes
</pre>
<p>Special comments have been introduced in &quot;po-debconf&quot; 1.0 to deal with strings which are composed of several items (as with <i>Choices</i> field) or paragraphs (like <i>Description</i>). With these directives, developers have a better control over what is exposed to translators. They are in the form &quot;#flag:<i>directive</i>&quot;; directives are detailed below.</p>
<dl> 
<dt><b>translate:</b><i>spec</i>, <b>translate!:</b><i>spec</i></dt> 
<dd>Mark only some items as translatable; <i>spec</i> is a comma separated list of numbers, it specifies which strings will be printed into PO files. Ranges can also be defined via a minus sign (for instance &quot;2-6&quot;), and a star (&quot;*&quot;) means all strings. For instance, with  <pre>  Template: partman-basicfilesystems/fat_mountpoint
  Type: select
  #flag:translate:3,4
  __Choices: /dos, /windows, Enter manually, Do not mount it
  _Description: Mount point for this partition:
    </pre> <p>&quot;Enter manually&quot; and &quot;Do not mount it&quot; will appear in PO files but not &quot;/dos&quot; and &quot;/windows&quot;. When an exclamation mark follows the <b>translate</b> keyword, <i>spec</i> specifies which strings will be discarded from PO files, all other strings are printed. Previous example is similar to</p>  <pre>  Template: partman-basicfilesystems/fat_mountpoint
  Type: select
  #flag:translate!:1,2
  __Choices: /dos, /windows, Enter manually, Do not mount it
  _Description: Mount point for this partition:
    </pre> <p>The same keyword can also be applied to the <i>Description</i> field to make sure that some strings are not translated.</p>  <pre>  Template: partman-crypto/options_missing
  Type: error
  #flag:translate!:3
  _Description: Required encryption options missing
   The encryption options for ${DEVICE} are incomplete. Please
   return to the partition menu and select all required options.
   .
   ${ITEMS}
    </pre> <p>But this is hazardous because context may be dropped from PO files, please add comments in this case so that translators are not confused.</p> </dd> 
<dt><b>comment:</b><i>spec</i>, <b>comment!:</b><i>spec</i></dt> 
<dd>The comment just below this directive applies to the strings specified by <i>spec</i>, which is defined above. By default, a comment written before a translatable field is printed along with all strings belonging to this field. (Note: with &quot;po-debconf&quot; &lt; 1.0, the comment was printed only with the first string)  <pre>  Template: arcboot-installer/prom-variables
  Type: note
  # Translators, the 4th string of this description has been dropped
  # from PO files.  It contains shell commands and should not be
  # translated.
  #flag:comment:3
  # &quot;Stop for Maintenance&quot; should be left in English
  #flag:translate!:4
  _Description: Setting PROM variables for Arcboot
   If this is the first Linux installation on this machine, or if the
   hard drives have been repartitioned, some variables need to be set
   in the PROM before the system is able to boot normally.
   .
   At the end of this installation stage, the system will reboot.
   After this, enter the command monitor from the &quot;Stop for
   Maintenance&quot; option, and enter the following commands:
   .
      setenv OSLoader arcboot
      setenv OSLoadFilename Linux
   .
   You will only need to do this once.  Afterwards, enter the &quot;boot&quot;
   command or reboot the system to proceed to the next stage of the
   installation.
    </pre> <p>The example above has a comment without &quot;#flag:comment&quot; directive, where an implicit &quot;#flag:comment:*&quot; is added. This comment appears with all strings, but the one about <i>Stop for Maintenance</i> is printed only before the relevant string.</p> </dd> 
<dt><b>partial</b></dt> 
<dd>This keyword tells <b>po2debconf</b> to keep translated strings even if all strings have not been translated. Please use with caution, this keyword has been introduced for very specific purposes.</dd>
</dl> <h3>GIVING NOTICES TO TRANSLATORS BEFORE UPLOADING</h3>
<p>Usually translators notice on the status web pages (see below) that translations are outdated, and send patches which will be included in future uploads. But developers are encouraged to ask maintainers of outdated translations for an update before an upload, for instance one week in advance. A dedicated tool, <b>podebconf-report-po</b>, has been written for this purpose. Do not hesitate to abuse it!</p> <h2>DEBUGGING</h2>
<p>You will find that <b>debconf-loadtemplate</b> will not accept a templates file with i18n markups. However, it will accept a merged file, so if you have been debugging your debconf setup like this</p>

<pre>  rm /tmp/{config,templates}.dat{,-old}
  debconf-loadtemplate debian/templates
  DEBIAN_PRIORITY=low debconf -freadline debian/config configure 28.0
</pre>
<p>you will now need something like this instead:</p>

<pre>  po2debconf debian/templates &gt; debian/tmp/DEBIAN/templates
  rm /tmp/{config,templates}.dat{,-old}
  debconf-loadtemplate debian/tmp/DEBIAN/templates
  DEBIAN_PRIORITY=low debconf -freadline debian/config configure 28.0
</pre> <h2>CAVEATS</h2>
<ul> <li>&quot;Debconf&quot; 1.2.0 recognizes fields in the form <i>Name</i>-<i>lang</i>.<i>encoding</i>, e.g. &quot;Description-de.ISO-8859-1&quot; or &quot;Choices-ru.KOI8-R&quot;. By default <b>po2debconf</b> writes templates files in that new format. Older &quot;debconf&quot; will ignore these fields, and English text is displayed. See <b><a href="/docs/linux/man/1-po2debconf/">po2debconf</a></b>(1) to know how to change encoding and output format.</li> <li>A given English string may be given only one unique translation in a given language. It is impossible to give two different translations, depending on the context. To solve this issue, you have to add special markups to the different occurrences of a given string to make them different. (These markers will only be visible to translators, and they will be removed from the string before being displayed to user) <p>Such markers must be added to the end of the strings to translate, they must start with &quot;[ &quot; (a left bracket followed by a space) and end with &quot;]&quot; (right bracket), and may contain any character but brackets or new lines. For example &quot;[ blahblah]&quot; is a valid marker while &quot;[ bla[bla]bla]&quot; isn't. For Perl regexp addicts, the markers are recognized (and removed) using this rule:</p>  <pre>  $msg =~ s/\[\s[^\[\]]*\]$//s;
    </pre> </li> <li>Spacing is not handled exactly the same way by &quot;po-debconf&quot; and &quot;debconf-utils&quot;; with the latter, paragraphs are reformatted when updating and merging translations, so &quot;debconf-utils&quot; is very smart and spaces are not considered as being part of strings when determining fuzzy entries. (i.e., the ones needing translator's attention because the original changed) <p>On the other hand &quot;po-debconf&quot; relies on &quot;gettext&quot; to detect fuzzy entries, and it does not treat spaces as special characters. Thus superfluous spaces must be removed at end of lines in master templates files, or they will appear in PO and POT files.</p> <p>For the same reason, <b>debconf-gettextize</b> can mark text fuzzy because of mismatch with space characters, and translators have to manually unfuzzy such strings. This only happens once when converting templates to &quot;po-debconf&quot; format, unless you randomly change spaces in master templates files, which will be painful for translators.</p> </li> <li>Normally the <i>Default:</i> field must not be translated when template type is <b>Select</b> or <b>Multiselect</b>. Under rare circumstances (e.g. when selecting the default language for an application) localized values may be meaningful. <p>The localized value must not be translated, but chosen from the English values listed in the <i>Choices</i> field. The best way to achieve this goal is to insert a comment in your templates file which will be copied into PO files.</p>  <pre>  Template: geneweb/lang
  Type: select
  __Choices: Danish (da), Dutch (nl), English (en), Esperanto (eo)
  #  You must NOT translate this string, but you can change its value.
  #  The comment between brackets is used to distinguish this msgid
  #  from the one in the Choices list; you do not have to worry about
  #  them, and have to simply choose a msgstr among the English values
  #  listed in the Choices field above, e.g. msgstr &quot;Dutch (nl)&quot;
  _Default: English (en)[ default language]
  _Description: Geneweb default language
    </pre> <p>The default value also appears in the <i>Choices</i> field, and both have different translations: the former is an untranslated value chosen among <i>Choices</i> values, whereas the latter is a normal translation. As &quot;gettext&quot; cannot have two different translations for the same <i>msgid</i>, both <i>msgids</i> must be different by using bracketed comments as described in a previous subsection.</p> <p>Prior to &quot;po-debconf&quot; 0.8.0, such comments were not available and maintainers had to replace the <i>_Default:</i> field by <i>_DefaultChoice:</i> in order to highlight such fields in PO files:</p>  <pre>  #. DefaultChoice
  msgid &quot;&quot;
  &quot;English[ default: do not translate bracketed material, put your &quot;
  &quot;own language here but UNTRANSLATED.  If it is not in the list, &quot;
  &quot;put English (without bracketed material)]&quot;
  msgstr &quot;&quot;
  &quot;Swedish&quot;
    </pre> <p>Plain comments in templates files are less error prone and are encouraged.</p> </li>
</ul> <h2>STATUS WEB PAGES</h2>
<p>Statistics for &quot;po-debconf&quot; translations are available at &lt;http://www.debian.org/intl/l10n/po-debconf/&gt; (or from mirrors); they are automatically updated when new packages are uploaded. Only packages shipping <i>debian/po/templates.pot</i> and <i>debian/po/POTFILES.in</i> files are considered, so you should make sure your source package provides them.</p>
<p>Translators can grab PO and POT files from there, but they must always get in touch with the previous translator (her mail address can be found in the PO file) and/or their fellow translators on debian-l10n-<i>&lt;language&gt;</i>@lists.debian.org (if such a list does exist) to make sure that no one is currently working on the same translation, and read current bugreports against the package they are going to translate to see if a translation has already been reported.</p>
<p>After translating these files, they should submit their work to the maintainer as bug report of severity <b>wishlist</b> with the <b>patch</b> tag.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debconf-gettextize/">debconf-gettextize</a></b>(1), <b><a href="/docs/linux/man/1-debconf-updatepo/">debconf-updatepo</a></b>(1), <b><a href="/docs/linux/man/1-dh_installdebconf/">dh_installdebconf</a></b>(1), <b><a href="/docs/linux/man/1-podebconf-report-po/">podebconf-report-po</a></b>(1), <b><a href="/docs/linux/man/1-po2debconf/">po2debconf</a></b>(1), <b><a href="/docs/linux/man/7-debconf-devel/">debconf-devel</a></b>(7).</p> <h2>AUTHORS</h2>
<pre>  Martin Quinson &lt;Martin.Quinson@ens-lyon.fr&gt;
  Denis Barbier &lt;barbier@linuxfr.org&gt;
</pre>
