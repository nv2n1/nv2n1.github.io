---
title: "Mail::SpamAssassin::Plugin::ExtractText(3)"
name: "mail-spamassassin-plugin-extracttext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-extracttext/"
description: "ExtractText – extracts text from documenmts."
---

<p>ExtractText – extracts text from documenmts.</p> <h2>SYNOPSIS</h2>
<p>loadplugin Mail::SpamAssassin::Plugin::ExtractText</p><p>ifplugin Mail::SpamAssassin::Plugin::ExtractText</p><pre><code>  extracttext_external  pdftotext  /usr/bin/pdftotext -nopgbrk -layout -enc UTF-8 {} -
  extracttext_use       pdftotext  .pdf application/pdf
  # http://docx2txt.sourceforge.net
  extracttext_external  docx2txt   /usr/bin/docx2txt {} -
  extracttext_use       docx2txt   .docx application/docx
  extracttext_external  antiword   /usr/bin/antiword -t -w 0 -m UTF-8.txt {}
  extracttext_use       antiword   .doc application/(?:vnd\.?)?ms-?word.*
  extracttext_external  unrtf      /usr/bin/unrtf --nopict {}
  extracttext_use       unrtf      .doc .rtf application/rtf text/rtf
  extracttext_external  odt2txt    /usr/bin/odt2txt --encoding=UTF-8 {}
  extracttext_use       odt2txt    .odt .ott application/.*?opendocument.*text
  extracttext_use       odt2txt    .sdw .stw application/(?:x-)?soffice application/(?:x-)?starwriter
  extracttext_external  tesseract  {OMP_THREAD_LIMIT=1} /usr/bin/tesseract -c page_separator= {} -
  extracttext_use       tesseract  .jpg .png .bmp .tif .tiff image/(?:jpeg|png|x-ms-bmp|tiff)
  # QR-code decoder
  extracttext_external  zbar       /usr/bin/zbarimg -q -D {}
  extracttext_use       zbar       .jpg .png .pdf image/(?:jpeg|png) application/pdf
  add_header   all          ExtractText-Flags _EXTRACTTEXTFLAGS_
  header       PDF_NO_TEXT  X-ExtractText-Flags =~ /\bpdftotext_NoText\b/
  describe     PDF_NO_TEXT  PDF without text
  score        PDF_NO_TEXT  0.001
  header       DOC_NO_TEXT  X-ExtractText-Flags =~ /\b(?:antiword|openxml|unrtf|odt2txt)_NoText\b/
  describe     DOC_NO_TEXT  Document without text
  score        DOC_NO_TEXT  0.001
  header       EXTRACTTEXT  exists:X-ExtractText-Flags
  describe     EXTRACTTEXT  Email processed by extracttext plugin
  score        EXTRACTTEXT  0.001</code></pre><p>endif</p><h2>DESCRIPTION</h2>
<p>This module uses external tools to extract text from message parts, and then sets the text as the rendered part. External tool must output plain text, not HTML or other non-textual result.</p>
<p>How to extract text is completely configurable, and based on MIME part type and file name.</p> <h2>CONFIGURATION</h2>
<p>All configuration lines in user_prefs files will be ignored.</p>
<dl> 
<dt>extracttext_maxparts (default: 10)</dt> 
<dd>Configure the maximum mime parts number to analyze, a value of 0 means all mime parts will be analyzed</dd> 
<dt>extracttext_timeout (default: 5 10)</dt> 
<dd>Configure the timeout in seconds of external tool checks, per attachment. <p>Second argument speficies maximum total time for all checks.</p> </dd>
</dl> <h3>Tools</h3>
<dl> 
<dt>extracttext_use</dt> 
<dd>Specifies what tool to use for what message parts. <p>The general syntax is</p> <p>extracttext_use &quot;name&quot; &quot;specifiers&quot;</p> </dd> 
<dt>name</dt> 
<dd>the internal name of a tool.</dd> 
<dt>specifiers</dt> 
<dd>File extension and regular expressions for file names and MIME types. The regular expressions are anchored to beginning and end.</dd>
</dl>
<p><i>Examples</i></p>

<pre>        extracttext_use  antiword  .doc application/(?:vnd\.?)?ms-?word.*
        extracttext_use  openxml   .docx .dotx .dotm application/(?:vnd\.?)openxml.*?word.*
        extracttext_use  openxml   .doc .dot application/(?:vnd\.?)?ms-?word.*
        extracttext_use  unrtf     .doc .rtf application/rtf text/rtf
</pre>
<dl> 
<dt>extracttext_external</dt> 
<dd>Defines an external tool. The tool must read a document on standard input or from a file and write text to standard output. <p>The special keyword &quot;{}&quot; will be substituted at runtime with the temporary filename to be scanned by the external tool.</p> <p>Environment variables can be defined with &quot;{KEY=VALUE}&quot;, these strings will be removed from commandline.</p> <p>It is required that commandline used outputs result directly to STDOUT.</p> <p>The general syntax is</p> <p>extracttext_external &quot;name&quot; &quot;command&quot; &quot;parameters&quot;</p> </dd> 
<dt>name</dt> 
<dd>The internal name of this tool.</dd> 
<dt>command</dt> 
<dd>The full path to the external command to run.</dd> 
<dt>parameters</dt> 
<dd>Parameters for the external command. The temporary file name containing the document will be automatically added as last parameter.</dd>
</dl>
<p><i>Examples</i></p>

