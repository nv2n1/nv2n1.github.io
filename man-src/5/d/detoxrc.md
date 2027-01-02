---
title: "detoxrc(5)"
name: "detoxrc"
section: "5"
letter: "d"
url: "/docs/linux/man/5-detoxrc/"
description: "detoxrc – configuration file for detox(1)"
---

<p><code>detoxrc</code> – configuration file for detox(1)</p> <h2>OVERVIEW</h2>
<p><code>detox</code> allows for configuration of its sequences through config files. This document describes how these files work.</p> <h2>IMPORTANT</h2>
<p>When setting up a new set of rules, the <var>safe</var> and <var>wipeup</var> filters should always be run after a translating filter (or series thereof), such as the <var>utf_8</var> or the <var>uncgi</var> filters. Otherwise, the risk of introducing difficult characters into the filename is introduced.</p> <h2>SYNTAX</h2>
<p>The format of this configuration file is C-like. It is based loosely off the configuration files used by <code>named</code>. Each statement is semicolon terminated, and modifiers on a particular statement are generally contained within braces.</p>
<dl> 
<dt><code>sequence</code> &quot;<var>name</var>&quot; {<var>sequence; ...</var>};</dt> 
<dd>Defines a sequence of filters to run a filename through. <var>name</var> specifies how the user will refer to the particular sequence during runtime. Quotes around the sequence name are generally optional, but should be used if the sequence name does not start with a letter. <p>There is a special sequence, named <var>default</var>, which is the default sequence used by <code>detox</code>. This can be overridden through the command line option <code>-s</code> or the environmental variable <code>DETOX_SEQUENCE</code>.</p> <p>Sequence names are case sensitive and unique throughout all sequences; that is, if a system-wide file defines <var>normal_seq</var> and a user has a sequence with the same name in their .detoxrc, the users' <var>normal_seq</var> will replace the system-wide version.</p> </dd> 
<dt><code>ignore</code> {<code>filename</code> &quot;<var>filename</var>&quot;; ...};</dt> 
<dd>Any filename listed here will be ignored during recursion. Note that all files beginning with a period, such as .git or .config will be ignored by <code>detox</code> during recursion.</dd> 
<dt><code># comments</code></dt> 
<dd>Any thing after a # on any line is ignored.</dd>
</dl> <h3>SEQUENCES</h3>
<p>All of these statements occur within a <code>sequence</code> block.</p>
<dl> 
<dt><code>iso8859_1</code>;</dt> <dd style="width: auto;"> </dd> 
<dt><code>iso8859_1</code> {<code>builtin</code> &quot;<var>name</var>&quot;;};</dt> <dd style="width: auto;"> </dd> 
<dt><code>iso8859_1</code> {<code>filename</code> &quot;<var>/path/to/filename</var>&quot;;};</dt> 
<dd>This transcodes ISO-8859-1 characters between 0xA0 and 0xFF into their UTF-8 equivalents, with a few exceptions. The output is not necessarily safe, and should also be run through the <var>safe</var> filter. <p>If <var>builtin</var> is specified, a builtin table with the name specified will be used.</p> <p>Under normal circumstances, the filename syntax is not needed. <code>detox</code> looks in several locations for a file called iso8859_1.tbl, which is a set of rules defining how an ISO-8859-1 character should be translated. If <code>detox</code> can't find the translation table, it will fall back on the builtin table iso8859_1.</p> <p>You can also download or create your own, and tell <code>detox</code> the location of it using the filename syntax shown above.</p> <p>You can chain together multiple <var>iso8859_1</var> filters, as long as the default value of all but the last one it empty. This is explained in detox.tbl(5).</p> <p>This filter is mutually exclusive with the <var>utf_8</var> filter.</p> </dd> 
<dt><code>utf_8</code>;</dt> <dd style="width: auto;"> </dd> 
<dt><code>utf_8</code> {<code>builtin</code> &quot;<var>name</var>&quot;;};</dt> <dd style="width: auto;"> </dd> 
<dt><code>utf_8</code> {<code>filename</code> &quot;<var>/path/to/filename</var>&quot;;};</dt> 
<dd>This filters Unicode control characters, encoded using UTF-8. <p>This operates in a manner similar to <var>iso8859_1</var>, except it looks for a translation table called unicode.tbl.</p> <p>Similar to the <var>iso8859_1</var> filter, an internal table exists, based on the stock translation table, called unicode.</p> </dd> 
<dt><code>uncgi</code>;</dt> 
<dd>This translates CGI-escaped strings into their ASCII equivalents. The output of this is not necessarily safe, and should be run through the <var>safe</var> filter, at the least.</dd> 
<dt><code>safe</code>;</dt> <dd style="width: auto;"> </dd> 
<dt><code>safe</code> {<code>builtin</code> &quot;<var>name</var>&quot;;};</dt> <dd style="width: auto;"> </dd> 
<dt><code>safe</code> {<code>filename</code> &quot;<var>/path/to/filename</var>&quot;;};</dt> 
<dd>This could also be called &quot;safe for Unix-like operating systems&quot;. It translates characters that are difficult to work with in Unix environments into characters that are not. <p>Similar to the <var>iso8859_1</var> and <var>utf_8</var> filters, this can be controlled using a translation table. This filter also has an internal version of the translation table, which can be accessed via the builtin table <var>safe</var>.</p> </dd> 
<dt><code>wipeup</code>;</dt> <dd style="width: auto;"> </dd> 
<dt><code>wipeup</code> {<code>remove_trailing</code>;};</dt> 
<dd>Reduces any series of underscores or dashes to a single character. The dash takes precedence. <p>If <code>remove_trailing</code> is set, then periods are added to the set of characters to work on. The period then takes precedence, followed by the dash.</p> <p>If a hash character, underscore, or dash are present at the start of the filename, they will be removed.</p> </dd> 
<dt><code>max_length</code> {<code>length</code> <var>value</var>;};</dt> 
<dd>This trims a filename down to the length specified (or less). It is conscious of extensions and attempts to preserve anything following the last period in a filename. <p>For instance, given a max length of 12, and a filename of this_is_my_file.txt, the filter would output this_is_.txt.</p> </dd> 
<dt><code>lower</code>;</dt> 
<dd>This translates uppercase characters into lowercase characters. It only works on ASCII characters.</dd>
</dl> <h2>BUILTIN TABLES</h2>
<dl> 
<dt>cp1252</dt> 
<dd>A translation table for transcoding CP-1252 characters to UTF-8, with a few exceptions. This is no longer a common use case, and has been moved to a separate table.</dd> 
<dt>iso8859_1</dt> 
<dd>A translation table for transcoding single-byte characters with the high bit set from ISO-8859-1 to UTF-8.</dd> 
<dt>safe</dt> 
<dd>A replacement table for characters that are hard to work with under Unix and Unix-like OSs.</dd> 
<dt>unicode</dt> 
<dd>A translation table for converting multi-byte control characters encoded in UTF-8 to safe characters.</dd>
</dl> <h2>EXAMPLES</h2> <pre># filter UTF-8 control characters to ASCII (using chained tables), clean up
sequence utf8 {
  utf_8 {
    filename &quot;/usr/local/share/detox/custom.tbl&quot;;
  };
  utf_8 {
    builtin &quot;unicode&quot;;
  };
  safe {
    builtin &quot;safe&quot;;
  };
  wipeup {
    remove_trailing;
  };
  max_length {
    length 128;
  };
};
# decode CGI, transcode CP-1252 to UTF-8, clean up
sequence &quot;cgi-cp1252&quot; {
  uncgi;
  iso8859_1 {
    builtin &quot;cp1252&quot;;
  };
  safe {
    builtin &quot;safe&quot;;
  };
};</pre> <h2>SEE ALSO</h2>
<p>detox(1), inline-detox(1), detox.tbl(5), <a href="/docs/linux/man/7-ascii/">ascii</a>(7), <a href="/docs/linux/man/7-iso_8859-1/">iso_8859-1</a>(7), <a href="/docs/linux/man/7-unicode/">unicode</a>(7), <a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</p> <h2>AUTHORS</h2>
<p>detox was written by Doug Harple.</p>
