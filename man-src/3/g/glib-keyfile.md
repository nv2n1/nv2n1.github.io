---
title: "Glib::KeyFile(3)"
name: "glib-keyfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-keyfile/"
description: "Glib::KeyFile – Parser for .ini-like files"
---

<p>Glib::KeyFile – Parser for .ini-like files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Glib;
  $data .= $_ while (&lt;DATA&gt;);
  $f = Glib::KeyFile-&gt;new;
  $f-&gt;load_from_data($data);
  if ($f-&gt;has_group('Main') &amp;&amp; $f-&gt;has_key('Main', 'someotherkey')) {
      $val = $f-&gt;get_integer('Main', 'someotherkey');
      print $val . "\n";
  }
  0;
  __DATA__
  # a comment
  [MainSection]
  somekey=somevalue
  someotherkey=42
  someboolkey=true
  listkey=1;1;2;3;5;8;13;21
  localekey=Good Morning
  localekey[it]=Buon giorno
  localekey[es]=Buenas dias
  localekey[fr]=Bonjour</code></pre><h2>DESCRIPTION</h2>
<p><b>Glib::KeyFile</b> lets you parse, edit or create files containing groups of key-value pairs, which we call key files for lack of a better name. Several freedesktop.org specifications use key files now, e.g the Desktop Entry Specification and the Icon Theme Specification.</p>
<p>The syntax of key files is described in detail in the Desktop Entry Specification, here is a quick summary: Key files consists of groups of key-value pairs, interspersed with comments.</p> <h2>METHODS</h2> <h3>keyfile = Glib::KeyFile-&gt;<b>new</b></h3> <h3>boolean = $key_file-&gt;<b>get_boolean</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a boolean value from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $key_file-&gt;<b>get_boolean_list</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a list of booleans from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_boolean_list</b> ($group_name, $key, ...)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>... (list) list of booleans</li>
</ul>
<p>Sets a list of booleans in $key inside $group_name. If $key cannot be found then it is created. If $group_name cannot be found then it is created.</p> <h3>$key_file-&gt;<b>set_boolean</b> ($group_name, $key, $value)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$value (boolean)</li>
</ul>
<p>Sets a boolean value to $key inside $group_name. If $key is not found, it is created.</p> <h3>string = $key_file-&gt;<b>get_comment</b> ($group_name=undef, $key=undef)</h3>
<ul> <li>$group_name (string or undef)</li> <li>$key (string or undef)</li>
</ul>
<p>Retreives a comment above $key from $group_name. If $key is undef then $comment will be read from above $group_name. If both $key and $group_name are undef, then $comment will be read from above the first group in the file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_comment</b> ($group_name, $key, $comment)</h3>
<ul> <li>$group_name (string or undef)</li> <li>$key (string or undef)</li> <li>$comment (string)</li>
</ul>
<p>Places a comment above $key from $group_name. If $key is undef then $comment will be written above $group_name. If both $key and $group_name are undef, then $comment will be written above the first group in the file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>double = $key_file-&gt;<b>get_double</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a double value from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p>
<p>Since: glib 2.12</p> <h3>list = $key_file-&gt;<b>get_double_list</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a list of doubles from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p>
<p>Since: glib 2.12</p> <h3>$key_file-&gt;<b>set_double_list</b> ($group_name, $key, ...)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>... (list) list of doubles</li>
</ul>
<p>Sets a list of doubles in $key inside $group_name. If $key cannot be found then it is created. If $group_name cannot be found then it is created.</p>
<p>Since: glib 2.12</p> <h3>$key_file-&gt;<b>set_double</b> ($group_name, $key, $value)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$value (double)</li>
</ul>
<p>Sets a double value to $key inside $group_name. If $key is not found, it is created.</p>
<p>Since: glib 2.12</p> <h3>list = $key_file-&gt;<b>get_groups</b></h3>
<p>Returns the list of groups inside the key_file.</p> <h3>boolean = $key_file-&gt;<b>has_group</b> ($group_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$group_name (string)</dd>
</dl>
<p>Checks whether $group_name is present in $key_file.</p> <h3>boolean = $key_file-&gt;<b>has_key</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Checks whether $group_name has $key in it.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>integer = $key_file-&gt;<b>get_integer</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves an integer value from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $key_file-&gt;<b>get_integer_list</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a list of integers from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_integer_list</b> ($group_name, $key, ...)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>... (list) list of integers</li>
</ul>
<p>Sets a list of doubles in $key inside $group_name. If $key cannot be found then it is created. If $group_name cannot be found then it is created.</p> <h3>$key_file-&gt;<b>set_integer</b> ($group_name, $key, $value)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$value (integer)</li>
</ul>
<p>Sets an integer value to $key inside $group_name. If $key is not found, it is created.</p> <h3>list = $key_file-&gt;<b>get_keys</b> ($group_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$group_name (string)</dd>
</dl>
<p>Returns the list of keys inside a group of the key file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_list_separator</b> ($separator)</h3>
<dl> 
<dt>•</dt> 
<dd>$separator (string)</dd>
</dl>
<p>Sets the list separator character.</p> <h3>boolean = $key_file-&gt;<b>load_from_data</b> ($buf, $flags)</h3>
<ul> <li>$buf (scalar)</li> <li>$flags (Glib::KeyFileFlags)</li>
</ul>
<p>Parses a string containing a key file structure.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>boolean = $key_file-&gt;<b>load_from_data_dirs</b> ($file, $flags)</h3> <h3>(boolean, scalar) = $key_file-&gt;<b>load_from_data_dirs</b> ($file, $flags)</h3>
<ul> <li>$file (string)</li> <li>$flags (Glib::KeyFileFlags)</li>
</ul>
<p>Parses a key file, searching for it inside the data directories. In scalar context, it returns a boolean value (true on success, false otherwise); in array context, it returns a boolean value and the full path of the file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>boolean = $key_file-&gt;<b>load_from_dirs</b> ($file, $flags, @search_dirs)</h3> <h3>(boolean, scalar) = $key_file-&gt;<b>load_from_dirs</b> ($file, $flags, @search_dirs)</h3>
<ul> <li>$file (string)</li> <li>$flags (Glib::KeyFileFlags)</li> <li>... (list)</li>
</ul>
<p>Parses a key file, searching for it inside the specified directories. In scalar context, it returns a boolean value (true on success, false otherwise); in array context, it returns a boolean value and the full path of the file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p>
<p>Since: glib 2.14</p> <h3>boolean = $key_file-&gt;<b>load_from_file</b> ($file, $flags)</h3>
<ul> <li>$file (string)</li> <li>$flags (Glib::KeyFileFlags)</li>
</ul>
<p>Parses a key file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>string = $key_file-&gt;<b>get_locale_string</b> ($group_name, $key, $locale=undef)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$locale (string or undef)</li>
</ul>
<p>Returns the value associated with $key under $group_name translated in the given $locale if available. If $locale is undef then the current locale is assumed.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $key_file-&gt;<b>get_locale_string_list</b> ($group_name, $key, $locale)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$locale (string)</li>
</ul>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_locale_string_list</b> ($group_name, $key, $locale, ...)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$locale (string)</li> <li>... (list)</li>
</ul>
<p>Associates a list of string values for $key and $locale under $group_name. If the translation for $key cannot be found then it is created.</p> <h3>$key_file-&gt;<b>set_locale_string</b> ($group_name, $key, $locale, $string)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$locale (string)</li> <li>$string (string)</li>
</ul> <h3>$key_file-&gt;<b>remove_comment</b> ($group_name=undef, $key=undef)</h3>
<ul> <li>$group_name (string or undef)</li> <li>$key (string or undef)</li>
</ul>
<p>Removes a comment from a group in a key file. If $key is undef, the comment will be removed from above $group_name. If both $key and $group_name are undef, the comment will be removed from the top of the key file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>remove_group</b> ($group_name)</h3>
<dl> 
<dt>•</dt> 
<dd>$group_name (string)</dd>
</dl>
<p>Removes a group from a key file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>remove_key</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Removes a key from $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>string = $key_file-&gt;<b>get_start_group</b></h3>
<p>Returns the first group inside a key file.</p> <h3>string = $key_file-&gt;<b>get_string</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a string value from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $key_file-&gt;<b>get_string_list</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves a list of strings from $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_string_list</b> ($group_name, $key, ...)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>... (list) list of strings</li>
</ul>
<p>Sets a list of strings in $key inside $group_name. The strings will be escaped if contain special characters. If $key cannot be found then it is created. If $group_name cannot be found then it is created.</p> <h3>$key_file-&gt;<b>set_string</b> ($group_name, $key, $value)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$value (string)</li>
</ul>
<p>Sets a string value to $key inside $group_name. The string will be escaped if it contains special characters. If $key is not found, it is created.</p> <h3>string = $key_file-&gt;<b>to_data</b></h3>
<p>Returns the key file as a string.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>string = $key_file-&gt;<b>get_value</b> ($group_name, $key)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li>
</ul>
<p>Retrieves the literal value of $key inside $group_name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$key_file-&gt;<b>set_value</b> ($group_name, $key, $value)</h3>
<ul> <li>$group_name (string)</li> <li>$key (string)</li> <li>$value (string)</li>
</ul>
<p>Sets the literal value of $key inside $group_name. If $key cannot be found, it is created. If $group_name cannot be found, it is created.</p> <h2>ENUMS AND FLAGS</h2> <h3>flags Glib::KeyFileFlags</h3>
<ul> <li>'none' / 'G_KEY_FILE_NONE'</li> <li>'keep-comments' / 'G_KEY_FILE_KEEP_COMMENTS'</li> <li>'keep-translations' / 'G_KEY_FILE_KEEP_TRANSLATIONS'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
