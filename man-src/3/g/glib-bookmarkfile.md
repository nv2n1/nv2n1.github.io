---
title: "Glib::BookmarkFile(3)"
name: "glib-bookmarkfile"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-bookmarkfile/"
description: "Glib::BookmarkFile – Parser for bookmark files"
---

<p>Glib::BookmarkFile – Parser for bookmark files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Glib;
  $date .= $_ while (&lt;DATA&gt;);
  $b = Glib::BookmarkFile-&gt;new;
  $b-&gt;load_from_data($data);
  $uri = 'file:///some/path/to/a/file.txt';
  if ($b-&gt;has_item($uri)) {
        $title = $b-&gt;get_title($uri);
        $desc  = $b-&gt;get_description($uri);
        print "Bookmark for `$uri' ($title):\n";
        print "  $desc\n";
  }
  0;
  __DATA__
  &lt;?xml version="1.0" encoding="UTF-8"?&gt;
  &lt;xbel version="1.0"
        xmlns:bookmark="http://www.freedesktop.org/standards/desktop-bookmarks"
        xmlns:mime="http://www.freedesktop.org/standards/shared-mime-info"&gt;
    &lt;bookmark href="file:///tmp/test-file.txt" added="2006-03-22T18:54:00Z" modified="2006-03-22T18:54:00Z" visited="2006-03-22T18:54:00Z"&gt;
      &lt;title&gt;Test File&lt;/title&gt;
      &lt;desc&gt;Some test file&lt;/desc&gt;
      &lt;info&gt;
        &lt;metadata owner="http://freedesktop.org"&gt;
          &lt;mime:mime-type type="text/plain"/&gt;
          &lt;bookmark:applications&gt;
            &lt;bookmark:application name="Gedit" exec="gedit %u" timestamp="1143053640" count="1"/&gt;
          &lt;/bookmark:applications&gt;
        &lt;/metadata&gt;
      &lt;/info&gt;
    &lt;/bookmark&gt;
  &lt;/xbel&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Glib::BookmarkFile</b> lets you parse, edit or create files containing lists of bookmarks to resources pointed to by URIs, with some meta-data bound to them, following the Desktop Bookmark Specification. The recent files support inside GTK+ uses this type of files to store the list of recently used files.</p>
