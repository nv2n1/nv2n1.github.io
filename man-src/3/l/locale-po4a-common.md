---
title: "Locale::Po4a::Common(3)"
name: "locale-po4a-common"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-common/"
description: "Locale::Po4a::Common – common parts of the po4a scripts and utils"
---

<p>Locale::Po4a::Common – common parts of the po4a scripts and utils</p> <h2>DESCRIPTION</h2>
<p>Locale::Po4a::Common contains common parts of the po4a scripts and some useful functions used along the other modules.</p>
<p>If needed, you can disable the use of Text::WrapI18N as such:</p>

<pre>    use Locale::Po4a::Common qw(nowrapi18n);
    use Locale::Po4a::Text;
</pre>
<p>instead of:</p>

<pre>    use Locale::Po4a::Text;
</pre>
<p>The ordering is important here: as most Locale::Po4a modules load themselves Locale::Po4a::Common, the first time this module is loaded determines whether Text::WrapI18N is used.</p> <h2>FUNCTIONS</h2> <h3>Showing output messages</h3>
<ul> <li>show_version($) <p>Shows the current version of the script, and a short copyright message. It takes the name of the script as an argument.</p> </li> <li>wrap_msg($@) <p>This function displays a message the same way as <b>sprintf()</b> does, but wraps the result so that they look nice on the terminal.</p> </li> <li>wrap_mod($$@) <p>This function works like <b>wrap_msg()</b>, but it takes a module name as the first argument, and leaves a space at the left of the message.</p> </li> <li>wrap_ref_mod($$$@) <p>This function works like <b>wrap_msg()</b>, but it takes a file:line reference as the first argument, a module name as the second one, and leaves a space at the left of the message.</p> </li>
</ul> <h3>Wrappers for other modules</h3>
<dl> 
<dt>•</dt> 
<dd>Locale::Gettext <p>When the Locale::Gettext module cannot be loaded, this module provide dummy (empty) implementation of the following functions. In that case, po4a messages won't get translated but the program will continue to work.</p> <p>If Locale::gettext is present, this wrapper also calls setlocale(LC_MESSAGES, &quot;&quot;) so callers don't depend on the POSIX module either.</p> </dd>
</dl> <ul> <li>bindtextdomain($$)</li> <li>textdomain($)</li> <li>gettext($)</li> <li>dgettext($$)</li>
</ul>  <h2>AUTHORS</h2>
<pre> Jordi Vilalta &lt;jvprat@gmail.com&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2005 SPI, Inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
