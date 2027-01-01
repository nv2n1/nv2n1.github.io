---
title: "Locale::Maketext::Gettext::Functions(3)"
name: "locale-maketext-gettext-functions"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-gettext-functions/"
description: "Locale::Maketext::Gettext::Functions – Functional interface to Locale::Maketext::Gettext"
---

<p>Locale::Maketext::Gettext::Functions – Functional interface to Locale::Maketext::Gettext</p> <h2>SYNOPSIS</h2>
<pre><code>  use Locale::Maketext::Gettext::Functions;
  bindtextdomain(DOMAIN, LOCALEDIR);
  textdomain(DOMAIN);
  get_handle("de");
  print __("Hello, world!\n");</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Maketext::Gettext::Functions is a functional interface to <b>Locale::Maketext::Gettext</b>(3) (and <b>Locale::Maketext</b>(3)). It works exactly the GNU gettext way. It plays magic to <b>Locale::Maketext</b>(3) for you. No more localization class/subclasses and language handles are required at all.</p>
<p>The &quot;maketext&quot;, &quot;dmaketext&quot;, &quot;pmaketext&quot; and &quot;dpmaketext&quot; functions attempt to translate a text message into the native language of the user, by looking up the translation in an MO lexicon file.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>bindtextdomain(DOMAIN, LOCALEDIR)</dt> 
<dd>Register a text domain with a locale directory. Returns &quot;LOCALEDIR&quot; itself. If &quot;LOCALEDIR&quot; is omitted, the registered locale directory of &quot;DOMAIN&quot; is returned. This method always success.</dd> 
<dt>textdomain(DOMAIN)</dt> 
<dd>Set the current text domain. Returns the &quot;DOMAIN&quot; itself. if &quot;DOMAIN&quot; is omitted, the current text domain is returned. This method always success.</dd> 
<dt>get_handle(@languages)</dt> 
<dd>Set the language of the user. It searches for an available language in the provided @languages list. If @languages was not provided, it looks checks environment variable LANG, and HTTP_ACCEPT_LANGUAGE when running as CGI. Refer to <b>Locale::Maketext</b>(3) for the magic of the &quot;get_handle&quot;.</dd> 
<dt>$message = maketext($key, @param...)</dt> 
<dd>Attempts to translate a text message into the native language of the user, by looking up the translation in an MO lexicon file. Refer to <b>Locale::Maketext</b>(3) for the &quot;maketext&quot; plural grammar.</dd> 
<dt>$message = __($key, @param...)</dt> 
<dd>A synonym to &quot;maketext()&quot;. This is a shortcut to &quot;maketext()&quot; so that it is cleaner when you employ maketext to your existing project.</dd> 
<dt>($key, @param...) = N_($key, @param...)</dt> 
<dd>Returns the original text untouched. This is to enable the text be caught with xgettext.</dd> 
<dt>$message = dmaketext($domain, $key, @param...)</dt> 
<dd>Temporarily switch to another text domain and attempts to translate a text message into the native language of the user in that text domain. Use &quot;--keyword=dmaketext:2&quot; for the xgettext utility.</dd> 
<dt>$message = pmaketext($context, $key, @param...)</dt> 
<dd>Attempts to translate a text message in a particular context into the native language of the user. Use &quot;--keyword=pmaketext:1c,2&quot; for the xgettext utility.</dd> 
<dt>$message = dpmaketext($domain, $context, $key, @param...)</dt> 
<dd>Temporarily switch to another text domain and attempts to translate a text message in a particular context into the native language of the user in that text domain. Use &quot;--keyword=dpmaketext:2c,3&quot; for the xgettext utility.</dd> 
<dt>encoding(ENCODING)</dt> 
<dd>Set or retrieve the output encoding. The default is the same encoding as the gettext MO file. You can specify &quot;undef&quot;, to return the result in unencoded UTF-8.</dd> 
<dt>key_encoding(ENCODING)</dt> 
<dd>Specify the encoding used in your original text. The &quot;maketext&quot; method itself is not multibyte-safe to the _AUTO lexicon. If you are using your native non-English language as your original text and you are having troubles like: <p>Unterminated bracket group, in:</p> <p>Then, specify the &quot;key_encoding&quot; to the encoding of your original text. Returns the current setting.</p> <p><b>WARNING:</b> You should always use US-ASCII text keys. Using non-US-ASCII keys is always discouraged and is not guaranteed to be working.</p> </dd> 
<dt>encode_failure(CHECK)</dt> 
<dd>Set the action when encode fails. This happens when the output text is out of the scope of your output encoding. For example, output Chinese into US-ASCII. Refer to <b><a href="/docs/linux/man/3-encode/">Encode</a></b>(3) for the possible values of this &quot;CHECK&quot;. The default is &quot;FB_DEFAULT&quot;, which is a safe choice that never fails. But part of your text may be lost, since that is what &quot;FB_DEFAULT&quot; does. Returns the current setting.</dd> 
<dt>die_for_lookup_failures(SHOULD_I_DIE)</dt> 
<dd>Maketext dies for lookup failures, but GNU gettext never fails. By default Lexicon::Maketext::Gettext follows the GNU gettext behavior. But if you are Maketext-styled, or if you need a better control over the failures (like me :p), set this to 1. Returns the current setting.</dd> 
<dt><b>reload_text()</b></dt> 
<dd>Purges the MO text cache. By default MO files are cached after they are read and parsed from the disk, to reduce I/O and parsing overhead on busy sites. <b>reload_text()</b> purges this cache, so that updated MO files can take effect at run-time. This is used when your MO file is updated, but you cannot shutdown and restart the application. for example, when you are a virtual host on a mod_perl-enabled Apache, or when your mod_perl-enabled Apache is too vital to be restarted for every update of your MO file, or if you are running a vital daemon, such as an X display server.</dd> 
<dt>%Lexicon = read_mo($MO_file)</dt> 
<dd>Read and parse the MO file. Returns the read %Lexicon. The returned lexicon is in its original encoding. <p>If you need the meta information of your MO file, parse the entry $Lexicon{&quot;&quot;}. For example:</p>  <pre>  /^Content-Type: text\/plain; charset=(.*)$/im;
  $encoding = $1;
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p><b>NOTE:</b> Since localization classes are generated at run-time, it is not possible to override the Maketext language functions, like &quot;quant&quot; or &quot;numerate&quot;. If that is your concern, use <b>Locale::Maketext::Gettext</b>(3) instead. Suggestions are welcome.</p>
<p>You can now add/remove languages/MO files at run-time. This is a major improvement over the original <b>Locale::Maketext::Gettext</b>(3) (and <b>Locale::Maketext</b>(3)). This is done by registering localization classes with random IDs, so that the same text domain can be re-declared infinitely, whenever needed (language list changes, LOCALEDIR changes, etc.) This is not possible to the object-interface of <b>Locale::Maketext::Gettext</b>(3) (and <b>Locale::Maketext</b>(3)).</p>
<p>Language addition/removal takes effect only after &quot;bindtextdomain&quot; or &quot;textdomain&quot; is called. It has no effect on &quot;maketext&quot; calls. This keeps a basic sanity in the lifetime of a running script.</p>
<p>If you set &quot;textdomain&quot; to a domain that is not &quot;bindtextdomain&quot; to specific a locale directory yet, it will try search system locale directories. The current system locale directory search order is: /usr/share/locale, /usr/lib/locale, /usr/local/share/locale, /usr/local/lib/locale. Suggestions are welcome.</p> <h2>STORY</h2>
<p>The idea is that: I finally realized that, no matter how hard I try, <i>I can never get a never-failure </i><i>&quot;maketext&quot;</i><i>.</i> A common wrapper like:</p>

