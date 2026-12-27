---
title: "I18N::LangTags::Detect(3)"
name: "i18n-langtags-detect"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i18n-langtags-detect/"
description: "I18N::LangTags::Detect – detect the user's language preferences"
---

<p>I18N::LangTags::Detect – detect the user's language preferences</p> <h2>SYNOPSIS</h2>
<pre><code>  use I18N::LangTags::Detect;
  my @user_wants = I18N::LangTags::Detect::detect();</code></pre><h2>DESCRIPTION</h2>
<p>It is a common problem to want to detect what language(s) the user would prefer output in.</p> <h2>FUNCTIONS</h2>
<p>This module defines one public function, I18N::LangTags::Detect::detect(). This function is not exported (nor is even exportable), and it takes no parameters.</p>
<p>In scalar context, the function returns the most preferred language tag (or undef if no preference was seen).</p>
<p>In list context (which is usually what you want), the function returns a (possibly empty) list of language tags representing (best first) what languages the user apparently would accept output in. You will probably want to pass the output of this through I18N::LangTags::implicate_supers_tightly(...) or I18N::LangTags::implicate_supers(...), like so:</p>

<pre>  my @languages =
    I18N::LangTags::implicate_supers_tightly(
      I18N::LangTags::Detect::detect()
    );
</pre> <h2>ENVIRONMENT</h2>
<p>This module looks at several environment variables: REQUEST_METHOD, HTTP_ACCEPT_LANGUAGE, LANGUAGE, LC_ALL, LC_MESSAGES, and LANG.</p>
<p>It will also use the Win32::Locale module, if it's installed and IGNORE_WIN32_LOCALE is not set to a true value in the environment.</p> <h2>SEE ALSO</h2>
<p>I18N::LangTags, Win32::Locale, Locale::Maketext.</p>
<p>(This module's core code started out as a routine in Locale::Maketext; but I moved it here once I realized it was more generally useful.)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2004 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The programs and documentation in this dist are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot;</p>
