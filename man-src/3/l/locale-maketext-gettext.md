---
title: "Locale::Maketext::Gettext(3)"
name: "locale-maketext-gettext"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-gettext/"
description: "Locale::Maketext::Gettext – Joins the gettext and Maketext frameworks"
---

<p>Locale::Maketext::Gettext – Joins the gettext and Maketext frameworks</p> <h2>SYNOPSIS</h2>
<p>In your localization class:</p><pre><code>  package MyPackage::L10N;
  use base qw(Locale::Maketext::Gettext);
  return 1;</code></pre><p>In your application:</p><pre><code>  use MyPackage::L10N;
  $LH = MyPackage::L10N-&gt;get_handle or die "What language?";
  $LH-&gt;bindtextdomain("mypackage", "/home/user/locale");
  $LH-&gt;textdomain("mypackage");
  $LH-&gt;maketext("Hello, world!!");</code></pre><p>If you want to have more control to the detail:</p><pre><code>  # Change the output encoding
  $LH-&gt;encoding("UTF-8");
  # Stick with the Maketext behavior on lookup failures
  $LH-&gt;die_for_lookup_failures(1);
  # Flush the MO file cache and re-read your updated MO files
  $LH-&gt;reload_text;
  # Set the encoding of your maketext keys, if not in English
  $LH-&gt;key_encoding("Big5");
  # Set the action when encode fails
  $LH-&gt;encode_failure(Encode::FB_HTMLCREF);</code></pre><p>Use Locale::Maketext::Gettext to read and parse the MO file:</p><pre><code>  use Locale::Maketext::Gettext;
  %Lexicon = read_mo($mo_file);</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Maketext::Gettext joins the GNU gettext and Maketext frameworks. It is a subclass of <b>Locale::Maketext</b>(3) that follows the way GNU gettext works. It works seamlessly, <i>both</i> <i>in the sense of GNU gettext and Maketext</i>. As a result, you <i>enjoy</i> <i>both their advantages, and get rid of both their problems, too.</i></p>
<p>You start as a usual GNU gettext localization project: Work on PO files with the help of translators, reviewers and Emacs. Turn them into MO files with <i>msgfmt</i>. Copy them into the appropriate locale directory, such as <i>/usr/share/locale/de/LC_MESSAGES/myapp.mo</i>.</p>
<p>Then, build your Maketext localization class, with your base class changed from <b>Locale::Maketext</b>(3) to Locale::Maketext::Gettext. That is all.</p> <h2>METHODS</h2>
<dl> 
<dt>$LH-&gt;bindtextdomain(DOMAIN, LOCALEDIR)</dt> 
<dd>Register a text domain with a locale directory. Returns &quot;LOCALEDIR&quot; itself. If &quot;LOCALEDIR&quot; is omitted, the registered locale directory of &quot;DOMAIN&quot; is returned. This method always success.</dd> 
<dt>$LH-&gt;textdomain(DOMAIN)</dt> 
<dd>Set the current text domain. Returns the &quot;DOMAIN&quot; itself. If &quot;DOMAIN&quot; is omitted, the current text domain is returned. This method always success.</dd> 
<dt>$text = $LH-&gt;maketext($key, @param...)</dt> 
<dd>Lookup the $key in the current lexicon and return a translated message in the language of the user. This is the same method in <b>Locale::Maketext</b>(3), with a wrapper that returns the text message &quot;encode&quot;d according to the current &quot;encoding&quot;. Refer to <b>Locale::Maketext</b>(3) for the maketext plural notation.</dd> 
<dt>$text = $LH-&gt;pmaketext($context, $key, @param...)</dt> 
<dd>Lookup the $key in a particular context in the current lexicon and return a translated message in the language of the user. Use &quot;--keyword=pmaketext:1c,2&quot; for the xgettext utility.</dd> 
<dt>$LH-&gt;language_tag</dt> 
<dd>Retrieve the language tag. This is the same method in <b>Locale::Maketext</b>(3). It is readonly.</dd> 
<dt>$LH-&gt;encoding(ENCODING)</dt> 
<dd>Set or retrieve the output encoding. The default is the same encoding as the gettext MO file. You can specify &quot;undef&quot;, to return the result in unencoded UTF-8.</dd> 
<dt>$LH-&gt;key_encoding(ENCODING)</dt> 
<dd>Specify the encoding used in your original text. The &quot;maketext&quot; method itself is not multibyte-safe to the _AUTO lexicon. If you are using your native non-English language as your original text and you are having troubles like: <p>Unterminated bracket group, in:</p> <p>Then, specify the &quot;key_encoding&quot; to the encoding of your original text. Returns the current setting.</p> <p><b>WARNING:</b> You should always use US-ASCII text keys. Using non-US-ASCII keys is always discouraged and is not guaranteed to be working.</p> </dd> 
<dt>$LH-&gt;encode_failure(CHECK)</dt> 
<dd>Set the action when encode fails. This happens when the output text is out of the scope of your output encoding. For example, output Chinese into US-ASCII. Refer to <b><a href="/docs/linux/man/3-encode/">Encode</a></b>(3) for the possible values of this &quot;CHECK&quot;. The default is &quot;FB_DEFAULT&quot;, which is a safe choice that never fails. But part of your text may be lost, since that is what &quot;FB_DEFAULT&quot; does. Returns the current setting.</dd> 
<dt>$LH-&gt;die_for_lookup_failures(SHOULD_I_DIE)</dt> 
<dd>Maketext dies for lookup failures, but GNU gettext never fails. By default Lexicon::Maketext::Gettext follows the GNU gettext behavior. But if you are Maketext-styled, or if you need a better control over the failures (like me :p), set this to 1. Returns the current setting. <p>Note that lookup failure handler you registered with <b>fail_with()</b> only work when <b>die_for_lookup_failures()</b> is enabled. if you disable <b>die_for_lookup_failures()</b>, <b>maketext()</b> never fails and lookup failure handler will be ignored.</p> </dd> 
<dt>$LH-&gt;reload_text</dt> 
<dd>Purge the MO text cache. It purges the MO text cache from the base class Locale::Maketext::Gettext. The next time &quot;maketext&quot; is called, the MO file will be read and parse from the disk again. This is used when your MO file is updated, but you cannot shutdown and restart the application. For example, when you are a virtual host on a mod_perl-enabled Apache, or when your mod_perl-enabled Apache is too vital to be restarted for every update of your MO file, or if you are running a vital daemon, such as an X display server.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>%Lexicon = read_mo($mo_file);</dt> 
<dd>Read and parse the MO file. Returns the read %Lexicon. The returned lexicon is in its original encoding. <p>If you need the meta information of your MO file, parse the entry $Lexicon{&quot;&quot;}. For example:</p>  <pre>  /^Content-Type: text\/plain; charset=(.*)$/im;
  $encoding = $1;
    </pre> <p>&quot;read_mo()&quot; is exported by default, but you need to &quot;use Locale::Maketext::Gettext&quot; in order to use it. It is not exported from your localization class, but from the Locale::Maketext::Gettext package.</p> </dd>