<pre>  sub __ { return $LH-&gt;maketext(@_) };
</pre>
<p>always fails if $LH is not initialized yet. For this reason, &quot;maketext&quot; can hardly be employed in error handlers to output graceful error messages in the natural language of the user. So, I have to write something like this:</p>

<pre>  sub __ {
      $LH = MyPkg::L10N-&gt;get_handle if !defined $LH;
      return $LH-&gt;maketext(@_);
  }
</pre>
<p>But what if &quot;get_handle&quot; itself fails? So, this becomes:</p>

<pre>  sub __ {
      $LH = MyPkg::L10N-&gt;get_handle if !defined $LH;
      $LH = _AUTO-&gt;get_handle if !defined $LH;
      return $LH-&gt;maketext(@_);
  }
  package _AUTO;
  use base qw(Locale::Maketext);
  package _AUTO::i_default;
  use base qw(Locale::Maketext);
  %Lexicon = ( &quot;_AUTO&quot; =&gt; 1 );
</pre>
<p>Ya, this works. But, if I always have to do this in my every application, why should I not make a solution to the localization framework itself? This is a common problem to every localization projects. It should be solved at the localization framework level, but not at the application level.</p>
<p>Another reason is that: <i>Programmers should be able to use</i> <i></i><i>&quot;maketext&quot;</i><i> without the knowledge of object-oriented programming.</i> A localization framework should be neat and simple. It should lower down its barrier, be friendly to the beginners, in order to encourage the use of localization and globalization. Apparently the current practice of <b>Locale::Maketext</b>(3) does not satisfy this request.</p>
<p>The third reason is: Since <b>Locale::Maketext::Gettext</b>(3) imports the lexicon from foreign sources, the class source file is left empty. It exists only to help the &quot;get_handle&quot; method looking for a proper language handle. Then, why not make it disappear, and be generated whenever needed? Why bother the programmers to put an empty class source file there?</p>
<p>How neat can we be?</p>
<p>imacat, 2003-04-29</p> <h2>BUGS</h2>
<p>Since maketext localization classes are generated at run time, Maketext language function override, like &quot;quant&quot; or &quot;numerate&quot;, is not available here. Suggestions are welcome.</p>
<p>&quot;encoding&quot;, &quot;key_encoding&quot;, &quot;encode_failure&quot; and &quot;die_for_lookup_failures&quot; are not mod_perl-safe. These settings affect the whole process, including the following scripts it is going to run. This is the same as &quot;setlocale&quot; in <b><a href="/docs/linux/man/3-posix/">POSIX</a></b>(3). Always set them at the very beginning of your script if you are running under mod_perl. If you do not like it, use the object-oriented <b>Locale::Maketext::Gettext</b>(3) instead. Suggestions are welcome.</p>
<p>Smart translation between Traditional Chinese/Simplified Chinese, like what GNU gettext does, is not available yet. Suggestions are welcome.</p> <h2>SEE ALSO</h2>
<p><b>Locale::Maketext</b>(3), <b>Locale::Maketext::TPJ13</b>(3), <b>Locale::Maketext::Gettext</b>(3), <b><a href="/docs/linux/man/3-bindtextdomain/">bindtextdomain</a></b>(3), <b><a href="/docs/linux/man/3-textdomain/">textdomain</a></b>(3). Also, please refer to the official GNU gettext manual at &lt;https://www.gnu.org/software/gettext/manual/&gt;.</p> <h2>AUTHOR</h2>
<p>imacat &lt;imacat@mail.imacat.idv.tw&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2021 imacat. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