<pre>        extracttext_external  antiword  /usr/bin/antiword -t -w 0 -m UTF-8.txt {} -
        extracttext_external  unrtf     /usr/bin/unrtf --nopict {}
        extracttext_external  odt2txt   /usr/bin/odt2txt --encoding=UTF-8 {}
</pre> <h3>Metadata</h3>
<p>The plugin adds some pseudo headers to the message. These headers are seen by the bayes system, and can be used in normal SpamAssassin rules.</p>
<p>The headers are also available as template tags as noted below.</p>
<p><i>Example</i></p>
<p>The fictional example headers below are based on a message containing this:</p>
<dl> 
<dt>1 A perfectly normal PDF.</dt> 
 
<dt>2 An OpenXML document with a word document inside. Neither Office document contains text.</dt> 

</dl>
<p><i>Headers</i></p>
<dl> 
<dt>X-ExtractText-Chars</dt> 
<dd>Tag: _EXTRACTTEXTCHARS_ <p>Contains a count of characters that were extracted.</p> <p>X-ExtractText-Chars: 10970</p> </dd> 
<dt>X-ExtractText-Words</dt> 
<dd>Tag: _EXTRACTTEXTWORDS_ <p>Contains a count of &quot;words&quot; that were extracted.</p> <p>X-ExtractText-Chars: 1599</p> </dd> 
<dt>X-ExtractText-Tools</dt> 
<dd>Tag: _EXTRACTTEXTTOOLS_ <p>Contains chains of tools used for extraction.</p> <p>X-ExtractText-Tools: pdftotext openxml_antiword</p> </dd> 
<dt>X-ExtractText-Types</dt> 
<dd>Tag: _EXTRACTTEXTTYPES_ <p>Contains chains of MIME types for parts found during extraction.</p> <p>X-ExtractText-Types: application/pdf; application/vnd.openxmlformats-officedocument.wordprocessingml.document, application/ms-word</p> </dd> 
<dt>X-ExtractText-Extensions</dt> 
<dd>Tag: _EXTRACTTEXTEXTENSIONS_ <p>Contains chains of canonicalized file extensions for parts found during extraction.</p> <p>X-ExtractText-Extensions: pdf docx</p> </dd> 
<dt>X-ExtractText-Flags</dt> 
<dd>Tag: _EXTRACTTEXTFLAGS_ <p>Contains notes from the plugin.</p> <p>X-ExtractText-Flags: openxml_NoText</p> </dd> 
<dt>X-ExtractText-Uris</dt> 
<dd>Tag: _EXTRACTTEXTURIS_ <p>Contains uris extracted from the plugin.</p> <p>X-ExtractText-Uris: https://spamassassin.apache.org</p> </dd>
</dl>
<p><i>Rules</i></p>
<p>Example:</p>

<pre>        header    PDF_NO_TEXT  X-ExtractText-Flags =~ /\bpdftotext_Notext\b/
        describe  PDF_NO_TEXT  PDF without text
</pre> <h2>ADMINISTRATOR SETTINGS</h2>
<dl> 
<dt>extracttext_cache_type (default: none)</dt> 
<dd>The cache type that is being utilized. Currently only supported value is &quot;dbi&quot; that implies &quot;extracttext_cache_dsn&quot; is a DBI connect string. DBI module is required. <p>Example: extracttext_cache_type dbi</p> </dd> 
<dt>extracttext_cache_dsn		(default: none)</dt> 
<dd>The DBI dsn of the database to use. <p>For SQLite, the database will be created automatically if it does not already exist, the supplied path and file must be read/writable by the user running spamassassin or spamd.</p> <p>For MySQL/MariaDB or PostgreSQL, see sql-directory for database table creation clauses.</p> <p>You will need to have the proper DBI module for your database. For example DBD::SQLite, DBD::mysql, DBD::MariaDB or DBD::Pg.</p> <p>Minimum required SQLite version is 3.24.0 (available from DBD::SQLite 1.59_01).</p> <p>Examples:</p>  <pre> extracttext_cache_dsn dbi:SQLite:dbname=/var/lib/spamassassin/ExtractText.db
    </pre> </dd> 
<dt>extracttext_cache_username (default: none)</dt> 
<dd>The username that should be used to connect to the database. Not used for SQLite.</dd> 
<dt>extracttext_cache_password (default: none)</dt> 
<dd>The password that should be used to connect to the database. Not used for SQLite.</dd> 
<dt>extracttext_cache_ttl		(default: 86400)</dt> 
<dd>The length of time a cache entry will be valid for in seconds. Default is 86400 (1 day). <p>See &quot;extracttext_cache_autoclean&quot; for database cleaning.</p> </dd> 
<dt>extracttext_cache_autoclean	(default: 1000)</dt> 
<dd>Automatically purge old entries from database. Value describes a random run chance of 1/x. The default value of 1000 means that cleaning is run approximately once for every 1000 messages processed. Value of 1 would mean database is cleaned every time a message is processed. <p>Set 0 to disable automatic cleaning and to do it manually.</p> </dd>
</dl>
