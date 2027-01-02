---
title: "mu-cfind(1)"
name: "mu-cfind"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-cfind/"
description: "mu-cfind – find contacts in the mu database and export them for use in other programs."
---

<p>mu-cfind – find contacts in the <b>mu</b> database and export them for use in other programs.</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] cfind [OPTIONS] [PATTERN]</code></pre><h2>DESCRIPTION</h2>
<p><b>mu cfind</b> is the <b>mu</b> command for finding <i>contacts</i> (name and e-mail address of people who were either an e-mail's sender or receiver). Different output formats are available, e.g., for importing the contacts into other programs.</p> <h2>SEARCHING CONTACTS</h2>
<p>When you index your messages (see <b>mu index</b>), <b>mu</b> creates a list of unique e-mail addresses found and the accompanying name, and caches this list. If the same e-mail address is used with different names, the most recent non-empty name is used. If that is not the desired name, see <b>CORRECTING</b> below.</p>

<p><b>mu cfind</b> starts a search for contacts that match a <i>regular expression</i>. For example:</p>
 <pre>$ mu cfind '@gmail\.com'
</pre> 
<p>finds all contacts with a gmail-address, while</p>
 <pre>$ mu cfind Mary
</pre> 
<p>lists all contacts with Mary in either name or e-mail address.</p>

<p>If you do not specify a search expression, <b>mu cfind</b> returns the full list of contacts. <b>mu cfind</b> uses a cache with the e-mail information, which is populated during the indexing process.</p>

<p>The regular expressions are basic case-insensitive PCRE, see <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3).</p> <h2>CFIND OPTIONS</h2> <h3>--format plain|mutt-alias|mutt-ab|wl|org-contact|bbdb|csv</h3>
<p>Sets the output format to the given value. The following are available:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>--format=</td> <td>description</td> </tr> <tr> <td>plain</td> <td>default, simple list</td> </tr> <tr> <td>mutt-alias</td> <td>mutt alias-format</td> </tr> <tr> <td>mutt-ab</td> <td>mutt external address book format</td> </tr> <tr> <td>wl</td> <td>wanderlust address book format</td> </tr> <tr> <td>org-contact</td> <td>org-mode org-contact format</td> </tr> <tr> <td>bbdb</td> <td>BBDB format</td> </tr> <tr> <td>csv</td> <td>comma-separated values [1]</td> </tr> <tr> <td>json</td> <td>JSON format</td> </tr>
</table>

