---
title: "Log::Report::Util(3)"
name: "log-report-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-util/"
description: "Log::Report::Util – helpful routines to Log::Report"
---

<p>Log::Report::Util – helpful routines to Log::Report</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Util
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my ($language, $territory, $charset, $modifier)
     = parse_locale 'nl_BE.utf-8@home';
  my @take = expand_reasons 'INFO-ERROR,PANIC';</code></pre><h2>DESCRIPTION</h2>
<p>This module collects a few functions and definitions which are shared between different components in the Log::Report infrastructure. They should not be needed for end-user applications, although this man-page may contain some useful background information.</p> <h2>FUNCTIONS</h2> <h3>Reasons</h3>
<dl> 
<dt><b>expand_reasons</b>($reasons)</dt> 
<dd>Returns a sub-set of all existing message reason labels, based on the content $reasons string. The following rules apply:  <pre>  REASONS     = BLOCK [ ',' BLOCKS ] | ARRAY-of-REASON
  BLOCK       = '-' TO | FROM '-' TO | ONE | SOURCE
  FROM,TO,ONE = 'TRACE' | 'ASSERT' | ,,, | 'PANIC'
  SOURCE      = 'USER' | 'PROGRAM' | 'SYSTEM' | 'FATAL' | 'ALL' | 'NONE'
    </pre> <p>The SOURCE specification group all reasons which are usually related to the problem: report about problems caused by the user, reported by the program, or with system interaction.</p> <p>example: of expended REASONS</p>  <pre>  WARNING-FAULT # == WARNING,MISTAKE,ERROR,FAULT
  WARNING,INFO  # == WARNING,INFO
  -INFO         # == TRACE-INFO
  ALERT-        # == ALERT,FAILURE,PANIC
  USER          # == MISTAKE,ERROR
  ALL           # == TRACE-PANIC
  FATAL         # == ERROR,FAULT,FAILURE,PANIC [1.07]
  NONE          # ==
    </pre> </dd> 
<dt><b>is_fatal</b>($reason)</dt> 
<dd>Returns &quot;true&quot; if the $reason is severe enough to cause an exception (or program termination).</dd> 
<dt><b>is_reason</b>($name)</dt> 
<dd>Returns &quot;true&quot; if the STRING is one of the predefined REASONS.</dd> 
<dt><b>use_errno</b>($reason)</dt> 

</dl> <h3>Modes</h3>
<p>Run-modes are explained in Log::Report::Dispatcher.</p>
<dl> 
<dt><b>mode_accepts</b>($mode)</dt> 
<dd>Returns something acceptable by <b>expand_reasons()</b></dd> 
<dt><b>mode_number</b>($name|$mode)</dt> 
<dd>Returns the $mode as number.</dd> 
<dt><b>must_show_location</b>($mode, $reason)</dt> 
 
<dt><b>must_show_stack</b>($mode, $reason)</dt> 

</dl> <h3>Other</h3>
<dl> 
<dt><b>escape_chars</b>(STRING)</dt> 
<dd>Replace all escape characters into their readable counterpart. For instance, a new-line is replaced by backslash-n.</dd> 
<dt><b>parse_locale</b>(STRING)</dt> 
<dd>Decompose a locale string. <p>For simplicity of the caller's code, the capatization of the returned fields is standardized to the preferred, although the match is case- insensitive as required by the RFC. The territory in returned in capitals (ISO3166), the language is lower-case (ISO639), the script as upper-case first, the character-set as lower-case, and the modifier and variant unchanged.</p> <p>In LIST context, four elements are returned: language, territory, character-set (codeset), and modifier. Those four are important for the usual unix translationg infrastructure. Only the &quot;country&quot; is obligatory, the others can be &quot;undef&quot;. It may also return &quot;C&quot; and &quot;POSIX&quot;.</p> <p>In SCALAR context, a HASH is returned which can contain more information: language, script, territory, variant, codeset, and modifiers. The variant (RFC3066 is probably never used)</p> </dd> 
<dt><b>pkg2domain</b>( $package, [$domain, $filename, $line] )</dt> 
<dd>With $domain, $filename and $line, this registers a location where the textdomain is specified. Each $package can only belong to one $domain. <p>Without these parameters, the registered domain for the $package is returned.</p> </dd> 
<dt><b>to_html</b>($string)</dt> 
<dd>[1.02] Escape HTML volatile characters.</dd> 
<dt><b>unescape_chars</b>(STRING)</dt> 
<dd>Replace all backslash-something escapes by their escape character. For instance, backslash-t is replaced by a tab character.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: reason '$begin' more serious than '$end' in '$reasons</dt> 
<dd>Cast by <b>expand_reasons()</b></dd> 
<dt>Error: unknown locale language in locale `$locale'</dt> 
<dd>Cast by <b>parse_locale()</b></dd> 
<dt>Error: unknown reason $which in '$reasons'</dt> 
<dd>Cast by <b>expand_reasons()</b></dd> 
<dt>Error: unknown reason $which in '$reasons'</dt> 
<dd>Cast by <b>expand_reasons()</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Optional version 1.08, built on September 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2013-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