<p>The syntax of bookmark files is described in detail in the Desktop Bookmarks Specification, here is a quick summary: bookmark files use a subclass of the XML Bookmark Exchange Language (XBEL) document format, defining meta-data such as the MIME type of the resource pointed by a bookmark, the list of applications that have registered the same URI and the visibility of the bookmark.</p> <h2>METHODS</h2> <h3>bookmarkfile = Glib::BookmarkFile-&gt;<b>new</b></h3> <h3>$bookmark_file-&gt;<b>add_application</b> ($uri, $name, $exec)</h3>
<ul> <li>$uri (string)</li> <li>$name (string or undef)</li> <li>$exec (string or undef)</li>
</ul>
<p>Adds the application with $name and $exec to the list of applications that have registered a bookmark for $uri into $bookmark_file.</p>
<p>Every bookmark inside a &quot;Glib::BookmarkFile&quot; must have at least an application registered. Each application must provide a name, a command line useful for launching the bookmark, the number of times the bookmark has been registered by the application and the last time the application registered this bookmark.</p>
<p>If $name is undef, the name of the application will be the same returned by <b>Glib::get_application_name()</b>; if $exec is undef, the command line will be a composition of the program name as returned by <b>Glib::get_prgname()</b> and the &quot;%u&quot; modifier, which will be expanded to the bookmark's URI.</p>
<p>This function will automatically take care of updating the registrations count and timestamping in case an application with the same $name had already registered a bookmark for $uri inside the bookmark file. If no bookmark for $uri is found one is created.</p> <h3>$bookmark_file-&gt;<b>add_group</b> ($uri, $group)</h3>
<ul> <li>$uri (string)</li> <li>$group (string)</li>
</ul>
<p>Adds $group to the list of groups to which the bookmark for $uri belongs to. If no bookmark for $uri is found one is created.</p> <h3>unix timestamp = $bookmark_file-&gt;<b>get_added</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl> <h3>$bookmark_file-&gt;<b>set_added</b> ($uri, $value)</h3>
<ul> <li>$uri (string)</li> <li>$value (unix timestamp)</li>
</ul>
<p>Sets the time the bookmark for $uri was added. If no bookmark for $uri is found one is created.</p> <h3>($exec, $count, $stamp) = $bookmark_file-&gt;<b>get_app_info</b> ($uri, $name)</h3>
<ul> <li>$uri (string)</li> <li>$name (string)</li>
</ul>
<p>Gets the registration information of $name for the bookmark for $uri. See <b>Glib::BookmarkFile::set_app_info()</b> for more information about the returned data.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_app_info</b> ($uri, $name, $exec, $count, $stamp)</h3>
<ul> <li>$uri (string)</li> <li>$name (string)</li> <li>$exec (string)</li> <li>$count (integer)</li> <li>$stamp (unix timestamp)</li>
</ul>
<p>Sets the meta-data of application $name inside the list of applications that have registered a bookmark for $uri inside $bookmark_file.</p>
<p>You should rarely use this method; use <b>Glib::BookmarkFile::add_application()</b> and <b>Glib::BookmarkFile::remove_application()</b> instead.</p>
<p>$name can be any UTF-8 encoded string used to identify an application. $exec can have one of these two modifiers: &quot;%f&quot;, which will be expanded as the local file name retrieved from the bookmark's URI; &quot;%u&quot;, which will be expanded as the bookmark's URI. The expansion is done automatically when retrieving the stored command line using the <b>Glib::BookmarkFile::get_app_info()</b> method. $count is the number of times the application has registered the bookmark; if it is &lt; 0, the current registration count will be increased by one, if it is 0, the application with $name will be removed from the list of registered applications. $stamp is the Unix time of the last registration, as returned by <b>time()</b>; if it is -1, the current time will be used.</p>
<p>If you try to remove an application by setting its registration count to zero, and no bookmark for $uri is found, %FALSE is returned and an exception is fired.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $bookmark_file-&gt;<b>get_applications</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Retrieves the names of the applications that have registered the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>get_description</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Gets the description of the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_description</b> ($uri, $description)</h3>
<ul> <li>$uri (string)</li> <li>$description (string)</li>
</ul>
<p>Sets the description of the bookmark for $uri. If no bookmark for $uri is found one is created.</p> <h3>list = $bookmark_file-&gt;<b>get_groups</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Retrieves the list of group names of the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_groups</b> ($uri, ...)</h3>
<ul> <li>$uri (string)</li> <li>... (list) one or more group names</li>
</ul>
<p>Sets a list of group names for the item with URI $uri. Each previously set group name list is removed. If no bookmark for $uri is found one is created.</p> <h3>boolean = $bookmark_file-&gt;<b>has_application</b> ($uri, $name)</h3>
<ul> <li>$uri (string)</li> <li>$name (string)</li>
</ul>
<p>Checks whether the bookmark for $uri inside $bookmark_file has been registered by application $name.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>boolean = $bookmark_file-&gt;<b>has_group</b> ($uri, $group)</h3>
<ul> <li>$uri (string)</li> <li>$group (string)</li>
</ul>
<p>Checks whether $group appears in the list of groups to which the bookmark for $uri belongs to.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>boolean = $bookmark_file-&gt;<b>has_item</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Looks whether the bookmark file has a bookmark for $uri.</p> <h3>($href, $mime_type) = $bookmark_file-&gt;<b>get_icon</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Gets the icon of the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_icon</b> ($uri, $href, $mime_type)</h3>
<ul> <li>$uri (string)</li> <li>$href (string or undef)</li> <li>$mime_type (string or undef)</li>
</ul>
<p>Sets the icon for the bookmark for $uri. If $href is undef, unsets the currently set icon.</p> <h3>boolean = $bookmark_file-&gt;<b>get_is_private</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_is_private</b> ($uri, $is_private)</h3>
<ul> <li>$uri (string)</li> <li>$is_private (boolean)</li>
</ul> <h3>$bookmark_file-&gt;<b>load_from_data</b> ($buf)</h3>
<dl> 
<dt>•</dt> 
<dd>$buf (scalar)</dd>
</dl>
<p>Parses a string containing a bookmark file structure.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>($full_path) = $bookmark_file-&gt;<b>load_from_data_dirs</b> ($file)</h3>
<dl> 
<dt>•</dt> 
<dd>$file (localized file name)</dd>
</dl>
<p>Parses a bookmark file, searching for it inside the data directories. If a file is found, it returns the full path.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>load_from_file</b> ($file)</h3>
<dl> 
<dt>•</dt> 
<dd>$file (localized file name)</dd>
</dl>
<p>Parses a bookmark file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>string = $bookmark_file-&gt;<b>get_mime_type</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Gets the MIME type of the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_mime_type</b> ($uri, $mime_type)</h3>
<ul> <li>$uri (string)</li> <li>$mime_type (string)</li>
</ul>
<p>Sets the MIME type of the bookmark for $uri. If no bookmark for $uri is found one is created.</p> <h3>unix timestamp = $bookmark_file-&gt;<b>get_modified</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl> <h3>$bookmark_file-&gt;<b>set_modified</b> ($uri, $value)</h3>
<ul> <li>$uri (string)</li> <li>$value (unix timestamp)</li>
</ul>
<p>Sets the time the bookmark for $uri was last modified. If no bookmark for $uri is found one is created.</p> <h3>$bookmark_file-&gt;<b>move_item</b> ($old_uri, $new_uri)</h3>
<ul> <li>$old_uri (string)</li> <li>$new_uri (string or undef)</li>
</ul>
<p>Changes the URI of a bookmark item from $old_uri to $new_uri. Any existing bookmark for $new_uri will be overwritten. If $new_uri is undef, then the bookmark is removed.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>remove_application</b> ($uri, $name)</h3>
<ul> <li>$uri (string)</li> <li>$name (string)</li>
</ul>
<p>Removes application registered with $name from the list of applications that have registered a bookmark for $uri inside $bookmark_file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>remove_group</b> ($uri, $group)</h3>
<ul> <li>$uri (string)</li> <li>$group (string)</li>
</ul>
<p>Removes $group from the list of groups to which the bookmark for $uri belongs to.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>remove_item</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Removes the bookmark for $uri from the bookmark file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>integer = $bookmark_file-&gt;<b>get_size</b></h3>
<p>Gets the number of bookmarks inside the bookmark file.</p> <h3>$bookmark_file-&gt;<b>get_title</b> ($uri, $title)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl>
<p>Gets the title of the bookmark for $uri.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>set_title</b> ($uri, $title)</h3>
<ul> <li>$uri (string)</li> <li>$title (string)</li>
</ul>
<p>Sets the title of the bookmark for $uri. If no bookmark for $uri is found one is created.</p> <h3>string = $bookmark_file-&gt;<b>to_data</b></h3>
<p>Returns the bookmark file as a string.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>$bookmark_file-&gt;<b>to_file</b> ($file)</h3>
<dl> 
<dt>•</dt> 
<dd>$file (localized file name)</dd>
</dl>
<p>Saves the contents of a bookmark file into a file. The write operation is guaranteed to be atomic by writing the contents of the bookmark file to a temporary file and then moving the file to the target file.</p>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>list = $bookmark_file-&gt;<b>get_uris</b></h3>
<p>Returns the URI of all the bookmarks in the bookmark file.</p> <h3>unix timestamp = $bookmark_file-&gt;<b>get_visited</b> ($uri)</h3>
<dl> 
<dt>•</dt> 
<dd>$uri (string)</dd>
</dl> <h3>$bookmark_file-&gt;<b>set_visited</b> ($uri, $value)</h3>
<ul> <li>$uri (string)</li> <li>$value (unix timestamp)</li>
</ul>
<p>Sets the time the bookmark for $uri was last visited. If no bookmark for $uri is found one is created.</p> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