<p>[1] <b>CSV</b> is not fully standardized, but <b>mu cfind</b> follows some common practices: any double-quote is replaced by a double-double quote (thus, &quot;hello&quot; become &quot;&quot;hello&quot;&quot;, and fields with commas are put in double-quotes. Normally, this should only apply to name fields.</p> <h3>-p, --personal</h3>
<p>Only show addresses seen in messages where at least one of personal e-mail addresses was seen in any of the address fields; this is to exclude addresses only seen in mailing-list messages. See the <b>--personal-address</b> parameter to <b>mu</b> <b>init</b> for specifying your personal e-mail addresses.</p> <h3>--after <i>timestamp</i></h3>
<p>Only show addresses last seen after <i>timestamp</i>. <i>timestamp</i> is a UNIX <b>time_t</b> value, the number of seconds since 1970-01-01 (in UTC).</p>

<p>From the command line, you can use the <b>date</b> command to get this value. For example, only consider addresses last seen after 2020-06-01, you could specify</p> <pre>--after=$(date +%s --date='2020-06-01')
</pre> <h3>--muhome</h3>
<p>Use a non-default directory to store and read the database, write the logs, etc. By default, <b>mu</b> uses the XDG Base Directory Specification (e.g. on GNU/Linux this defaults to <i>~/.cache/mu</i> and <i>~/.config/mu</i>). Earlier versions of <b>mu</b> defaulted to <i>~/.mu</i>, which now requires <b>--muhome=~/.mu</b>.</p>

<p>The environment variable <b>MUHOME</b> can be used as an alternative to <b>--muhome</b>. The latter has precedence.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>JSON FORMAT</h2>
<p>With <b>--format=json</b>, the matching contacts come out as a JSON array, e.g.,</p> <pre>[
  {
    &quot;email&quot;         : &quot;syb@example.com&quot;,
    &quot;name&quot;          : &quot;Sybil Gerard&quot;,
    &quot;display&quot;       : &quot;Sybil Gerard &lt;syb@example.com&gt;&quot;,
    &quot;last-seen&quot;     : 1075982687,
    &quot;last-seen-iso&quot; : &quot;2004-02-05T14:04:47Z&quot;,
    &quot;personal&quot;      : false,
    &quot;frequency&quot;     : 14
  },
  {
    &quot;email&quot;         : &quot;ed@example.com&quot;,
    &quot;name&quot;          : &quot;Mallory, Edward&quot;,
    &quot;display&quot;       : &quot;\&quot;Mallory, Edward\&quot; &lt;ed@example.com&gt;&quot;,
    &quot;last-seen&quot;     : 1425991805,
    &quot;last-seen-iso&quot; : &quot;2015-03-10T14:50:05Z&quot;,
    &quot;personal&quot;      : true,
    &quot;frequency&quot;     : 2
  }
]
</pre> 
<p>Each contact has the following fields:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>property</td> <td>description</td> </tr> <tr> <td>email</td> <td>the email-address</td> </tr> <tr> <td>name</td> <td>the name (or none)</td> </tr> <tr> <td>display</td> <td>the combination name and e-mail address for display purposes</td> </tr> <tr> <td>last-seen</td> <td>date of most recent message with this contact (Unix time)</td> </tr> <tr> <td>last-seen-iso</td> <td>last-seen represented as an ISO-8601 timestamp</td> </tr> <tr> <td>personal</td> <td>whether the email was seen in a message together with a personal address</td> </tr> <tr> <td>frequency</td> <td>approximation of the number of times this contact was seen in messages</td> </tr>
</table>

<p>The JSON format is useful for further processing, e.g. using the <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1) tool:</p>

<p>List display names, sorted by their last-seen date:</p> <pre>$ mu cfind --format=json --personal | jq -r '.[] | .&quot;last-seen-iso&quot; + &quot; &quot; + .display' | sort
</pre> <h2>INTEGRATION WITH MUTT</h2>
<p>You can use <b>mu cfind</b> as an external address book server for <b>mutt</b>. For this to work, add the following to your <i>muttrc</i>:</p>
 <pre>set query_command = &quot;mu cfind --format=mutt-ab '%s'&quot;
</pre> 
<p>Now, in mutt, you can search for e-mail addresses using the <b>query</b>-command, which is (by default) accessible by pressing <b>Q</b>.</p> <h2>ENCODING</h2>
<p><b>mu cfind</b> output is encoded according to the current locale except for <b>--format=bbdb</b>. This is hard-coded to UTF-8, and as such specified in the output-file, so emacs/bbdb can handle things correctly, without guessing.</p> <h2>CORRECTING</h2>
<p>If you want to correct the name for a given contact, one trick is to manual create an e-mail message with some future date that has all the correct name / e-mail address combinations, and put this in the Maildir you use.</p> <h2>EXIT CODE</h2>
<p>This command returns 0 upon successful completion, or a non-zero exit code otherwise.</p>

<dl> 
<dt>0.</dt> 
<dd>success</dd> 
<dt>2.</dt> 
<dd>no matches found. Try a different query</dd> 
<dt>11.</dt> 
<dd>database schema mismatch. You need to re-initialize <b>mu</b>, see <b>mu-init</b>(1)</dd> 
<dt>19.</dt> 
<dd>failed to acquire lock. Some other program has exclusive access to the <b>mu</b> database</dd> 
<dt>99.</dt> 
<dd>caught an exception</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b>mu</b>(1), <b>mu-index</b>(1), <b>mu-find</b>(1), <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1)</p>