</dl> <h2>NOTES</h2>
<p><b>WARNING:</b> do not try to put any lexicon in your language subclass. When the &quot;textdomain&quot; method is called, the current lexicon will be <b>replaced</b>, but not appended. This is to accommodate the way &quot;textdomain&quot; works. Messages from the previous text domain should not stay in the current text domain.</p>
<p>An essential benefit of this Locale::Maketext::Gettext over the original <b>Locale::Maketext</b>(3) is that: <i>GNU gettext is multibyte safe,</i> but Perl source is not. GNU gettext is safe to Big5 characters like \xa5\x5c (Gong1). But if you follow the current <b>Locale::Maketext</b>(3) document and put your lexicon as a hash in the source of a localization subclass, you have to escape bytes like \x5c, \x40, \x5b, etc., in the middle of some natural multibyte characters. This breaks these characters in halves. Your non-technical translators and reviewers will be presented with unreadable mess, &quot;Luan4Ma3&quot;. Sorry to say this, but it is weird for a localization framework to be not multibyte-safe. But, well, here comes Locale::Maketext::Gettext to rescue. With Locale::Maketext::Gettext, you can sit back and relax now, leaving all this mess to the excellent GNU gettext framework.</p>
<p>The idea of Locale::Maketext::Gettext came from <b>Locale::Maketext::Lexicon</b>(3), a great work by Autrijus. But it has several problems at that time (version 0.16). I was first trying to write a wrapper to fix it, but finally I dropped it and decided to make a solution towards <b>Locale::Maketext</b>(3) itself. <b>Locale::Maketext::Lexicon</b>(3) should be fine now if you obtain a version newer than 0.16.</p>
<p>Locale::Maketext::Gettext also solved the problem of lack of the ability to handle the encoding in <b>Locale::Maketext</b>(3). I implement this since this is what GNU gettext does. When %Lexicon is read from MO files by &quot;read_mo()&quot;, the encoding tagged in gettext MO files is used to &quot;decode&quot; the text into the internal encoding of Perl. Then, when extracted by &quot;maketext&quot;, it is &quot;encode&quot;d by the current &quot;encoding&quot; value. The &quot;encoding&quot; can be set at run time, so that you can run a daemon and output to different encoding according to the language settings of individual users, without having to restart the application. This is an improvement to the <b>Locale::Maketext</b>(3), and is essential to daemons and &quot;mod_perl&quot; applications.</p>
<p>You should trust the encoding of your gettext MO file. GNU gettext &quot;msgfmt&quot; checks the illegal characters for you when you compile your MO file from your PO file. The encoding form your MO files are always good. If you try to output to a wrong encoding, part of your text may be lost, as &quot;FB_DEFAULT&quot; does. If you do not like this &quot;FB_DEFAULT&quot;, change the failure behavior with the method &quot;encode_failure&quot;.</p>
<p>If you need the behavior of auto Traditional Chinese/Simplified Chinese conversion, as GNU gettext smartly does, do it yourself with <b>Encode::HanExtra</b>(3), too. There may be a solution for this in the future, but not now.</p>
<p>If you set &quot;textdomain&quot; to a domain that is not &quot;bindtextdomain&quot; to specific a locale directory yet, it will try search system locale directories. The current system locale directory search order is: /usr/share/locale, /usr/lib/locale, /usr/local/share/locale, /usr/local/lib/locale. Suggestions for this search order are welcome.</p>
<p><b>NOTICE:</b> <i>MyPackage::L10N::en-&gt;maketext(...) is not available</i> <i>anymore,</i> as the &quot;maketext&quot; method is no more static. That is a sure result, as %Lexicon is imported from foreign sources dynamically, but not statically hardcoded in Perl sources. But the documentation of <b>Locale::Maketext</b>(3) does not say that you can use it as a static method anyway. Maybe you were practicing this before. You had better check your existing code for this. If you try to invoke it statically, it returns &quot;undef&quot;.</p>
<p>&quot;dgettext&quot; and &quot;dcgettext&quot; in GNU gettext are not implemented. It is not possible to temporarily change the current text domain in the current design of Locale::Maketext::Gettext. Besides, it is meaningless. Locale::Maketext is object-oriented. You can always raise a new language handle for another text domain. This is different from the situation of GNU gettext. Also, the category is always &quot;LC_MESSAGES&quot;. Of course it is. We are gettext and Maketext.</p>
<p>Avoid creating different language handles with different textdomain on the same localization subclass. This currently works, but it violates the basic design of <b>Locale::Maketext</b>(3). In <b>Locale::Maketext</b>(3), %Lexicon is saved as a class variable, in order for the lexicon inheritance system to work. So, multiple language handles to a same localization subclass shares a same lexicon space. Their lexicon space clash. I tried to avoid this problem by saving a copy of the current lexicon as an instance variable, and replacing the class lexicon with the current instance lexicon whenever it is changed by another language handle instance. But this involves large scaled memory copy, which affects the performance seriously. This is discouraged. You are advised to use a single textdomain for a single localization class.</p>
<p>The &quot;key_encoding&quot; is a workaround, not a solution. There is no solution to this problem yet. You should avoid using non-English language as your original text. You will get yourself into trouble if you mix several original text encodings, for example, joining several pieces of code from programmers all around the world, with their messages written in their own language and encodings. Solution suggestions are welcome.</p>
<p>&quot;pgettext&quot; in GNU gettext is implemented as &quot;pmaketext&quot;, in order to look up the text message translation in a particular context. Thanks to the suggestion from Chris Travers.</p> <h2>BUGS</h2>
<p>GNU gettext never fails. I tries to achieve it as long as possible. The only reason that maketext may die unexpectedly now is &quot;Unterminated bracket group&quot;. I cannot get a better solution to it currently. Suggestions are welcome.</p>
<p>You are welcome to fix my English. I have done my best to this documentation, but I am not a native English speaker after all. ^^;</p> <h2>SEE ALSO</h2>
<p><b>Locale::Maketext</b>(3), <b>Locale::Maketext::TPJ13</b>(3), <b>Locale::Maketext::Lexicon</b>(3), <b><a href="/docs/linux/man/3-encode/">Encode</a></b>(3), <b><a href="/docs/linux/man/3-bindtextdomain/">bindtextdomain</a></b>(3), <b><a href="/docs/linux/man/3-textdomain/">textdomain</a></b>(3). Also, please refer to the official GNU gettext manual at &lt;https://www.gnu.org/software/gettext/manual/&gt;.</p> <h2>AUTHOR</h2>
<p>imacat &lt;imacat@mail.imacat.idv.tw&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2021 imacat. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
