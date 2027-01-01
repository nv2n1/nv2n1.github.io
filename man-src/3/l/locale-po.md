---
title: "Locale::PO(3)"
name: "locale-po"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po/"
description: "Locale::PO – Perl module for manipulating .po entries from GNU gettext"
---

<p>Locale::PO – Perl module for manipulating .po entries from GNU gettext</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::PO;
    $po = new Locale::PO([-option=&gt;value,...])
    [$string =] $po-&gt;msgid([new string]);
    [$string =] $po-&gt;msgstr([new string]);
    [$string =] $po-&gt;comment([new string]);
    [$string =] $po-&gt;automatic([new string]);
    [$string =] $po-&gt;reference([new string]);
    [$value =] $po-&gt;fuzzy([value]);
    [$value =] $po-&gt;add_flag('c-format');
    print $po-&gt;dump;
    $quoted_string = $po-&gt;quote($string);
    $string = $po-&gt;dequote($quoted_string);
    $aref = Locale::PO-&gt;load_file_asarray(&lt;filename&gt;,[encoding]);
    $href = Locale::PO-&gt;load_file_ashash(&lt;filename&gt;,[encoding]);
    Locale::PO-&gt;save_file_fromarray(&lt;filename&gt;,$aref,[encoding]);
    Locale::PO-&gt;save_file_fromhash(&lt;filename&gt;,$href,[encoding]);</code></pre><h2>DESCRIPTION</h2>
<p>This module simplifies management of GNU gettext .po files and is an alternative to using emacs po-mode. It provides an object-oriented interface in which each entry in a .po file is a Locale::PO object.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my Locale::PO $po = new Locale::PO;
    my Locale::PO $po = new Locale::PO(%options);
    </pre> <p>Create a new Locale::PO object to represent a po entry. You can optionally set the attributes of the entry by passing a list/hash of the form:</p>  <pre>    -option=&gt;value, -option=&gt;value, etc.
    </pre> <p>Where options are msgid, msgid_plural, msgstr, msgctxt, comment, automatic, reference, fuzzy_msgctxt, fuzzy_msgid, fuzzy_msgid_plural, fuzzy, and c-format. See accessor methods below.</p> <p>To generate a po file header, add an entry with an empty msgid, like this:</p>  <pre>    $po = new Locale::PO(-msgid=&gt;'', -msgstr=&gt;
            &quot;Project-Id-Version: PACKAGE VERSION\\n&quot; .
            &quot;PO-Revision-Date: YEAR-MO-DA HO:MI +ZONE\\n&quot; .
            &quot;Last-Translator: FULL NAME &lt;EMAIL@ADDRESS&gt;\\n&quot; .
            &quot;Language-Team: LANGUAGE &lt;LL@li.org&gt;\\n&quot; .
            &quot;MIME-Version: 1.0\\n&quot; .
            &quot;Content-Type: text/plain; charset=CHARSET\\n&quot; .
            &quot;Content-Transfer-Encoding: ENCODING\\n&quot;);
    </pre> </dd> 
<dt>msgid</dt> 
<dd>Set or get the untranslated string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>msgid_plural</dt> 
<dd>Set or get the untranslated plural string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>msgstr</dt> 
<dd>Set or get the translated string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>msgstr_n</dt> 
<dd>Get or set the translations if there are purals involved. Takes and returns a hashref where the keys are the 'N' case and the values are the strings. eg:  <pre>    $po-&gt;msgstr_n(
        {
            0 =&gt; 'found %d plural translations',
            1 =&gt; 'found %d singular translation',
        }
    );
    </pre> <p>This method expects the new strings in unquoted form but returns the current strings in quoted form.</p> </dd> 
