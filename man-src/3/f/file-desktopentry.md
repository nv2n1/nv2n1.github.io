---
title: "File::DesktopEntry(3)"
name: "file-desktopentry"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-desktopentry/"
description: "File::DesktopEntry – Object to handle .desktop files"
---

<p>File::DesktopEntry – Object to handle .desktop files</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::DesktopEntry;
    my $entry = File::DesktopEntry-&gt;new('firefox');
    print "Using ".$entry-&gt;Name." to open http://perl.org\n";
    $entry-&gt;run('http://perl.org');</code></pre><h2>DESCRIPTION</h2>
<p>This module is designed to work with <i>.desktop</i> files. The format of these files is specified by the freedesktop &quot;Desktop Entry&quot; specification. This module can parse these files but also knows how to run the applications defined by these files.</p>
<p>For this module version 1.0 of the specification was used.</p>
<p>This module was written to support File::MimeInfo::Applications.</p>
<p>Please remember: case is significant for the names of Desktop Entry keys.</p> <h2>VARIABLES</h2>
<p>You can set the global variable $File::DesktopEntry::VERBOSE. If set the module prints a warning every time a command gets executed.</p>
<p>The global variable $File::DesktopEntry::LOCALE tells you what the default locale being used is. However, changing it will not change the default locale.</p> <h2>AUTOLOAD</h2>
<p>All methods that start with a capital are autoloaded as get(KEY) where key is the autoloaded method name.</p> <h2>METHODS</h2>
<dl> 
<dt>new(FILE)</dt> 
 
<dt>new(\$TEXT)</dt> 
 
<dt>new(NAME)</dt> 
<dd>Constructor. FILE, NAME or TEXT are optional arguments. <p>When a name is given (a string without '&quot;/&quot;', '&quot;\&quot;' or '&quot;.&quot;') a lookup is done using File::BaseDir. If the file found in this lookup is not writable or if no file was found, the XDG_DATA_HOME path will be used when writing.</p> </dd> 
<dt>lookup(NAME)</dt> 
<dd>Returns a filename for a desktop entry with desktop file id NAME.</dd> 
<dt>wants_uris( )</dt> 
<dd>Returns true if the Exec string for this desktop entry specifies that the application uses URIs instead of paths. This can be used to determine whether an application uses a VFS library.</dd> 
<dt>wants_list( )</dt> 
<dd>Returns true if the Exec string for this desktop entry specifies that the application can handle multiple arguments at once.</dd> 
<dt>run(@FILES)</dt> 
<dd>Forks and runs the application specified in this Desktop Entry with arguments FILES as a background process. Returns the pid. <p>The child process fails when this is not a Desktop Entry of type Application or if the Exec key is missing or invalid.</p> <p>If the desktop entry specifies that the program needs to be executed in a terminal the $TERMINAL environment variable is used. If this variable is not set &quot;x-terminal-emulator -e&quot; is used as default on Debian systems.</p> <p>(On Windows this method returns a Win32::Process object.)</p> </dd> 
<dt>system(@FILES)</dt> 
<dd>Like run() but using the system() system call. It only return after the application has ended.</dd> 
<dt>exec(@FILES)</dt> 
<dd>Like run() but using the exec() system call. This method is expected not to return but to replace the current process with the application you try to run. <p>On Windows this method doesn't always work the way you want it to due to the fork() emulation on this platform. Try using run() or system() instead.</p> </dd> 
<dt>parse_Exec(@FILES)</dt> 
<dd>Expands the Exec format in this desktop entry with. Returns a properly quoted string in scalar context or a list of words in list context. Dies when the Exec key is invalid. <p>It supports the following fields:</p>  <pre>    %f    single file
    %F    multiple files
    %u    single url
    %U    multiple urls
    %i    Icon field prefixed by --icon
    %c    Name field, possibly translated
    %k    location of this .desktop file
    %%    literal '%'
    </pre> <p>If necessary this method tries to convert between paths and URLs but this is not perfect.</p> <p>Fields that are deprecated, but (still) supported by this module:</p>  <pre>    %d    single directory
    %D    multiple directories
    </pre> <p>The fields %n, %N, %v and %m are deprecated and will cause a warning if $VERBOSE is used. Any other unknown fields will cause an error.</p> <p>The fields %F, %U, %D and %i can only occur as separate words because they expand to multiple arguments.</p> <p>Also see &quot;LIMITATIONS&quot;.</p> </dd> 
<dt>get(KEY)</dt> 
 
