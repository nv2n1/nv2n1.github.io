---
title: "Glib::Utils(3)"
name: "glib-utils"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-utils/"
description: "Glib::Utils – Miscellaneous utility functions"
---

<p>Glib::Utils – Miscellaneous utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Glib;
  Glib::set_application_name (Glib::get_real_name."'s Cool Program");
  print "app name is ".Glib::get_application_name()."\n";</code></pre><h2>DESCRIPTION</h2>
<p>Here are some useful miscellaneous utilities. GLib is a portability library, providing portable utility functions for C programs. As such, most of these functions seem to violate the Glib binding principle of not duplicating functionality that Perl already provides, but there's a distinction for each one, i swear. The functions for dealing with user information are provided on all GLib-supported platforms, not just where POSIX (which provides similar information) is available, and even work on platforms where %ENV may not include the expected information. Also, the &quot;application name&quot; referred to by (set|get)_application_name is a human readable name, distinct from the actual program name provided by Perl's own $0.</p> <h2>METHODS</h2> <h3>string = Glib::get_application_name</h3>
<p>Get the human-readable application name set by &quot;set_application_name&quot;.</p>
<p>Since: glib 2.2</p> <h3>Glib::set_application_name ($application_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$application_name (string)</dd>
</dl>
<p>Set the human-readable application name.</p>
<p>Since: glib 2.2</p> <h3>string = Glib::get_home_dir</h3>
<p>Find the current user's home directory, by system-dependent/appropriate means.</p> <h3>list = Glib::get_language_names</h3>
<p>Computes a list of applicable locale names, which can be used to e.g. construct locale-dependent filenames or search paths. The returned list is sorted from most desirable to least desirable and always contains the default locale &quot;C&quot;.</p>
<p>Since: glib 2.6</p> <h3>string = Glib::get_prgname</h3> <h3>Glib::set_prgname ($prgname)</h3>
<dl> 
<dt>•</dt> 
<dd>$prgname (string)</dd>
</dl> <h3>string = Glib::get_real_name</h3>
<p>Get the current user's real name.</p> <h3>string = Glib::strerror ($err)</h3>
<dl> 
<dt>•</dt> 
<dd>$err (integer)</dd>
</dl>
<p>Return a string describing the given errno value, like &quot;No such file or directory&quot; for ENOENT. This is translated into the user's preferred language and is a utf8 wide-char string (unlike a $! string (perlvar) or POSIX::strerror (POSIX) which are locale codeset bytes).</p> <h3>string = Glib::strsignal ($signum)</h3>
<dl> 
<dt>•</dt> 
<dd>$signum (integer)</dd>
</dl>
<p>Return a string describing the given signal number, like &quot;Segmentation violation&quot; for SIGSEGV. This is translated into the user's preferred language and is a utf8 wide-char string.</p> <h3>list = Glib::get_system_config_dirs</h3>
<p>Returns an ordered list of base directories in which to access system-wide configuration information.</p>
<p>Since: glib 2.6</p> <h3>list = Glib::get_system_data_dirs</h3>
<p>Returns an ordered list of base directories in which to access system-wide application data.</p>
<p>Since: glib 2.6</p> <h3>string = Glib::get_tmp_dir</h3>
<p>Get the temp dir as appropriate for the current system. See the GLib docs for info on how it works.</p> <h3>string = Glib::get_user_cache_dir</h3>
<p>Gets the base directory in which to store non-essential, cached data specific to particular user.</p>
<p>Since: glib 2.6</p> <h3>string = Glib::get_user_config_dir</h3>
<p>Gets the base directory in which to store user-specific application configuration information such as user preferences and settings.</p>
<p>Since: glib 2.6</p> <h3>string = Glib::get_user_data_dir</h3>
<p>Get the base directory for application data such as icons that is customized for a particular user.</p>
<p>Since: glib 2.6</p> <h3>string = Glib::get_user_name</h3>
<p>Get the current user's name by whatever system-dependent means necessary.</p> <h3>string = Glib::get_user_special_dir ($directory)</h3>
<dl> 
<dt>•</dt> 
<dd>$directory (Glib::UserDirectory)</dd>
</dl>
<p>Returns the full path of a special directory using its logical id.</p>
<p>Since: glib 2.14</p> <h2>ENUMS AND FLAGS</h2> <h3>enum Glib::UserDirectory</h3>
<ul> <li>'desktop' / 'G_USER_DIRECTORY_DESKTOP'</li> <li>'documents' / 'G_USER_DIRECTORY_DOCUMENTS'</li> <li>'download' / 'G_USER_DIRECTORY_DOWNLOAD'</li> <li>'music' / 'G_USER_DIRECTORY_MUSIC'</li> <li>'pictures' / 'G_USER_DIRECTORY_PICTURES'</li> <li>'public-share' / 'G_USER_DIRECTORY_PUBLIC_SHARE'</li> <li>'templates' / 'G_USER_DIRECTORY_TEMPLATES'</li> <li>'videos' / 'G_USER_DIRECTORY_VIDEOS'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