<dt>msgctxt</dt> 
<dd>Set or get the translation context string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>fuzzy_msgid</dt> 
<dd>Set or get the outdated untranslated string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>fuzzy_msgid_plural</dt> 
<dd>Set or get the outdated untranslated plural string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>fuzzy_msgctxt</dt> 
<dd>Set or get the outdated translation context string from the object. <p>This method expects the new string in unquoted form but returns the current string in quoted form.</p> </dd> 
<dt>obsolete</dt> 
<dd>Returns 1 if the entry is obsolete. Obsolete entries have their msgid, msgid_plural, msgstr, msgstr_n and msgctxt lines commented out with &quot;#~&quot; <p>When using load_file_ashash, non-obsolete entries will always replace obsolete entries with the same msgid.</p> </dd> 
<dt>comment</dt> 
<dd>Set or get translator comments from the object. <p>If there are no such comments, then the value is undef. Otherwise, the value is a string that contains the comment lines delimited with &quot;\n&quot;. The string includes neither the &quot;# &quot; at the beginning of each comment line nor the newline at the end of the last comment line.</p> </dd> 
<dt>automatic</dt> 
<dd>Set or get automatic comments from the object (inserted by emacs po-mode or xgettext). <p>If there are no such comments, then the value is undef. Otherwise, the value is a string that contains the comment lines delimited with &quot;\n&quot;. The string includes neither the &quot;#. &quot; at the beginning of each comment line nor the newline at the end of the last comment line.</p> </dd> 
<dt>reference</dt> 
<dd>Set or get reference marking comments from the object (inserted by emacs po-mode or gettext).</dd> 
<dt>fuzzy</dt> 
<dd>Set or get the fuzzy flag on the object (&quot;check this translation&quot;). When setting, use 1 to turn on fuzzy, and 0 to turn it off.</dd> 
<dt>c_format</dt> 
<dd>Set or get the c-format or no-c-format flag on the object. <p>This can take 3 values: 1 implies c-format, 0 implies no-c-format, and undefined implies neither.</p> </dd> 
<dt>php_format</dt> 
<dd>Set or get the php-format or no-php-format flag on the object. <p>This can take 3 values: 1 implies php-format, 0 implies no-php-format, and undefined implies neither.</p> </dd> 
<dt>has_flag</dt> 
<dd> <pre>    if ($po-&gt;has_flag('perl-format')) {
            ...
    }
    </pre> <p>Returns true if the flag exists in the entry's #~ comment</p> </dd> 
<dt>add_flag</dt> 
<dd> <pre>    $po-&gt;add_flag('perl-format');
    </pre> <p>Adds the flag to the #~ comment</p> </dd> 
<dt>remove_flag</dt> 
<dd> <pre>    $po-&gt;remove_flag('perl-format');
    </pre> <p>Removes the flag from the #~ comment</p> </dd> 
<dt>loaded_line_number</dt> 
<dd>When using one of the load_file_as* methods, this will return the line number that the entry started at in the file.</dd> 
<dt>dump</dt> 
<dd>Returns the entry as a string, suitable for output to a po file.</dd> 
<dt>quote</dt> 
<dd>Applies po quotation rules to a string, and returns the quoted string. The quoted string will have all existing double-quote characters escaped by backslashes, and will be enclosed in double quotes.</dd> 
<dt>dequote</dt> 
<dd>Returns a quoted po string to its natural form.</dd> 
<dt>load_file_asarray</dt> 
<dd>Given the filename of a po-file, reads the file and returns a reference to a list of Locale::PO objects corresponding to the contents of the file, in the same order. Accepts an optional encoding parameter (e.g. &quot;utf8&quot;) which defines how the po-file's input stream will be configured.</dd> 
<dt>load_file_ashash</dt> 
<dd>Given the filename of a po-file, reads the file and returns a reference to a hash of Locale::PO objects corresponding to the contents of the file. The hash keys are the untranslated strings, so this is a cheap way to remove duplicates. The method will prefer to keep entries that have been translated. Accepts an optional encoding parameter (e.g. &quot;utf8&quot;) which defines how the po-file's input stream will be configured.</dd> 
<dt>save_file_fromarray</dt> 
<dd>Given a filename and a reference to a list of Locale::PO objects, saves those objects to the file, creating a po-file. Accepts an optional encoding parameter (e.g. &quot;utf8&quot;) which defines how the po-file's output stream will be configured.</dd> 
<dt>save_file_fromhash</dt> 
<dd>Given a filename and a reference to a hash of Locale::PO objects, saves those objects to the file, creating a po-file. The entries are sorted alphabetically by untranslated string. Accepts an optional encoding parameter (e.g. &quot;utf8&quot;) which defines how the po-file's output stream will be configured.</dd>
</dl> <h2>AUTHOR</h2>
<p>Maintainer: Ken Prows, perl@xev.net</p>
<p>Original version by: Alan Schwartz, alansz@pennmush.org</p> <h2>BUGS</h2>
<p>If you load_file_as* then save_file_from*, the output file may have slight cosmetic differences from the input file (an extra blank line here or there).</p>
<p>msgid, msgid_plural, msgstr, msgstr_n and msgctxt expect a non-quoted string as input, but return quoted strings. I'm hesitant to change this in fear of breaking the modules/scripts of people already using Locale::PO.</p>
<p>Locale::PO requires blank lines between entries, but Uniforum style PO files don't have any.</p>
<p>Please submit all bug requests using CPAN's ticketing system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1).</p>