<dt>&quot;get(GROUP, KEY)&quot;</dt> 
<dd>Get a value for KEY from GROUP. If GROUP is not specified 'Desktop Entry' is used. All values are treated as string, so e.g. booleans will be returned as the literal strings &quot;true&quot; and &quot;false&quot;. <p>When KEY does not contain a language code you get the translation in the current locale if available or a sensible default. The request a specific language you can add the language part. E.g. &quot;$entry-&gt;get('Name[nl_NL]')&quot; can return either the value of the 'Name[nl_NL]', the 'Name[nl]' or the 'Name' key in the Desktop Entry file. Exact language parsing order can be found in the spec. To force you get the untranslated key use either 'Name[C]' or 'Name[POSIX]'.</p> </dd> 
<dt>&quot;set(KEY =&gt; VALUE, ...)&quot;</dt> 
 
<dt>&quot;set(GROUP, KEY =&gt; VALUE, ...)&quot;</dt> 
<dd>Set values for one or more keys. If GROUP is not given &quot;Desktop Entry&quot; is used. All values are treated as strings, backslashes, newlines and tabs are escaped. To set a boolean key you need to use the literal strings &quot;true&quot; and &quot;false&quot;. <p>Unlike the get() call languages are not handled automatically for set(). KEY should include the language part if you want to set a translation. E.g. &quot;$entry-&gt;set(&quot;Name[nl_NL]&quot; =&gt; &quot;Tekst Verwerker&quot;)&quot; will set a Dutch translation for the Name key. Using either &quot;Name[C]&quot; or &quot;Name[POSIX]&quot; will be equivalent with not giving a language argument.</p> <p>When setting the Exec key without specifying a group it will be parsed and quoted correctly as required by the spec. You can use quoted arguments to include whitespace in a argument, escaping whitespace does not work. To circumvent this quoting explicitly give the group name 'Desktop Entry'.</p> </dd> 
<dt>text()</dt> 
<dd>Returns the (modified) text of the file.</dd> 
<dt>read(FILE)</dt> 
 
<dt>read(\$SCALAR)</dt> 
<dd>Read Desktop Entry data from file or memory buffer. Without argument defaults to file given at constructor. <p>If you gave a file, text buffer or name to the constructor this method will be called automatically.</p> </dd> 
<dt>read_fh(IO)</dt> 
<dd>Read Desktop Entry data from filehandle or IO object.</dd> 
<dt>write(FILE)</dt> 
<dd>Write the Desktop Entry data to FILE. Without arguments it writes to the filename given to the constructor if any. <p>The keys Name and Type are required. Type can be either &quot;Application&quot;, &quot;Link&quot; or &quot;Directory&quot;. For an application set the optional key &quot;Exec&quot;. For a link set the &quot;URL&quot; key.</p> </dd>
</dl> <h3>Backwards Compatibility</h3>
<p>Methods supported for backwards compatibility with 0.02.</p>
<dl> 
<dt>new_from_file(FILE)</dt> 
<dd>Alias for new(FILE).</dd> 
<dt>new_from_data(TEXT)</dt> 
<dd>Alias for new(\$TEXT).</dd> 
<dt>&quot;get_value(NAME, GROUP, LANG)&quot;</dt> 
<dd>Identical to &quot;get(GROUP, &quot;NAME[LANG]&quot;)&quot;. LANG defaults to 'C', GROUP is optional.</dd>
</dl> <h2>NON-UNIX PLATFORMS</h2>
<p>This module has a few bits of code to make it work on Windows. It handles &quot;file://&quot; uri a bit different and it uses Win32::Process. On other platforms your mileage may vary.</p>
<p>Please note that the specification is targeting Unix platforms only and will only have limited relevance on other platforms. Any platform-dependent behavior in this module should be considered an extension of the spec.</p> <h2>LIMITATIONS</h2>
<p>If you try to exec a remote file with an application that can only handle files on the local file system we should -according to the spec- download the file to a temp location. This is not supported. Use the wants_uris() method to check if an application supports urls.</p>
<p>The values of the various Desktop Entry keys are not parsed (except for the Exec key). This means that booleans will be returned as the strings &quot;true&quot; and &quot;false&quot; and lists will still be &quot;;&quot; separated.</p>
<p>If the icon is given as name and not as path it should be resolved for the %i code in the Exec key. We need a separate module for the icon spec to deal with this.</p>
<p>According to the spec comments can contain any encoding. However since this module read files as utf8, invalid UTF-8 characters in a comment will cause an error.</p>
<p>There is no support for Legacy-Mixed Encoding. Everybody is using utf8 now ... right ?</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg (Pardus) &lt;pardus@cpan.org&gt;</p>
<p>Maintained by Michiel Beijen &lt;michielb@cpan.org&gt;</p>
<p>Copyright (c) 2005, 2007 Jaap G Karssenberg. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://standards.freedesktop.org/desktop-entry-spec/desktop-entry-spec-latest.html&gt;</p>
<p>File::BaseDir and File::MimeInfo::Applications</p>
<p>X11::FreeDesktop::DesktopEntry</p>
